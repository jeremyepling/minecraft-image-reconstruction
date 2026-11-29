"""Evaluate source-only visible wall proposals through the ordinary Floating assembler."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference, pooled_typed
from benchmark.floating_appearance_join_replay import native_reference
from benchmark.floating_cloud_replay import check_handoff
from benchmark.floating_expanded_run import score_export, summarize
from benchmark.floating_package_rechecks import border_filter, native_mask
from benchmark.front100_grid_match_provenance import audited_export, face_overlap, owner_counts
from benchmark.independent_texture_grid import select_grid
from benchmark.mask_blocks import decoded_pack
from benchmark.mobile_surface_evidence import export_support, parent
from benchmark.relative_face_scoring import _yaw
from benchmark.texture_grid_support import empirical_cells
from benchmark.typed_structures import pooled_scores
from engine.floating_fields import verify_fields
from engine.floating_sky import sky_support
from engine.geometry import UNIT, project
from runtime.mode import image_only, mark_image_only


BASELINE_REVISION = '58bab0de15501dca5bf8eec0593650d401143590'
TARGET_DATASET = 'visible-block-training-v1'
FACE_IOU = .80
WALL_Y_MAX = .67
PROPOSAL_ARMS = ('source_ruler', 'learned')
ARMS = ('appearance_grid', *PROPOSAL_ARMS)
AXIS_CATEGORIES = ('neither', 'one', 'both')


def wall_measurement(count, charts):
    """Use the incumbent's completed input chart when it recovered a 2D wall ruler."""
    dimensions = count.get('dimensions', {}).get('blocks', [None, None])
    if not isinstance(dimensions, list) or len(dimensions) != 2:
        raise ValueError(f'Expected two rectified Counter dimensions: {dimensions}')
    counter_axes = [value is not None for value in dimensions]
    fitted = [chart['id'] for chart in charts if chart.get('cells')]
    axes = [True, True] if fitted else counter_axes.copy()
    return dict(category=AXIS_CATEGORIES[sum(axes)], axes=axes, counter_axes=counter_axes,
                counter_dimensions=dimensions, chart_ids=fitted,
                measurement='fitted_chart' if fitted else 'block_counter')


@dataclass
class SourceWallInputs:
    """Only the RGB and the unchanged screenshot-side outputs reach proposal builders."""

    rgb: np.ndarray
    sky: np.ndarray
    packet: dict
    planes: list
    walls: dict
    unmeasured: dict
    masks: dict
    source_sha256: str
    wall_measurements: dict
    all_wall_masks: dict

    @classmethod
    def load(cls, source: Path, baseline_folder: Path):
        handoff = baseline_folder / 'source-handoff'
        source_sha = digest(source)
        packet = read(baseline_folder / 'charts.json')
        verify_fields(baseline_folder / 'fields', source_sha)
        if packet['source_sha256'] != source_sha:
            raise ValueError(f'Appearance Grid packet references a different image: {source}')
        check_handoff(packet, handoff, source_sha)
        planes = read(handoff / 'surfaces.json')['planes']
        count_rows = {row['id']: row for row in read(handoff / 'counts.json')['surfaces']}
        with Image.open(source) as native:
            image = native.convert('RGB')
        rgb = np.asarray(image)
        sky = sky_support(image)
        chart_groups = defaultdict(list)
        for chart in packet['charts']:
            chart_groups[parent(chart['id'])].append(chart)
        walls_with_support = {
            plane['id']: plane for plane in planes
            if plane.get('support') and plane.get('normal_camera') is not None
            and abs(plane['normal_camera'][1]) < WALL_Y_MAX
        }
        all_masks = {}
        for key, plane in walls_with_support.items():
            mask = native_mask(plane, image.size) & ~sky
            if mask.any():
                all_masks[key] = mask
        measures = {key: wall_measurement(count_rows.get(key, {}), chart_groups.get(key, ())) for key in all_masks}
        unmeasured = {key: walls_with_support[key] for key, measure in measures.items()
                      if measure['category'] == 'neither'}
        # Do not replace explicit depth partitions, even an empty saved chart.
        walls = {key: plane for key, plane in unmeasured.items() if key not in chart_groups}
        masks = {key: all_masks[key] for key in unmeasured}
        return cls(rgb, sky, packet, planes, walls, unmeasured, masks, source_sha, measures, all_masks)


def prepare_case(source: Path, baseline_folder: Path):
    """Run the frozen source-only baseline from an RGB pathname, with no target access."""
    from engine.floating import build

    with image_only():
        build(source, baseline_folder)
    return SourceWallInputs.load(source, baseline_folder)


