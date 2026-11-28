"""Measure photographed wall coverage, projected grid alignment and decoded export headroom."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_score_validation import _native_owners
from benchmark.expanded_scores import pooled_typed
from benchmark.expanded_wall_rulers import reference_chart
from benchmark.floating_cloud_replay import check_handoff
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import native_mask
from benchmark.floating_selective_replay import assemble_arm
from benchmark.front100_grid_match_provenance import audited_export, face_overlap, owner_counts
from benchmark.full_block_lattice import atlas
from benchmark.typed_structures import pooled_scores
from engine.atlas_count import rank_tile
from engine.geometry import UNIT, project


T = (np.arange(16) + .5) / 16
TEXELS = np.stack(np.meshgrid(T, T), axis=-1)
GRID_ARMS = ('exact-in-observed-masks', 'exact-all-visible-walls')


def reference(entry):
    frame = Path(entry['frame'])
    for filename, sha in entry['reference_sha256'].items():
        if digest(frame / filename) != sha:
            raise ValueError(f'Changed recorded reference: {frame / filename}')
    labels = read(frame / 'labels.json')
    pose = read(frame / 'camera.json')
    with np.load(frame / 'labels.npz', allow_pickle=False) as stored:
        owners = stored['face_id']
        _native_owners(labels, owners, stored['depth_z'], pose)
    faces = {face['id']: face for face in labels['faces']}
    blocks = {block['id']: block for block in labels['blocks']}
    wall = {key for key, f in faces.items() if not f['normal_world'][1]
            and blocks[f['block']].get('geometry_kind', 'full_cube') == 'full_cube'}
    return owners, faces, blocks, wall, np.asarray(labels['camera']['world_to_pixel_homogeneous'])


def mask_coverage(planes, owners, face_count):
    union = np.zeros(owners.shape, dtype=bool)
    best = np.zeros(face_count + 1, dtype=int)
    best_mask = np.full(len(best), -1)
    masks = []
    for plane in planes:
        n = plane.get('normal_camera')
        if n is None or abs(n[1]) >= .67 or not plane.get('support'):
            continue
        mask = native_mask(plane, owners.shape[::-1])
        if not mask.any():
            continue
        hits = np.bincount(owners[mask], minlength=len(best))
        improved = hits > best
        best[improved] = hits[improved]
        best_mask[improved] = len(masks)
        union |= mask
        masks.append(mask)
    return union, best, best_mask, masks


def native_matches(cells, owners, faces, blocks, wall):
    matched, exact = {}, set()
    examined = 0
    for cell in cells:
        quad = np.asarray(cell['quad'])
        if not np.isfinite(quad).all():
            continue
        examined += 1
        count = owner_counts(quad, owners)
        fid = max(count, key=count.get, default=0)
        if fid not in wall or 2 * count[fid] < sum(count.values()):
            continue
        iou, area = face_overlap(quad, faces[fid])
        if iou < .50:
            continue
        bid = blocks[faces[fid]['block']]
        typed = cell['block'].removeprefix('minecraft:') == bid['block_id'].removeprefix('minecraft:')
        if fid not in matched or iou > matched[fid]['iou']:
            matched[fid] = dict(iou=iou, block=cell['block'], area_ratio=area, chart=cell['chart'])
        if typed:
            exact.add(fid)
    return matched, exact, examined


def chart_cells(charts):
    for chart in charts:
        if not chart.get('H') or chart.get('normal_camera') is None or abs(chart['normal_camera'][1]) >= .67:
            continue
        h = np.asarray(chart['H'])
        allowed = set(map(tuple, chart['export_uv'])) if 'export_uv' in chart else None
        cells = [c for c in chart['cells'] if allowed is None or (c['u'], c['v']) in allowed]
        if not cells:
            continue
        uv = np.asarray([(cell['u'], cell['v']) for cell in cells])
        quads = project(h, uv[:, None, :] + UNIT)
        for cell, quad in zip(cells, quads, strict=True):
            yield dict(quad=quad, block=cell['block_id'], chart=chart['id'])


def aligned_summary(path, entry, data):
    owners, faces, blocks, wall, _ = data
    score, packed, _ = audited_export(path, entry)
    packet = read(path / 'charts.json')['charts']
    oriented = read(path / 'oriented-charts.json')['charts']
    assembly = read(path / 'assembly.json')
    offer, offer_typed, offered = native_matches(chart_cells(packet), owners, faces, blocks, wall)
    orient, _, ready = native_matches(chart_cells(oriented), owners, faces, blocks, wall)
    selected, selected_typed, _ = native_matches(packed, owners, faces, blocks, wall)
    proper = set(offer) & set(selected)
    return dict(score=score, counts=dict(grid_charts=len(packet), chart_cells=offered, grid_faces=len(offer),
        grid_face_ids=len(offer_typed), oriented_charts=len(oriented), oriented_wall_cells=ready,
        oriented_faces=len(orient), selected_charts=len(assembly['selected']), selected_wall_faces=len(selected),
        selected_wall_faces_above_80_iou=sum(v['iou'] >= .80 for v in selected.values()),
        selected_wall_face_ids=len(selected_typed), packed_blocks=len(packed), joins=len(assembly['joins']),
        lost_after_input_faces=len(offer.keys()-proper)), face_sets=dict(offers=sorted(offer), selected=sorted(selected))), offer


def exact_charts(data, rgb, eligible, best_mask=None, masks=None):
    owners, faces, blocks, wall, camera = data
    groups = defaultdict(list)
    for fid in sorted(wall & eligible):
        f = faces[fid]
        n = tuple(f['normal_world'])
        axis = next(i for i, value in enumerate(n) if value)
        coordinate = f['corners_world'][0][axis]
        groups[(f['surface_id'], n, coordinate)].append(f)
    kinds = {bid: b.get('geometry_kind', 'full_cube') for bid, b in blocks.items()}
    basis = camera[:, :3].copy()
    basis[:2] -= (np.array(owners.shape[::-1]) / 2)[:, None] * basis[2]
    basis /= np.linalg.norm(basis, axis=1, keepdims=True)
    out = []
    max_err = 0.
    for idx, ((_, normal, _), group) in enumerate(groups.items()):
        h, error = reference_chart(group, kinds, camera)
        inverse = np.linalg.inv(h)
        max_err = max(max_err, error)
        cells = []
        for f in group:
            coord = project(inverse, np.asarray(f['corners_px']))
            uv = np.rint(coord.min(0)).astype(int)
            if not np.allclose(np.sort(coord, axis=0), np.sort(UNIT + uv, axis=0), atol=1e-6, rtol=0):
                raise ValueError('Recorded face does not occupy one unit on the diagnostic chart')
            xy = np.floor(project(h, uv + TEXELS)).astype(int)
            x, y = xy[..., 0], xy[..., 1]
            mask = (x >= 0) & (x < owners.shape[1]) & (y >= 0) & (y < owners.shape[0])
            x, y = x.clip(0, owners.shape[1]-1), y.clip(0, owners.shape[0]-1)
            mask &= owners[y, x] == f['id']
            if best_mask is not None:
                mask &= masks[best_mask[f['id']]][y, x]
            material = rank_tile(dict(rgb=rgb[y, x], mask=mask), atlas())
            block = material['block_id']
            cells.append(dict(u=int(uv[0]), v=int(uv[1]), block_id=block or 'smooth_stone', fallback=block is None,
                              confidence=max(0., material['evidence'].get('correlation', 0.))))
        assert len({(c['u'], c['v']) for c in cells}) == len(cells)
        out.append(dict(id=f'recorded-wall-{idx}', H=h.tolist(), normal_camera=(basis @ normal).tolist(),
                        cells=cells, confidence=1.))
    return out, max_err


def replay_grid_arm(entry, out, original, planes, rgb, data, eligible, best_mask=None, masks=None):
    charts, error = exact_charts(data, rgb, eligible, best_mask, masks)
    new_packet = dict(original, charts=charts)
    if (out / 'case.json').is_file():
        if read(out / 'charts.json') != new_packet:
            raise ValueError(f'Saved reference-only grid is inconsistent: {out}')
        row, _ = aligned_summary(out, entry, data)
        return dict(row, max_reference_corner_error_px=error)
    out.parent.mkdir(parents=True, exist_ok=True)
    assembly = assemble_arm(new_packet, planes, rgb, {}, 2.5, out, save_trace=True)
    save(out / 'charts.json', new_packet)
    score, aligned = score_export(entry, out / 'reconstruction.zip', assembly)
    save(out / 'aligned-placements.json.gz', [[*p, material] for p, material in sorted(aligned.items())])
    save(out / 'case.json', dict(id=entry['id'], source_sha256=entry['rgb_sha256'], score=score,
        charts_sha256=digest(out / 'charts.json'), oriented_charts_sha256=digest(out / 'oriented-charts.json'),
        assembly_sha256=digest(out / 'assembly.json')))
    row, _ = aligned_summary(out, entry, data)
    return dict(row, max_reference_corner_error_px=error)


def checkpoints(entry, directory, source_packet_sha, data):
    result = {}
    directory = directory / 'native-checkpoints' / 'original' / entry['id']
    receipt = directory / 'checkpoint.json'
    if not receipt.is_file():
        return result
    trace = read(receipt)
    if trace['source_sha256'] != entry['rgb_sha256'] or trace['final_chart_sha256'] != source_packet_sha:
        raise ValueError(f"Checkpoint replay input differs for {entry['id']}")
    owners, faces, blocks, wall, _ = data
    for key, filename in (('baseline_seed', 'seed-charts.json'), ('baseline_expanded', 'expanded-charts.json')):
        chart = read(directory / filename)
        found, typed, proposals = native_matches(chart_cells(chart['charts']), owners, faces, blocks, wall)
        result[key] = dict(grid_faces=len(found), grid_face_ids=len(typed), chart_cells=proposals)
    return result


def checkpoint_job(args):
    entry, baseline, directory = args
    cv2.setNumThreads(1)
    return entry['id'], checkpoints(entry, directory, digest(baseline / 'charts.json'), reference(entry))


def job(inputs):
    entry, locations, out, checkpoint_root, run_exact = inputs
    cv2.setNumThreads(1)
    name = entry['id']
    source = Path(entry['variants']['original']['image'])
    if digest(source) != entry['rgb_sha256']:
        raise ValueError(f'Changed screenshot: {source}')
    base = locations['baseline']
    handoff = base / 'source-handoff'
    original = read(base / 'charts.json')
    check_handoff(original, handoff, entry['rgb_sha256'])
    planes = read(handoff / 'surfaces.json')['planes']
    data = reference(entry)
    owners, faces, blocks, wall, _ = data
    union, best, best_mask, masks = mask_coverage(planes, owners, len(faces))
    retained = {fid for fid in wall if 2 * best[fid] >= faces[fid]['visible_pixels']}
    visible = np.isin(owners, list(wall))
    counts = read(handoff / 'counts.json')['surfaces']
    row = dict(id=name, split=entry['split'], family=entry['family'], wall_faces=len(wall),
               wall_blocks=len({faces[f]['block'] for f in wall}), masks=len(planes), vertical_masks=len(masks),
               wall_pixels=int(visible.sum()), wall_pixels_in_vertical_masks=int((visible & union).sum()),
               faces_with_mask=len(retained), counters=len(counts), arms={})
    summaries = {}
    for label, path in locations.items():
        signature = tuple(digest(path / filename) for filename in (
            'case.json', 'charts.json', 'oriented-charts.json', 'assembly.json', 'reconstruction.zip'))
        if signature not in summaries:
            summaries[signature] = aligned_summary(path, entry, data)
        row['arms'][label], offered = summaries[signature]
        if label == 'baseline':
            row['source_grid_perfect_assembly_ceiling'] = len({faces[f]['block'] for f in offered})
    row.update(checkpoints(entry, checkpoint_root, digest(base / 'charts.json'), data))
    if run_exact:
        with Image.open(source) as opened:
            rgb = np.asarray(opened.convert('RGB'))
        a = out / GRID_ARMS[0] / 'original' / name
        b = out / GRID_ARMS[1] / 'original' / name
        row['arms'][GRID_ARMS[0]] = replay_grid_arm(entry, a, original, planes, rgb, data, retained, best_mask, masks)
        row['arms'][GRID_ARMS[1]] = replay_grid_arm(entry, b, original, planes, rgb, data, wall)
    return row


def aggregate(rows):
    result = {}
    for arm in sorted({a for row in rows for a in row['arms']}):
        cases = [r for r in rows if arm in r['arms']]
        receipts = [r['arms'][arm] for r in cases]
        counts = Counter()
        for row in receipts:
            counts.update(row['counts'])
        result[arm] = dict(frames=len(cases), wall_faces=sum(r['wall_faces'] for r in cases),
            geometry=pooled_scores([r['score']['geometry'] for r in receipts]),
            scores=pooled_typed([r['score']['scores'] for r in receipts]), counts=dict(counts),
            empty=sum(r['counts']['packed_blocks'] == 0 for r in receipts),
            unresolved=sum(r['score']['registration_status']=='unresolved' for r in receipts))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('fixtures', 'baseline', 'out'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--arm', action='append', default=[], metavar='NAME=ROOT')
    parser.add_argument('--workers', type=int, default=3)
    parser.add_argument('--case', nargs='+')
    parser.add_argument('--exact', action='store_true')
    parser.add_argument('--checkpoint-root', type=Path)
    parser.add_argument('--checkpoints-only', action='store_true', help='Add verified checkpoints to a saved report')
    args = parser.parse_args()
    checkpoint_root = args.checkpoint_root or args.out
    entries = read(args.fixtures)['cases']
    if args.checkpoints_only:
        path = args.out / 'report.json'
        report = read(path)
        if report['fixture_sha256'] != digest(args.fixtures):
            raise ValueError('Saved report used a different fixture')
        rows = {row['id']: row for row in report['cases']}
        jobs = [(entry, args.baseline / 'original' / entry['id'], checkpoint_root)
                for entry in entries if entry['id'] in rows]
        with ProcessPoolExecutor(args.workers) as pool:
            for name, extra in pool.map(checkpoint_job, jobs):
                rows[name].update(extra)
        save(path, report)
        print(f"{sum('baseline_seed' in row for row in rows.values())}/{len(rows)} checkpointed", flush=True)
        return
    methods = {'baseline': args.baseline}
    for item in args.arm:
        name, path = item.split('=', 1)
        methods[name] = Path(path)
    jobs = []
    for entry in entries:
        if args.case and entry['id'] not in args.case:
            continue
        folders = {name: path / 'original' / entry['id'] for name, path in methods.items()}
        missing = [label for label, path in folders.items() if not (path / 'case.json').is_file()]
        if missing:
            parser.error(f"{entry['id']} is missing completed exports for {', '.join(missing)}")
        jobs.append((entry, folders, args.out, checkpoint_root, args.exact))
    if not jobs:
        parser.error('No frame has all requested completed exports')
    rows = []
    with ProcessPoolExecutor(args.workers) as pool:
        for row in pool.map(job, jobs):
            rows.append(row)
            print(row['id'], row['faces_with_mask'], row['wall_faces'],
                  [(k, a['counts']['selected_wall_faces']) for k, a in row['arms'].items()], flush=True)
    save(args.out / 'report.json', dict(fixture_sha256=digest(args.fixtures), cases=rows, aggregate=aggregate(rows)))


if __name__ == '__main__':
    main()
