"""Test whether old photographed corners can attach a donor to a fixed anchor."""

import argparse
from collections import defaultdict
from pathlib import Path

import numpy as np
from PIL import Image

from benchmark import relative_face_assembly as solver
from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference, pooled_typed
from benchmark.floating_appearance_join import attach, witnesses
from benchmark.floating_expanded_run import score_export
from benchmark.mask_blocks import decoded_pack
from benchmark.typed_structures import pooled_scores
from engine.export import JAVA_26_3_FORMAT, write_pack
from engine.geometry import project
from engine.surface_model import SETTINGS, intrinsic
from runtime.mode import image_only


BASELINE = '2dfdc52dde7ddf46a34e279fc7de43ac40f6e10f'
DEVELOPMENT = {
    'additional-views': {'validation-cloister3-cool-high-right'},
    'afternoon-full': {'front-060-terrace-full-afternoon', 'front-080-gabled-hall-full-afternoon'},
    'morning-full': {'front-080-gabled-hall-full-morning'},
    'noon': {'front-080-gabled-hall-full-noon'},
}
TRANSFER = {
    'noon': {'005', '016', '031', '033', '047', '051', '075', '081', '091', '096'},
    'afternoon-full': {'032', '066', '088', '094'},
    'new-layouts': {'validation-cloister1-earth-high-right', 'validation-cloister2-cool-low-left',
                    'test-twinspire1-earth-high-right', 'train-arcbridge3-earth-low-left'},
}


def measured_segment(chart, pixels):
    """Find unit endpoints and ensure that a measured cell owns the segment."""
    matrix = np.asarray(chart['H'])
    try:
        with np.errstate(divide='ignore', invalid='ignore'):
            uv = project(np.linalg.inv(matrix), pixels)
    except np.linalg.LinAlgError:
        return None
    if not np.isfinite(uv).all():
        return None
    knots = np.rint(uv).astype(int)
    delta = np.abs(knots[1] - knots[0])
    if np.abs(uv - knots).max() > .19 or delta.sum() != 1:
        return None
    projected = project(matrix, knots)
    error = float(np.linalg.norm(projected - pixels, axis=1).max())
    if not np.isfinite(error) or error > min(5., .19 * np.linalg.norm(pixels[1] - pixels[0])):
        return None
    start = knots.min(axis=0)
    neighbor = start - delta[::-1]
    cells = {(c['u'], c['v']) for c in chart['cells']}
    if tuple(start) not in cells and tuple(neighbor) not in cells:
        return None
    axes = np.stack([solver.axis_vector(axis) for axis in chart['axes']])
    return knots @ axes


def camera_fit(chart, origin, k):
    """Fit local-world camera coordinates independently from a chart's two unit tangents."""
    uv = witnesses(chart, np.eye(2))
    if uv is None:
        return None
    center = np.median(uv, axis=0)
    lifted = np.linalg.solve(k, chart['H'])
    if (lifted @ [*center, 1.])[2] < 0:
        lifted *= -1
    lengths = np.linalg.norm(lifted[:, :2], axis=0)
    if np.min(lengths) < 1e-8:
        return None
    left, _, right = np.linalg.svd(lifted[:, :2] / lengths, full_matrices=False)
    tangents = left @ right
    basis = np.stack([solver.axis_vector(axis) for axis in chart['axes']])
    rotation = np.column_stack((tangents, np.cross(*tangents.T))) @ np.vstack((basis, np.cross(*basis)))
    center_world = origin + center @ basis
    translations = (lifted @ [*center, 1.])[None, :] / lengths[:, None] - center_world @ rotation.T
    world = uv @ basis + origin
    raw = uv @ lifted[:, :2].T + lifted[:, 2]
    return rotation, translations, world, raw[None, :, :] / lengths[:, None, None]


def camera_agreement(a, oa, b, ob, size):
    """Check both measured walls behind the corner across their visible faces."""
    fov = SETTINGS['assumed_vertical_fov_degrees']
    k = intrinsic(size, size[1] / (2 * np.tan(np.deg2rad(fov / 2))))
    anchor, donor = camera_fit(a, np.asarray(oa), k), camera_fit(b, np.asarray(ob), k)
    if anchor is None or donor is None:
        return dict(reason='insufficient unit-size witnesses')
    ra, ta, wa, aa = anchor
    rb, tb, wb, bb = donor
    angle = np.rad2deg(np.arccos(np.clip((np.trace(ra.T @ rb)-1.)/2., -1., 1.)))
    ahead = wb @ ra.T + ta[:, None, :]
    back = wa @ rb.T + tb[:, None, :]
    outer_error = max(np.quantile(np.linalg.norm(ahead[:, None] - bb[None, :], axis=-1), .9),
                      np.quantile(np.linalg.norm(back[:, None] - aa[None, :], axis=-1), .9))
    return dict(reason='compatible' if angle <= 6 and outer_error <= .75 else 'chart cameras disagree',
                rotation_degrees=float(angle), p90_endpoint_difference_blocks=float(outer_error),
                anchor_witnesses=len(wa), donor_witnesses=len(wb))