def source_ruler(inputs):
    """Give the existing two independent texture rulers the same uncharted wall masks."""
    result = {}
    for key in inputs.walls:
        mask = inputs.masks[key]
        if int(mask.sum()) < 300:
            continue
        try:
            fold, _, _ = select_grid(inputs.rgb, mask)
            anchors, _, _ = select_grid(inputs.rgb, mask, local=True)
        except np.linalg.LinAlgError:
            continue
        choices = [option for option in (fold, anchors) if option is not None]
        best = max(choices, key=lambda option: option['score'], default=None)
        if best is not None:
            result[key] = dict(H=best['H'], confidence=best['score'], option=best['name'])
    return result


def _uv_set(proposal):
    if 'uv_cells' not in proposal:
        return None
    cells = proposal['uv_cells']
    if not isinstance(cells, list) or any(not isinstance(cell, list) or len(cell) != 2
                                          or any(type(value) is not int for value in cell) for cell in cells):
        raise ValueError('uv_cells must contain integer [u, v] pairs')
    result = set(map(tuple, cells))
    if len(result) != len(cells):
        raise ValueError('Duplicate uv_cells in proposal')
    return result


def _safe_homography(h, mask):
    """Reject projective poles and scales outside the integer resampler's coordinate range."""
    matrix = np.asarray(h, dtype=float)
    if matrix.shape != (3, 3) or not np.isfinite(matrix).all() or not np.any(matrix):
        raise ValueError('H must be a finite 3 by 3 homography')
    matrix = matrix / np.max(np.abs(matrix))
    try:
        inverse = np.linalg.inv(matrix)
    except np.linalg.LinAlgError:
        return None
    y, x = np.nonzero(mask)
    corners = np.array([[x.min(), y.min()], [x.max()+1, y.min()],
                        [x.max()+1, y.max()+1], [x.min(), y.max()+1]])
    w = corners @ inverse[2, :2] + inverse[2, 2]
    if np.min(np.abs(w)) < 1.e-10 or np.min(w) < 0 < np.max(w):
        return None
    uv = project(inverse, corners)
    return matrix if np.isfinite(uv).all() and np.max(np.abs(uv)) < 2**31 else None


def sample_proposals(inputs, proposals, arm):
    """Create independent wall charts using the same observed cells and atlas checks for both arms."""
    from engine.floating_appearance_grid import _fit_chart

    unknown = proposals.keys() - inputs.walls.keys()
    if unknown:
        raise ValueError(f'{arm} proposed ineligible walls: {sorted(unknown)}')
    result = {}
    for key, proposal in proposals.items():
        mask = inputs.masks[key]
        h = _safe_homography(proposal['H'], mask)
        allowed = _uv_set(proposal)
        dims = [proposal.get(axis) for axis in ('width', 'height')]
        if any(value is not None and (type(value) is not int or value <= 0) for value in dims):
            raise ValueError(f'Invalid predicted dimension for {key}: {dims}')
        confidence = proposal.get('confidence')
        if confidence is not None and (not isinstance(confidence, (int, float)) or not np.isfinite(confidence)):
            raise ValueError(f'Invalid confidence for {key}: {confidence}')
        details = dict(dimensions=dims, confidence=confidence, option=proposal.get('option'),
                       requested_cells=None if allowed is None else len(allowed))
        if h is None:
            result[key] = dict(details, status='unbounded_or_singular', raw=None, retained=None)
            continue
        # Both producers participate in the existing independent wall attachment checks.
        # experiment_producer records the actual proposer without altering assembler policy.
        raw = _fit_chart(inputs.walls[key], {}, dict(H=h), 'independent-texture-fold', mask, inputs.rgb)
        raw['experiment_producer'] = arm
        raw = border_filter([raw], inputs.sky)[0][0]
        cells = [cell for cell in raw['cells'] if allowed is None or (cell['u'], cell['v']) in allowed]
        offered = dict(raw, cells=cells)
        empirical = empirical_cells(offered, inputs.rgb)
        retained = dict(offered, cells=[cell for cell in cells if (cell['u'], cell['v']) in empirical])
        result[key] = dict(details, status='sampled', raw=raw, offered=offered, retained=retained)
    return result


