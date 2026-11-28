"""Replay source-only grid direction changes on the frozen Front 100 diagnostic pilot."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference
from benchmark.expanded_wall_rulers import jacobian, resample
from benchmark.floating_cloud_replay import check_handoff
from benchmark.floating_edge_aligned_ruler import aligned, gather, vanishing
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import border_filter, native_mask
from benchmark.floating_selective_replay import assemble_arm
from benchmark.mask_blocks import decoded_pack
from engine.floating_sky import sky_support
from engine.geometry import project
from runtime.mode import image_only


LOCAL_ARMS = ('classical-lines', 'deeplsd-weighted-lines', 'spatially-checked-lines')


def export_support(chart, mask):
    y, x = np.where(mask)
    xy = np.column_stack((x, y)) + .5
    uv = np.floor(project(np.linalg.inv(chart['H']), xy)).astype(np.int64)
    cells = [(cell['u'], cell['v']) for cell in chart['cells']]
    allowed = np.asarray(chart.get('export_uv', cells), dtype=np.int64)
    pairs = np.dtype((np.void, 2 * uv.dtype.itemsize))
    inside = np.isin(np.ascontiguousarray(uv).view(pairs), np.ascontiguousarray(allowed).view(pairs)).ravel()
    support = np.zeros_like(mask)
    support[y[inside], x[inside]] = True
    return support, xy[inside]


def learned_weights(lines, distance):
    """Use DeepLSD's cached native line distance as support for detected RGB segments."""
    weighted = []
    for line in lines:
        ends = np.asarray(line['ends'])
        points = (ends[0] + np.linspace(.08, .92, 11)[:, None] * (ends[1] - ends[0])).astype(int)
        x, y = points.T
        proximity = np.exp(-distance[y, x] / 1.25).mean()
        weighted.append(dict(line, weight=float(line['weight'] * proximity)))
    return weighted


def angular_loss(lines, point):
    ends = np.asarray([line['ends'] for line in lines])
    tangents = ends[:, 1] - ends[:, 0]
    rays = point[:2] - ends.mean(axis=1) * point[2]
    sine = np.abs(tangents[:, 0] * rays[:, 1] - tangents[:, 1] * rays[:, 0])
    sine /= np.maximum(1e-9, np.linalg.norm(rays, axis=1) * np.linalg.norm(tangents, axis=1))
    degrees = np.degrees(np.arcsin(sine.clip(0, 1)))
    return float(np.average(np.minimum(degrees, 8), weights=[line['weight'] for line in lines]))


def spatial_check(lines, distance, incumbent, center, extent, direction):
    # Separate long segments by their position perpendicular to their tangent.
    # The far side's angular residual cannot choose a point that was fitted to it.
    across = np.array([-direction[1], direction[0]])
    ranked = sorted(lines, key=lambda line: np.asarray(line['ends']).mean(0) @ across)
    lo, hi = len(ranked) * 45 // 100, len(ranked) * 55 // 100
    a, b = ranked[:lo], ranked[hi:]
    trials = []
    if min(len(a), len(b)) < 4:
        return None, trials
    for training, validation in ((a, b), (b, a)):
        before = angular_loss(validation, incumbent)
        for name, sample in (('classical', training), ('deeplsd', learned_weights(training, distance))):
            point, proof = vanishing(sample, center, extent)
            after = angular_loss(validation, point) if point is not None else None
            trials.append(dict(method=name, before=before, after=after, train=len(training), val=len(validation),
                               fit_accepted=proof['accepted']))
    for method, sample in (('classical', lines), ('deeplsd', learned_weights(lines, distance))):
        own = [trial for trial in trials if trial['method'] == method]
        if all(t['after'] is not None and t['after'] + .20 <= .85 * t['before'] for t in own):
            return vanishing(sample, center, extent)[0], trials
    return None, trials


def shape_candidates(h, anchor, points, offers):
    center = project(h, anchor)
    length = np.linalg.norm(jacobian(h, anchor), axis=0)
    sample = points[::11]
    homogeneous = np.column_stack((project(np.linalg.inv(h), sample), np.ones(len(sample))))
    old_w = homogeneous @ h[2]
    shapes = {}
    for arm, vps in offers.items():
        if all(point is None for point in vps):
            continue
        candidate = aligned(h, vps, anchor)
        new_w = homogeneous @ candidate[2]
        # Reject a horizon crossing or a collapse in ground scale within the supported chart.
        scale = (new_w / old_w) * ((h @ np.r_[anchor, 1])[-1] / (candidate @ np.r_[anchor, 1])[-1])
        if not np.isfinite(candidate).all() or abs(np.linalg.det(candidate)) < 1e-10 or (scale <= .20).any():
            continue
        np.testing.assert_allclose(project(candidate, anchor), center, atol=1e-7)
        np.testing.assert_allclose(np.linalg.norm(jacobian(candidate, anchor), axis=0), length, rtol=1e-7)
        shapes[arm] = candidate
    return shapes