def fix_corner(main, old, charts, joins, *, minimum, max_overlap, camera_size=None):
    """Append one unambiguous disconnected component while holding the anchor fixed."""
    ids = [c['id'] for c in charts]
    groups, _, _ = solver.solve_origins(len(charts), joins)
    owners = {ids[index]: group for group in groups for index in group}
    anchor = main['origins']
    votes = defaultdict(lambda: defaultdict(set))
    for seam in old['joins']:
        a, b = seam['chart_ids']
        if (seam['kind'] != 'edge' or seam['edges'] < minimum or
                not {a, b}.issubset(old['selected']) or a not in owners or b not in owners):
            continue
        if (a in anchor) == (b in anchor):
            continue
        a, b = (a, b) if a in anchor else (b, a)
        ca, cb = charts[ids.index(a)], charts[ids.index(b)]
        if abs(ca['normal_axis']) == abs(cb['normal_axis']):
            continue
        group = owners[b]
        if any(ids[n] in anchor for n in group):
            continue
        root = min(group)
        for edge in seam['image_edges']:
            points = np.asarray(edge)
            left, right = (measured_segment(chart, points) for chart in (ca, cb))
            if left is None or right is None:
                continue
            shifts = left - right
            if np.array_equal(shifts[0], shifts[1]):
                offset = tuple(anchor[a] + shifts[0] - group[ids.index(b)])
                votes[root][offset].add((a, b, tuple(sorted(map(tuple, left)))))
    offers = []
    for root, choices in votes.items():
        for offset, witnesses in choices.items():
            if len(witnesses) >= minimum:
                offers.append((root, offset, witnesses))
    if len(offers) != 1:
        return dict(offers=len(offers), accepted=False)
    root, offset, witnesses = offers[0]
    group = owners[ids[root]]
    new_origins, cells = {}, {}
    for index in sorted(group, key=lambda n: -charts[n].get('confidence', 0.)):
        chart = charts[index]
        origin = group[index] + offset
        u, v = (solver.axis_vector(axis) for axis in chart['axes'])
        n = solver.axis_vector(chart['normal_axis'])
        base = origin + np.minimum(0, u) + np.minimum(0, v) - np.maximum(0, n)
        allowed = set(map(tuple, chart['export_uv'])) if 'export_uv' in chart else None
        for cell in chart['cells']:
            uv = cell['u'], cell['v']
            if allowed is None or uv in allowed:
                point = tuple((base + uv[0] * u + uv[1] * v).tolist())
                cells.setdefault(point, cell)
        new_origins[chart['id']] = origin.tolist()
    overlap = cells.keys() & main['blocks'].keys()
    if not cells or len(overlap) > max_overlap * len(cells) or len(overlap) == len(cells):
        return dict(offers=1, accepted=False, reason='empty or occupied coordinates',
                    occupied=len(overlap), offered_cells=len(cells))
    pairs = sorted({(a, b) for a, b, _ in witnesses})
    agreement = []
    if camera_size is not None:
        for a, b in pairs:
            proof = camera_agreement(charts[ids.index(a)], anchor[a],
                                     charts[ids.index(b)], new_origins[b], camera_size)
            agreement.append(dict(anchor=a, donor=b, **proof))
        if any(proof['reason'] != 'compatible' for proof in agreement):
            return dict(offers=1, accepted=False, reason='incompatible camera fits',
                        occupied=len(overlap), offered_cells=len(cells), camera=agreement)
    for point in overlap:
        del cells[point]
    main['origins'].update(new_origins)
    main['blocks'].update({p: c['block_id'] for p, c in cells.items()})
    main['assigned'].update(p for p, c in cells.items() if not c.get('fallback'))
    return dict(offers=1, accepted=True, cells=len(cells), occupied=len(overlap), donor_origins=new_origins,
                anchor_pairs=pairs, witnesses=len(witnesses), camera=agreement)