def _assemble(inputs, out, proposals=()):
    from benchmark.floating_selective_replay import assemble_arm

    added = [record['retained'] for record in proposals if record['retained'] and record['retained']['cells']]
    packet = dict(inputs.packet, charts=inputs.packet['charts'] + added)
    with image_only():
        assembly = assemble_arm(packet, inputs.planes, inputs.rgb, {}, 2.5, out, save_trace=True,
                                appearance_join=True, coplanar_placement=True,
                                projected_material=True, selected_orientation=True)
    save(out / 'charts.json', packet)
    return assembly


def _cell_quads(chart):
    if chart is not None:
        h = np.asarray(chart['H'])
        for cell in chart['cells']:
            yield project(h, np.array([cell['u'], cell['v']]) + UNIT)


def _face_matches(quads, owners, faces):
    matched = set()
    offered = 0
    for quad in quads:
        observed = owner_counts(quad, owners)
        dominant = max(observed, key=observed.get, default=0)
        offered += 1
        if dominant and face_overlap(quad, faces[dominant])[0] >= FACE_IOU:
            matched.add(dominant)
    return offered, matched


def _visible_mask_faces(mask, owners, faces, blocks):
    hits = Counter(owners[mask].tolist())
    hits.pop(0, None)
    vertical = {fid: count for fid, count in hits.items() if not faces[fid]['normal_world'][1]}
    kind = {fid: blocks[faces[fid]['block']].get('geometry_kind', 'full_cube') for fid in vertical}
    plane_score = Counter()
    planes = {}
    for fid, count in vertical.items():
        face = faces[fid]
        if kind[fid] != 'full_cube':
            continue
        axis = 0 if face['normal_world'][0] else 2
        planes[fid] = axis, face['direction'], face['corners_world'][0][axis]
        plane_score[planes[fid]] += count
    target = None
    if plane_score:
        dominant = plane_score.most_common(1)[0][0]
        xyz = np.array([faces[fid]['xyz_world'] for fid in planes if planes[fid] == dominant])
        target = (np.ptp(xyz[:, [2-dominant[0], 1]], axis=0) + 1).tolist()
    categories = dict(full_cube={fid for fid in vertical if kind[fid] == 'full_cube'},
                      decorative={fid for fid in vertical if kind[fid] != 'full_cube'})
    return target, categories


def _sampled_span(chart):
    if chart is None or not chart['cells']:
        return [None, None]
    uv = np.array([(cell['u'], cell['v']) for cell in chart['cells']])
    h = np.asarray(chart['H'])
    center = np.median(uv, axis=0) + .5
    tangents = project(h, center + np.eye(2)) - project(h, center)
    axis = int(np.argmax(np.abs(tangents[:, 1]) / np.linalg.norm(tangents, axis=1)))
    return (np.ptp(uv[:, [1-axis, axis]], axis=0) + 1).tolist()


def _exported_cells(out, assembly, score):
    oriented = read(out / 'oriented-charts.json')['charts']
    surfaces = {parent(chart['id']): dict(exports={}, decisions=[]) for chart in oriented}
    export_support(surfaces, oriented, 'source', dict(assembly, folder=out))
    cells = [cell for surface in surfaces.values() for cell in surface['exports']['source']['cells']]
    if score['registration_status'] != 'resolved':
        return cells, {}
    registered = {tuple(a + b for a, b in zip(_yaw(cell['xyz'], score['yaw_quarters']), score['translation'], strict=True)): cell
                  for cell in cells}
    return cells, registered


def _paired(before, after, truth, affected):
    old_correct, new_correct = before.keys() & truth.keys(), after.keys() & truth.keys()
    old_exact = {p for p in old_correct if before[p]['block'] == truth[p]}
    new_exact = {p for p in new_correct if after[p]['block'] == truth[p]}
    old_extra, new_extra = before.keys() - truth.keys(), after.keys() - truth.keys()
    lost = old_correct - new_correct
    lost_neighbors = Counter(before[p]['chart'] for p in lost if parent(before[p]['chart']) not in affected)
    return dict(gained=len(new_correct - old_correct), lost=len(lost), gained_ids=len(new_exact - old_exact),
                lost_ids=len(old_exact - new_exact), added_extras=len(new_extra - old_extra),
                removed_extras=len(old_extra - new_extra), lost_neighbors=dict(lost_neighbors))


def _stage_counts(quads, owners, faces, targets):
    cells, matches = _face_matches(quads, owners, faces)
    return dict(cells=cells, matched={kind: len(valid & matches) for kind, valid in targets.items()})