def fit_shapes(rgb, support, points, h, distance):
    center = np.median(points, axis=0)
    anchor = project(np.linalg.inv(h), center)
    initial_j = jacobian(h, anchor)
    length = np.linalg.norm(initial_j, axis=0)
    extent = float(np.ptp(points, axis=0).max())
    offers = {arm: [] for arm in LOCAL_ARMS}
    axes = []
    for axis, lines in enumerate(gather(rgb, support, h)):
        raw, raw_audit = vanishing(lines, center, extent)
        deep, deep_audit = vanishing(learned_weights(lines, distance), center, extent)
        checked, trials = spatial_check(lines, distance, h[:, axis], center, extent, initial_j[:, axis] / length[axis])
        for arm, vp in zip(offers, (raw, deep, checked), strict=True):
            offers[arm].append(vp)
        axes.append(dict(segments=len(lines), classical=raw_audit['accepted'], deeplsd=deep_audit['accepted'],
                         check=trials))
    shapes = {'identity': h, **shape_candidates(h, anchor, points, offers)}
    return shapes, dict(anchor=anchor.tolist(), center=center.tolist(), pitch=length.tolist(), axes=axes)


def upright_segments(rgb, sky):
    height, width = sky.shape
    minimum = max(25., .035 * height)
    found = cv2.createLineSegmentDetector(cv2.LSD_REFINE_STD).detect(cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY))[0]
    segments = []
    for detected in ([] if found is None else found[:, 0]):
        ends = detected.reshape(2, 2) + .5
        step = ends[1] - ends[0]
        length = np.linalg.norm(step)
        if length < minimum or abs(step[1]) / length < np.cos(np.radians(24.)):
            continue
        xy = (ends[0] + np.linspace(.08, .92, 11)[:, None] * step).astype(int)
        x, y = xy.T.clip([[0], [0]], [[width - 1], [height - 1]])
        if sky[y, x].mean() >= .8:
            continue
        segments.append(dict(ends=ends.tolist(), weight=float(min(length, .33 * height)), length=float(length)))
    return segments


def centered_point(segments, center, height):
    if len(segments) < 3:
        return None
    # In an upright camera, the vertical vanishing point lies on the middle column.
    # Include directions at infinity and finite vanishing points beyond the frame.
    curvature = np.linspace(-1.8, 1.8, 721)
    candidates = np.column_stack((center[0] * curvature, height + center[1] * curvature, curvature))
    return min(candidates, key=lambda p: angular_loss(segments, p))


def fit_upright(rgb, sky, points, h):
    height, width = sky.shape
    view_center = np.array([width, height]) / 2.
    center = np.median(points, axis=0)
    anchor = project(np.linalg.inv(h), center)
    j = jacobian(h, anchor)
    axis = int(np.argmax(abs(j[1]) / np.linalg.norm(j, axis=0)))
    lines = upright_segments(rgb, sky)
    lines.sort(key=lambda line: np.asarray(line['ends']).mean(0)[0])
    lo, hi = len(lines) * 45 // 100, len(lines) * 55 // 100
    left, right = lines[:lo], lines[hi:]
    audit = dict(axis=axis, segments=len(lines), offers={})
    if min(len(left), len(right)) < 4:
        return {}, audit
    fits = {
        'shared-upright-lines': lambda x: vanishing(x, view_center, max(width, height))[0],
        'centered-upright-lines': lambda x: centered_point(x, view_center, height),
    }
    offers = {}
    for name, fit in fits.items():
        trials = []
        for train, val in ((left, right), (right, left)):
            before = angular_loss(val, h[:, axis])
            point = fit(train)
            after = angular_loss(val, point) if point is not None else None
            trials.append(dict(before=before, after=after, train=len(train), val=len(val)))
        accepted = all(t['after'] is not None and t['after'] + .20 <= .85 * t['before'] for t in trials)
        point = fit(lines) if accepted else None
        audit['offers'][name] = dict(trials=trials, vp=point.tolist() if point is not None else None)
        if point is not None:
            offers[name] = [point if i == axis else None for i in range(2)]
    return shape_candidates(h, anchor, points, offers), audit