def run_case(entry, bank, earlier, current, out, minimum, max_overlap, validate_camera):
    name = entry['id']
    source = Path(entry['variants']['original']['image'])
    if digest(source) != entry['rgb_sha256']:
        raise ValueError(f'Changed source screenshot: {name}')
    chart_file = bank / 'oriented-charts.json'
    assembly_path = bank / 'assembly.json'
    pack = bank / 'reconstruction.zip'
    old_path = earlier / 'assembly.json'
    for folder, checks in ((bank, [(chart_file, 'oriented_charts_sha256'),
                                   (assembly_path, 'assembly_sha256')]),
                           (earlier, [(old_path, 'assembly_sha256')])):
        receipt = read(folder / 'case.json')
        if receipt['source_sha256'] != entry['rgb_sha256'] or any(
                digest(path) != receipt[key] for path, key in checks):
            raise ValueError(f'Changed replay handoff: {folder}')
    expected = current['candidate']
    if digest(pack) != current['baseline']['pack_sha256']:
        raise ValueError(f'Changed archived Appearance Grid pack: {name}')
    charts = read(chart_file)['charts']
    assembly, old = read(assembly_path), read(old_path)
    with image_only(), Image.open(source) as image:
        main = dict(origins=dict(assembly['selected_origins']), blocks=decoded_pack(pack),
                    assigned=set(map(tuple, assembly['assigned'])))
        joins = assembly['joins']
        checks = attach(charts, main, joins, image.size, {})
        if checks != current['checks']:
            raise ValueError(f'Current anchor replay differs: {name}')
        before = dict(main['blocks'])
        result = fix_corner(main, old, charts, joins, minimum=minimum, max_overlap=max_overlap,
                            camera_size=image.size if validate_camera else None)
    base = dict(assembly, size=len(before), assigned=sorted(
        p for p in main['assigned'] if p in before))
    reference = load_reference(entry)
    baseline_pack = out / 'current.zip'
    out.mkdir(parents=True, exist_ok=True)
    write_pack(baseline_pack, {p: b.removeprefix('minecraft:') for p, b in before.items()}, JAVA_26_3_FORMAT)
    baseline, before_aligned = score_export(entry, baseline_pack, base, reference=reference)
    if any(value != expected[key] for key, value in baseline.items() if key != 'pack_sha256'):
        raise ValueError(f'Current scored result differs: {name}')
    final, after_aligned = baseline, before_aligned
    if result['accepted']:
        output = out / 'corner.zip'
        ids = {p: b.removeprefix('minecraft:') for p, b in main['blocks'].items()}
        write_pack(output, ids, JAVA_26_3_FORMAT)
        if decoded_pack(output) != {p: 'minecraft:' + b for p, b in ids.items()}:
            raise ValueError(f'Export differs from agreed placements: {name}')
        final_assembly = dict(assembly, size=len(main['blocks']), assigned=sorted(main['assigned']),
                              selected=sorted(main['origins']), selected_origins=main['origins'])
        final, after_aligned = score_export(entry, output, final_assembly, reference=reference)
        save(out / 'assembly.json', final_assembly)
    added = after_aligned.keys() - before_aligned.keys()
    removed = before_aligned.keys() - after_aligned.keys()
    truth = reference.truth.keys()
    return dict(id=name, source_sha256=entry['rgb_sha256'], minimum=minimum, max_overlap=max_overlap, corner=result,
                baseline=baseline, candidate=final, chart_sha256=digest(chart_file),
                gained=len(added & truth), lost=len(removed & truth),
                extra_added=len(added - truth), extra_removed=len(removed - truth))


def choose_jobs(runs, phase):
    selection = {'development': DEVELOPMENT, 'transfer': TRANSFER,
                 'repeated-views': {'additional-views': None}}[phase]
    headroom = runs / 'floating-grid-headroom-round'
    earlier = {
        'noon': runs / 'front100-expanded-split-border-20261128',
        **{f'{light}-full': runs / 'front100-lighting-material-round' / f'{light}-baseline'
           for light in ('morning', 'afternoon')},
        **{k: headroom / 'baseline' / k for k in ('additional-views', 'new-layouts')},
    }
    anchors = runs / 'floating-appearance-grid-promotion/anchored-replay-integrity'
    for category, names in selection.items():
        bank = headroom / 'grid-bank' / f'guard-{category}' / 'appearance'
        current = {r['id']: r for r in read(anchors / category / 'rows.json.gz')}
        fixtures = bank / 'fixtures.json'
        if digest(fixtures) != digest(earlier[category] / 'fixtures.json'):
            raise ValueError(f'Input manifests differ: {category}')
        saved_cases = read(fixtures)['cases']
        if names is None:
            cases = [e for e in saved_cases if not e['id'].startswith('validation-cloister3-')]
        else:
            cases = [e for e in saved_cases if e['id'] in names or e['id'].split('-')[1] in names]
        if names is not None and len(cases) != len(names):
            raise ValueError(f'Missing frozen frame: {category}')
        for case in cases:
            leaf = Path('original') / case['id']
            yield case, bank / leaf, earlier[category] / leaf, current[case['id']]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('runs', type=Path)
    parser.add_argument('out', type=Path)
    parser.add_argument('phase', choices=('development', 'transfer', 'repeated-views'))
    parser.add_argument('--minimum', type=int, default=2)
    parser.add_argument('--max-overlap', type=float, default=0.)
    parser.add_argument('--validate-camera', action='store_true')
    args = parser.parse_args()
    rows = []
    for entry, bank, earlier, current in choose_jobs(args.runs, args.phase):
        row = run_case(entry, bank, earlier, current, args.out / entry['id'], args.minimum, args.max_overlap,
                       args.validate_camera)
        rows.append(row)
        print(entry['id'], row['corner'], row['gained'], row['lost'], row['extra_added'], flush=True)
    scores = {arm: dict(placement=pooled_scores([row[arm]['geometry'] for row in rows]),
                        material=pooled_typed([row[arm]['scores'] for row in rows]))
              for arm in ('baseline', 'candidate')}
    save(args.out / 'comparison.json', dict(revision=BASELINE, phase=args.phase, scores=scores, rows=rows,
                                            validate_camera=args.validate_camera))


if __name__ == '__main__':
    main()