def _wall_metrics(inputs, surface, proposals, exports, owners, faces, blocks):
    mask = inputs.all_wall_masks[surface]
    measurement = inputs.wall_measurements[surface]
    target_dims, targets = _visible_mask_faces(mask, owners, faces, blocks)
    row = dict(surface=surface, eligible=surface in inputs.walls, dimensions=target_dims,
               measurement=measurement, observed_pixels=int(mask.sum()),
               targets={k: len(v) for k, v in targets.items()}, arms={})
    base_charts = [chart for chart in inputs.packet['charts'] if parent(chart['id']) == surface]
    for arm in ARMS:
        proposal = proposals.get(arm, {}).get(surface, {})
        raw, offered, retained = (proposal.get(key) for key in ('raw', 'offered', 'retained'))
        before, admitted, after = ([raw], [offered], [retained]) if proposal else (base_charts,) * 3
        stages = {
            'sampled': (quad for chart in before for quad in _cell_quads(chart)),
            'offered': (quad for chart in admitted for quad in _cell_quads(chart)),
            'retained': (quad for chart in after for quad in _cell_quads(chart)),
            'exported': (np.asarray(cell['quad']) for cell in exports[arm]),
        }
        representative = max((chart for chart in after if chart and chart['cells']),
                             key=lambda chart: len(chart['cells']), default=None)
        span = _sampled_span(representative)
        dimensions = (proposal['dimensions'] if proposal else span if measurement['chart_ids']
                      else measurement['counter_dimensions'])
        row['arms'][arm] = dict(proposed=bool(proposal), status=proposal.get('status'),
                                dimensions=dimensions,
                                sampled_dimensions=span,
                                **{key: _stage_counts(quads, owners, faces, targets) for key, quads in stages.items()})
    return row


def _source_phase(job):
    name, source, expected, baseline, out, learned, run_ruler = job
    cv2.setNumThreads(1)
    if not (baseline / 'charts.json').is_file():
        _prepare_source((source, expected, baseline))
    inputs = SourceWallInputs.load(source, baseline)
    if inputs.source_sha256 != expected:
        raise ValueError(f'Changed source screenshot for {name}')
    out.mkdir(parents=True)
    ruler = source_ruler(inputs) if run_ruler else {}
    proposals = {arm: sample_proposals(inputs, choices, arm)
                 for arm, choices in zip(PROPOSAL_ARMS, (ruler, learned), strict=True)}
    save(out / 'source-proposals.json.gz', proposals)
    replay = out / 'appearance_grid'
    _assemble(inputs, replay)
    if (any(read(baseline / file) != read(replay / file) for file in ('assembly.json', 'oriented-charts.json'))
            or decoded_pack(baseline / 'reconstruction.zip') != decoded_pack(replay / 'reconstruction.zip')):
        raise ValueError(f'Source chart handoff did not reproduce the ordinary assembly for {name}')
    for arm, charts in proposals.items():
        retained = [row for row in charts.values() if (row.get('retained') or {}).get('cells')]
        if retained:
            _assemble(inputs, out / arm, retained)
        else:
            copytree(replay, out / arm)
    proof = dict(source_sha256=expected, original_charts_sha256=digest(baseline / 'charts.json'),
                 original_assembly_sha256=digest(baseline / 'assembly.json'),
                 original_pack_sha256=digest(baseline / 'reconstruction.zip'),
                 source_proposals_sha256=digest(out / 'source-proposals.json.gz'),
                 arms={arm: {file: digest(out / arm / file) for file in ('charts.json', 'oriented-charts.json',
                                                                       'assembly.json', 'reconstruction.zip')}
                       for arm in ARMS})
    save(out / 'source-receipt.json', proof)