def replay(job):
    entry, baseline, fields, provenance, out, direction = job
    cv2.setNumThreads(1)
    name = entry['id']
    saved = baseline / 'original' / name
    receipt = read(saved / 'case.json')
    source = Path(entry['variants']['original']['image'])
    if (digest(source) != entry['rgb_sha256'] or digest(saved / 'charts.json') != receipt['charts_sha256']
            or digest(saved / 'assembly.json') != receipt['assembly_sha256']
            or digest(saved / 'reconstruction.zip') != receipt['score']['pack_sha256']):
        raise ValueError(f'Input receipts differ for {name}')
    packet = read(saved / 'charts.json')
    handoff = saved / 'source-handoff'
    check_handoff(packet, handoff, entry['rgb_sha256'])
    planes = read(handoff / 'surfaces.json')['planes']
    by_id = {p['id']: p for p in planes}
    baseline_assembly = read(saved / 'assembly.json')
    eligible = [c for c in packet['charts'] if c['id'] in baseline_assembly['selected'] and c['id'] in by_id
                and len(c['cells']) >= 24 and abs(c['normal_camera'][1]) < .67]
    chart = max(eligible, key=lambda c: len(c['cells']), default=None)
    report = dict(id=name, chart=chart['id'] if chart else None, arms={})
    if chart is None:
        return report
    products = {}
    with image_only():
        image = Image.open(source).convert('RGB')
        rgb = np.asarray(image)
        sky = sky_support(image)
        support, points = export_support(chart, native_mask(by_id[chart['id']], image.size))
        if len(points) < 100:
            return report
        old = np.asarray(chart['H'])
        if direction == 'upright':
            shapes, audit = fit_upright(rgb, sky, points, old)
        else:
            distance_path = fields / provenance['file']
            if provenance['source_sha256'] != entry['rgb_sha256'] or digest(distance_path) != provenance['sha256']:
                raise ValueError(f'DeepLSD and source receipts differ for {name}')
            with np.load(distance_path, allow_pickle=False) as data:
                distance = data['distance'].astype(np.float32)
            if distance.shape != sky.shape:
                raise ValueError(f'DeepLSD and source dimensions differ for {name}')
            shapes, audit = fit_shapes(rgb, support, points, old, distance)
        report['fit'] = audit
        for arm, warp in shapes.items():
            folder = out / arm / 'original' / name
            seed = {k: v for k, v in chart.items() if k not in ('export_uv', 'export_cells')}
            fitted = resample(seed, warp, support, rgb, points)
            updated, drops = border_filter([fitted], sky)
            proposal = dict(packet, charts=[updated[0] if c is chart else c for c in packet['charts']])
            folder.parent.mkdir(parents=True, exist_ok=True)
            assembly = assemble_arm(proposal, planes, rgb, {}, 2.5, folder, save_trace=True)
            save(folder / 'charts.json', proposal)
            products[arm] = (folder, assembly, drops, warp)
    reference = load_reference(entry)
    for arm, (folder, assembly, drops, warp) in products.items():
        score, world = score_export(entry, folder / 'reconstruction.zip', assembly, reference=reference)
        baseline_world = {tuple(row[:3]): row[3] for row in read(saved / 'aligned-placements.json.gz')}
        before, after = baseline_world.keys(), world.keys()
        truth = reference.truth
        change = dict(gained_correct=len((after - before) & truth.keys()), lost_correct=len((before - after) & truth.keys()),
                      gained_extra=len((after - before) - truth.keys()), removed_extra=len((before - after) - truth.keys()))
        if len(decoded_pack(folder / 'reconstruction.zip')) != score['exported']:
            raise ValueError(f'Unexpected exported count for {name}')
        save(folder / 'case.json', dict(receipt, score=score, charts_sha256=digest(folder / 'charts.json'),
             assembly_sha256=digest(folder / 'assembly.json'), oriented_charts_sha256=digest(folder / 'oriented-charts.json')))
        save(folder / 'aligned-placements.json.gz', [[*p, material] for p, material in sorted(world.items())])
        report['arms'][arm] = dict(score=score, change=change, sky_drops=drops, warp=warp.tolist(), selected=assembly['selected'])
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('fixtures', 'baseline', 'out'):
        parser.add_argument('--' + key, required=True, type=Path)
    parser.add_argument('--fields', type=Path)
    parser.add_argument('--cases', nargs='+')
    parser.add_argument('--direction', choices=('local', 'upright'), default='local')
    parser.add_argument('--workers', type=int, default=3)
    args = parser.parse_args()
    if args.direction == 'local' and args.fields is None:
        parser.error('--fields is required for local direction fits')
    records = read(args.fixtures)['cases']
    if args.cases:
        records = [record for record in records if record['id'] in args.cases]
        if {record['id'] for record in records} != set(args.cases):
            parser.error('A selected case is absent from the frozen fixtures')
    provenance = read(args.fields / 'manifest.json') if args.direction == 'local' else {}
    fields = provenance.get('fields', {})
    jobs = [(record, args.baseline, args.fields, fields.get(record['id']), args.out, args.direction) for record in records]
    args.out.mkdir(parents=True)
    with ProcessPoolExecutor(args.workers) as pool:
        for row in pool.map(replay, jobs):
            print(row['id'], row['chart'], list(row['arms']), flush=True)
            save(args.out / 'audit' / (row['id'] + '.json'), row)
    save(args.out / 'inputs.json', dict(fixtures=digest(args.fixtures), reference_revision='e5d37d6',
         deep_lsd_checkpoint=provenance.get('checkpoint_sha256'), direction=args.direction,
         cases=[record['id'] for record in records]))


if __name__ == '__main__':
    main()