def _score_phase(job):
    entry, baseline, out = job
    cv2.setNumThreads(1)
    source = Path(entry['variants']['original']['image'])
    inputs = SourceWallInputs.load(source, baseline)
    proof = read(out / 'source-receipt.json')
    proposals_path = out / 'source-proposals.json.gz'
    if proof['source_sha256'] != inputs.source_sha256 or proof['source_proposals_sha256'] != digest(proposals_path):
        raise ValueError(f'Prepared source proof differs for {entry["id"]}')
    proposals = read(proposals_path)
    reference = load_reference(entry)
    owners, faces, blocks = native_reference(entry, reference)
    scores, by_surface, registered = {}, {}, {}
    decoded = {}
    for arm in ARMS:
        folder = out / arm
        files = proof['arms'][arm]
        if any(digest(folder / file) != value for file, value in files.items()):
            raise ValueError(f'Prepared assembly proof differs for {entry["id"]}/{arm}')
        key = tuple(files[name] for name in ('assembly.json', 'oriented-charts.json', 'reconstruction.zip'))
        if key not in decoded:
            assembly = read(folder / 'assembly.json')
            scored, aligned = score_export(entry, folder / 'reconstruction.zip', assembly, reference=reference)
            cells, registered_cells = _exported_cells(folder, assembly, scored)
            decoded[key] = (assembly, scored, aligned, cells, registered_cells)
        assembly, scored, aligned, cells, registered[arm] = decoded[key]
        if aligned != {point: cell['block'] for point, cell in registered[arm].items()}:
            raise ValueError(f'Replayed source cells disagree with registered positions for {entry["id"]}/{arm}')
        save(folder / 'aligned-placements.json.gz', [[*p, block] for p, block in sorted(aligned.items())])
        by_surface[arm] = defaultdict(list)
        for cell in cells:
            by_surface[arm][parent(cell['chart'])].append(cell)
        scores[arm] = dict(score=scored, selected=assembly['selected'], joins=assembly['joins'])
    if (baseline / 'case.json').is_file():
        original_score, _, original_registered = audited_export(baseline, entry)
        new_score = scores['appearance_grid']['score']
        if (dict(original_score, pack_sha256=new_score['pack_sha256']) != new_score
                or original_registered != registered['appearance_grid']):
            raise ValueError(f'Saved baseline score or source-position provenance changed for {entry["id"]}')
    walls = [_wall_metrics(inputs, surface, proposals, {arm: by_surface[arm][surface] for arm in ARMS},
                           owners, faces, blocks) for surface in inputs.wall_measurements]
    for arm in PROPOSAL_ARMS:
        affected = {key for key, proposal in proposals[arm].items() if (proposal.get('retained') or {}).get('cells')}
        scores[arm]['paired'] = _paired(registered['appearance_grid'], registered[arm], reference.truth, affected)
        scores[arm]['changed_local_export'] = (decoded_pack(out / arm / 'reconstruction.zip')
                                                != decoded_pack(out / 'appearance_grid/reconstruction.zip'))
    row = dict(id=entry['id'], family=entry['family'], split=entry['split'], condition=entry['condition'],
               source_sha256=entry['rgb_sha256'], reference_sha256=entry['reference_sha256'], walls=walls, arms=scores)
    for field in ('archetype', 'palette_group', 'angle_group', 'light_group'):
        if field in entry:
            row[field] = entry[field]
    save(out / 'score.json', row)
    return row


def _wall_totals(walls, arm):
    stages = {}
    for stage in ('sampled', 'offered', 'retained', 'exported'):
        evidence = [wall['arms'][arm][stage] for wall in walls]
        stages[stage] = dict(cells=sum(rec['cells'] for rec in evidence),
                             matched={kind: sum(rec['matched'][kind] for rec in evidence)
                                      for kind in ('full_cube', 'decorative')})
    dimensions, exact_pairs = [], []
    for key in ('dimensions', 'sampled_dimensions'):
        rows = [[(got, expected) for got, expected in zip(wall['arms'][arm][key], wall['dimensions'], strict=True)]
                for wall in walls if wall['dimensions'] is not None]
        axes = []
        for axis in range(2):
            errors = [abs(pair[axis][0]-pair[axis][1]) for pair in rows if pair[axis][0] is not None]
            axes.append(dict(targets=len(rows), measured=len(errors), exact=errors.count(0),
                             absolute_error=sum(errors), mean_absolute_error=float(np.mean(errors)) if errors else None))
        dimensions.append(axes)
        measured_pairs = [pair for pair in rows if all(got is not None for got, _ in pair)]
        exact_pairs.append(dict(targets=len(rows), measured=len(measured_pairs),
                                exact=sum(all(got == expected for got, expected in pair) for pair in measured_pairs)))
    return dict(walls=len(walls), proposed=sum(wall['arms'][arm]['proposed'] for wall in walls),
                targets={kind: sum(wall['targets'][kind] for wall in walls) for kind in ('full_cube', 'decorative')},
                predicted_dimensions=dimensions[0], sampled_dimensions=dimensions[1],
                predicted_dimension_pairs=exact_pairs[0], sampled_dimension_pairs=exact_pairs[1], **stages)


def _group(rows):
    walls = [wall for row in rows for wall in row['walls']]
    eligible = [wall for wall in walls if wall['eligible']]
    by_category = {category: [wall for wall in walls if wall['measurement']['category'] == category]
                   for category in AXIS_CATEGORIES}
    result = {}
    for arm in ARMS:
        arms = [row['arms'][arm] for row in rows]
        scores = [record['score'] for record in arms]
        kinds = defaultdict(Counter)
        for score in scores:
            for kind, values in score['targets'].items():
                kinds[kind].update(values)
        report = dict(unmeasured_walls=_wall_totals(by_category['neither'], arm),
                      by_incumbent_axes={category: _wall_totals(items, arm) for category, items in by_category.items()},
                      eligible_uncharted_walls=_wall_totals(eligible, arm),
                      geometry=pooled_scores([score['geometry'] for score in scores]),
                      scores=pooled_typed([score['scores'] for score in scores]),
                      registrations=dict(Counter(score['registration_status'] for score in scores)),
                      targets={kind: dict(counts) for kind, counts in sorted(kinds.items())})
        if arm in PROPOSAL_ARMS:
            paired = Counter()
            lost_neighbors = Counter()
            for record in arms:
                paired.update({key: value for key, value in record['paired'].items() if key != 'lost_neighbors'})
                lost_neighbors.update(record['paired']['lost_neighbors'])
            report['paired'] = dict(paired, lost_neighbor_positions=sum(lost_neighbors.values()))
            report['changed_local_exports'] = sum(record['changed_local_export'] for record in arms)
        result[arm] = report
    return dict(frames=len(rows), arms=result)


def _verified_baseline(root):
    fixtures = root / 'fixtures.json'
    saved = read(root / 'summary.json')
    if saved['revision'] != BASELINE_REVISION or saved['fixture_manifest_sha256'] != digest(fixtures):
        raise ValueError('Front 100 receipt differs from the selected baseline')
    rows = []
    for entry in read(fixtures)['cases']:
        folder = root / 'original' / entry['id']
        inputs = SourceWallInputs.load(Path(entry['variants']['original']['image']), folder)
        saved_score, _, registered = audited_export(folder, entry)
        native_reference(entry, load_reference(entry))
        receipt = read(folder / 'case.json')
        score, aligned = score_export(entry, folder / 'reconstruction.zip', read(folder / 'assembly.json'))
        if (inputs.source_sha256 != entry['rgb_sha256'] or saved_score != score
                or aligned != {key: cell['block'] for key, cell in registered.items()}):
            raise ValueError(f'Saved Front 100 score differs from decoded rescore: {entry["id"]}')
        rows.append(receipt)
    pooled = summarize(rows)
    if pooled != saved['all_arms']:
        raise ValueError('Front 100 pooled receipt differs from decoded rescore')
    return dict(revision=BASELINE_REVISION, fixture_manifest_sha256=digest(fixtures),
                original_summary_sha256=digest(root / 'summary.json'), verified=pooled, cases=rows)


def capture_fixtures(root, split, *, ids=(), frozen_receipt=None):
    """Freeze the requested capture selection from its plan and admitted frame receipts."""
    root = root.resolve()
    plan_path = root / 'plan.json'
    plan = read(plan_path)
    if plan['dataset'] != TARGET_DATASET or plan['version'] != '26.3':
        raise ValueError(f'Expected a Java 26.3 {TARGET_DATASET} capture plan')
    if split == 'test' and frozen_receipt is None:
        raise ValueError('Preparing the sealed test selection requires the frozen model/configuration receipt')
    plan_sha = digest(plan_path)
    requested = set(ids)
    views = {row['id']: row for batch in plan['batches'] for row in batch if row['split'] == split
             and (not requested or row['id'] in requested)}
    if not views or requested - views.keys():
        raise ValueError(f'Cases outside the selected capture split: {sorted(requested - views.keys())}')
    entries = []
    for key, view in views.items():
        frame = root / 'frames' / key
        record = read(frame / 'frame.json')
        if (not record['framing']['accepted'] or record['client_sha256'] != plan['client_sha256']
                or any(record.get(field) != value for field, value in view.items())):
            raise ValueError(f'Frame does not match its frozen capture plan: {frame}')
        files = record['files']
        source = frame / 'rgb.png'
        if digest(source) != files['rgb.png']:
            raise ValueError(f'Frame RGB hash differs from its capture receipt: {frame}')
        decorated = (record['pair_kind'] == 'decorated-decorated'
                     or record['pair_kind'] == 'cube-decorated' and record['member'] == 1)
        entries.append(dict(id=key, dataset=TARGET_DATASET, dataset_manifest_sha256=plan_sha, split=split,
                            family=record['family'], layout=record['layout'], lighting=record['lighting'],
                            condition='decorative' if decorated else 'full', frame=str(frame),
                            rgb_sha256=files['rgb.png'],
                            reference_sha256={file: files[file] for file in ('camera.json', 'labels.json', 'labels.npz')},
                            variants={'original': dict(image=str(source), source_sha256=files['rgb.png'])}))
    return dict(cases=entries, capture_plan_sha256=plan_sha,
                frozen_receipt_sha256=digest(frozen_receipt) if frozen_receipt else None,
                split=split, tested=len(entries), available=sum(row['split'] == split for batch in plan['batches'] for row in batch))


def _prepare_source(job):
    source, expected, folder, *reuse = job
    cv2.setNumThreads(1)
    if digest(source) != expected:
        raise ValueError(f'Fixture RGB hash differs: {source}')
    if folder.exists():
        SourceWallInputs.load(source, folder)
        return 'verified'
    # Floating creates nested scratch paths. A short staging path leaves room
    # for them on Windows even when fixture IDs and the final output are long.
    folder.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=folder.parent.parent, prefix='.p-') as scratch:
        temporary = Path(scratch)
        donor = next((candidate for candidate in reuse if (candidate / 'charts.json').is_file()), None)
        if donor is None:
            prepare_case(source, temporary)
        else:
            SourceWallInputs.load(source, donor)
            copytree(donor, temporary, dirs_exist_ok=True)
        temporary.rename(folder)
    return 'reused' if donor is not None else 'built'


def _prepare_baseline(folder, workers, reuse=()):
    entries = read(folder / 'fixtures.json')['cases']
    if not entries or len({row['id'] for row in entries}) != len(entries):
        raise ValueError('Fixture manifest needs nonempty unique case IDs')
    jobs = [(Path(row['variants']['original']['image']), row['rgb_sha256'], folder / 'original' / row['id'],
             *(root / 'original' / row['id'] for root in reuse))
            for row in entries]
    states, errors = Counter(), {}
    with ProcessPoolExecutor(workers, initializer=mark_image_only) as pool:
        pending = {pool.submit(_prepare_source, job): row['id'] for job, row in zip(jobs, entries, strict=True)}
        for done in as_completed(pending):
            key = pending[done]
            try:
                result = done.result()
            except Exception as error:
                errors[key] = f'{type(error).__name__}: {error}'
                print(key, errors[key], flush=True)
            else:
                states[result] += 1
                print(key, result, flush=True)
    save(folder / 'prepare-report.json', dict(selected=len(jobs), complete=states.total(), states=states, failed=errors,
                                               fixtures_sha256=digest(folder / 'fixtures.json')))
    if errors:
        raise ValueError(f'{len(errors)} source preparations failed. Successful outputs can be reused on retry.')


def _compare(args):
    fixtures = args.baseline / 'fixtures.json'
    fixture_document = read(fixtures)
    entries = fixture_document['cases']
    if not entries or len({row['id'] for row in entries}) != len(entries):
        raise ValueError('Fixture manifest needs nonempty unique case IDs')
    is_sealed = any(row['dataset'] == TARGET_DATASET and row['split'] == 'test' for row in entries)
    if is_sealed and (args.frozen_receipt is None or args.proposals is None):
        raise ValueError('Sealed test scoring requires a frozen model/configuration receipt and its predictions')
    frozen_sha = digest(args.frozen_receipt) if args.frozen_receipt else None
    if fixture_document.get('frozen_receipt_sha256') not in (None, frozen_sha):
        raise ValueError('The capture selection and candidate use different freeze receipts')
    predictions = read(args.proposals) if args.proposals else {}
    choices = predictions.get('cases', {})
    if is_sealed and predictions.get('frozen_receipt_sha256') != frozen_sha:
        raise ValueError('Sealed predictions need the exact frozen checkpoint receipt digest')
    if predictions.get('frozen_receipt_sha256') not in (None, frozen_sha):
        raise ValueError('The proposals and scoring run use different freeze receipts')
    ids = {row['id'] for row in entries}
    if args.proposals and choices.keys() != ids:
        raise ValueError(f'Prediction IDs differ from fixture manifest: {sorted(choices.keys() ^ ids)}')
    begin = dict(baseline_revision=BASELINE_REVISION, fixtures_sha256=digest(fixtures),
                 predictions_sha256=digest(args.proposals) if args.proposals else None,
                 frozen_receipt_sha256=frozen_sha, planned_frames=fixture_document.get('available'),
                 scorer_sha256=digest(Path(__file__)), face_iou=FACE_IOU, source_ruler=not args.skip_ruler,
                 support='dominant first-hit owner and complete projected face IoU',
                 axis_categories='A nonempty fitted wall chart measures both grid axes. Otherwise use the two Block Counter dimensions.',
                 dimensions='visible world-cell extent of the dominant full-cube wall plane within each source mask')
    if args.out.exists():
        raise ValueError(f'Use a private new score output directory: {args.out}')
    save(args.out / 'inputs.json', begin)
    baseline_jobs = [(entry, args.baseline / 'original' / entry['id'], args.out / 'cases' / entry['id'])
                     for entry in entries]
    source_jobs = [(row['id'], Path(row['variants']['original']['image']), row['rgb_sha256'], baseline, out,
                    choices.get(row['id'], {}), not args.skip_ruler) for row, baseline, out in baseline_jobs]
    with ProcessPoolExecutor(args.workers, initializer=mark_image_only) as pool:
        # Complete and persist every screenshot-only arm before any evaluator opens native truth.
        list(pool.map(_source_phase, source_jobs))
        source_receipts = {row['id']: digest(out / 'source-receipt.json') for row, _, out in baseline_jobs}
        save(args.out / 'source-receipts.json', source_receipts)
        rows = list(pool.map(_score_phase, baseline_jobs))
    groups = {'all': _group(rows)}
    for field in ('family', 'condition', 'split', 'archetype', 'palette_group', 'angle_group', 'light_group'):
        if all(field in row for row in rows):
            groups[field] = {value: _group([row for row in rows if row[field] == value])
                             for value in sorted({row[field] for row in rows})}
    groups['family_condition'] = {family: {kind: _group(matched) for kind in groups['condition']
                                           if (matched := [row for row in rows if row['family'] == family
                                                           and row['condition'] == kind])}
                                  for family in groups['family']}
    save(args.out / 'summary.json', dict(begin, groups=groups, source_receipts=source_receipts))


def main(argv=None):
    mark_image_only()
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='mode', required=True)
    verify = commands.add_parser('verify-front100', help='Rescore frozen baseline packs and verify provenance.')
    verify.add_argument('--baseline', type=Path, required=True)
    verify.add_argument('--out', type=Path, required=True)
    fixtures = commands.add_parser('make-fixtures', help='Describe a frozen capture split without opening label files.')
    fixtures.add_argument('--capture-root', type=Path, required=True)
    fixtures.add_argument('--baseline', type=Path, required=True)
    fixtures.add_argument('--split', choices=('train', 'validation', 'test'), required=True)
    fixtures.add_argument('--case', action='append', default=[])
    fixtures.add_argument('--frozen-receipt', type=Path)
    prepare = commands.add_parser('prepare', help='Prepare Appearance Grid artifacts using only selected RGB files.')
    prepare.add_argument('--baseline', type=Path, required=True)
    prepare.add_argument('--workers', type=int, default=1)
    prepare.add_argument('--reuse', action='append', type=Path, default=[], help='Reuse existing verified source packets.')
    compare = commands.add_parser('compare', help='Freeze all screenshot-only arms, then read scoring references.')
    compare.add_argument('--baseline', type=Path, required=True, help='Run folder containing fixtures.json and original/.')
    compare.add_argument('--out', type=Path, required=True)
    compare.add_argument('--proposals', type=Path, help='JSON or JSON.gz containing cases, keyed by frame ID and then surface ID.')
    compare.add_argument('--frozen-receipt', type=Path, help='Pre-test record identifying the frozen model and proposal rules.')
    compare.add_argument('--workers', type=int, default=1)
    compare.add_argument('--skip-ruler', action='store_true', help='Run the assembler and scoring smoke test without ruler inference.')
    args = parser.parse_args(argv)
    if args.mode == 'verify-front100':
        save(args.out, _verified_baseline(args.baseline))
    elif args.mode == 'make-fixtures':
        file = args.baseline / 'fixtures.json'
        selection = capture_fixtures(args.capture_root, args.split, ids=args.case, frozen_receipt=args.frozen_receipt)
        if file.exists():
            if read(file) != selection:
                raise ValueError(f'Use a new baseline directory for a different fixture selection: {file}')
        else:
            save(file, selection)
    else:
        if args.workers < 1:
            parser.error('--workers must be at least one')
        if args.mode == 'prepare':
            _prepare_baseline(args.baseline, args.workers, args.reuse)
        else:
            _compare(args)


if __name__ == '__main__':
    main()
