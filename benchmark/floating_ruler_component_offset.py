"""Fit a shared source projection on joined charts, then test detached rigid offsets."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference
from benchmark.floating_detached_placement_oracle import merge, save_pack, typed
from benchmark.floating_v1_export_filter import with_visible_export
from benchmark.floating_wall_grid_headroom import aligned_summary, reference
from benchmark.mask_blocks import decoded_pack
from benchmark.relative_face_assembly import assemble, axis_vector
from engine.geometry import project
from runtime.mode import image_only


ARMS = {'source-rigid-strict': (2.5, .28, 1.), 'source-rigid-wide': (5., .48, .6)}
OFFSETS = np.array([[0, 0, 0], [1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]])


def sample(origins, charts):
    spaces, image, owners = [], [], []
    for name, origin in origins.items():
        chart = charts[name]
        n = axis_vector(chart['normal_axis'])
        if n[1]:
            continue
        allowed = set(map(tuple, chart['export_uv'])) if 'export_uv' in chart else None
        uv = np.array(sorted((cell['u'], cell['v']) for cell in chart['cells']
                             if allowed is None or (cell['u'], cell['v']) in allowed))
        if len(uv) < 6 or min(np.ptp(uv, axis=0)) < 1:
            continue
        picks = np.linspace(0, len(uv) - 1, min(len(uv), 20), dtype=int)
        uv = np.unique((uv[picks, None, :] + np.array([[.15, .15], [.85, .85]])).reshape(-1, 2), axis=0)
        xy = project(np.asarray(chart['H']), uv)
        if not np.isfinite(xy).all():
            continue
        basis = np.stack([axis_vector(code) for code in chart['axes']])
        world = np.asarray(origin) + uv @ basis
        spaces.append(world)
        image.append(xy)
        owners.extend([name] * len(uv))
    if not spaces:
        return np.empty((0, 3)), np.empty((0, 2)), np.empty(0)
    return np.concatenate(spaces), np.concatenate(image), np.asarray(owners)


def normalized(points):
    dims = points.shape[1]
    center = points.mean(axis=0)
    magnitude = np.linalg.norm(points - center, axis=1).mean()
    if magnitude < 1e-8:
        return None, None
    scale = np.sqrt(dims) / magnitude
    matrix = np.eye(dims + 1) * scale
    matrix[:dims, -1] = -scale * center
    matrix[-1, -1] = 1.
    return np.column_stack(((points - center) * scale, np.ones(len(points)))), matrix


def fit_projection(world, image):
    xyz, t3 = normalized(world)
    xy, t2 = normalized(image)
    if xyz is None or xy is None or np.linalg.matrix_rank(xyz) < 4:
        return None
    zeros = np.zeros_like(xyz)
    rows_x = np.column_stack((xyz, zeros, -xyz * xy[:, :1]))
    rows_y = np.column_stack((zeros, xyz, -xyz * xy[:, 1:2]))
    _, singular, vectors = np.linalg.svd(np.concatenate((rows_x, rows_y)), full_matrices=False)
    if singular[-2] / singular[0] < .008:
        return None
    p = np.linalg.solve(t2, vectors[-1].reshape(3, 4)) @ t3
    return p if np.median(world @ p[2, :3] + p[2, 3]) > 0 else -p


def reprojection_error(p, world, image):
    if np.any(world @ p[2, :3] + p[2, 3] <= 1.e-8):
        return float('inf')
    return float(np.quantile(np.linalg.norm(project(p, world) - image, axis=1), .90))


def offset(p, world, image, train):
    xy = image[train].T
    rhs = np.column_stack((world[train], np.ones(train.sum()))) @ p.T
    sides = p[:2, :3, None] - p[2, :3, None] * xy[:, None, :]
    matrix = sides.transpose(0, 2, 1).reshape(-1, 3)
    vector = (xy * rhs[:, 2] - rhs[:, :2].T).reshape(-1)
    shift, _, rank, singular = np.linalg.lstsq(matrix, vector, rcond=None)
    if rank != 3 or singular[-1] / singular[0] < .014:
        return None
    integer = np.rint(shift).astype(int)
    errors = [reprojection_error(p, world[~train] + integer + rival, image[~train]) for rival in OFFSETS]
    if not np.isfinite(errors[0]):
        return None
    return shift, integer, errors[0], min(errors[1:]) - errors[0]


def predict(winner, detached, charts):
    core, pixels, ids = sample(winner['origins'], charts)
    if len(core) < 18 or len(set(ids)) < 2:
        return dict(reason='fewer than two camera-supporting charts'), {key: [] for key in ARMS}
    train = np.arange(len(core)) % 3 != 1
    p = fit_projection(core[train], pixels[train])
    if p is None:
        return dict(reason='camera fit underconstrained'), {key: [] for key in ARMS}
    core_pct = reprojection_error(p, core[~train], pixels[~train])
    audit, options = [], {key: [] for key in ARMS}
    for group in detached:
        candidate, source, labels = sample(group['origins'], charts)
        if len(candidate) < 12:
            continue
        keep = np.arange(len(candidate)) % 3 != 1
        fit = offset(p, candidate, source, keep)
        if fit is None:
            continue
        shift, integer, error, gap = fit
        distance = float(np.max(np.abs(shift - integer)))
        row = dict(charts=list(group['origins']), agreeing=len(labels), offset=integer.tolist(),
                   heldout_error=error, runner_up_gap=gap if np.isfinite(gap) else None,
                   integer_error=distance, candidate_blocks=len(group['blocks']))
        audit.append(row)
        for key, (pixel_limit, integer_limit, gap_limit) in ARMS.items():
            if core_pct <= pixel_limit and error <= pixel_limit and distance <= integer_limit and gap >= gap_limit:
                options[key].append((group, integer.tolist(), row))
    reason = 'fit' if np.isfinite(core_pct) else 'anchor fails positive camera depth'
    return dict(reason=reason, core_p90=core_pct if np.isfinite(core_pct) else None,
                core_points=len(core), candidate_groups=audit), options


def job(args):
    entry, root, out = args
    cv2.setNumThreads(1)
    marker = entry['id']
    original = root / 'original' / marker
    rgb = Path(entry['variants']['original']['image'])
    record = read(original / 'case.json')
    if record['source_sha256'] != digest(rgb) or record['oriented_charts_sha256'] != digest(original / 'oriented-charts.json'):
        raise ValueError(f'Detached source handoff hash mismatch: {marker}')
    orient = read(original / 'oriented-charts.json')
    archive = read(original / 'assembly.json')
    charts = {c['id']: c for c in orient['charts']}
    ordinary = decoded_pack(original / 'reconstruction.zip')
    with image_only():
        result = with_visible_export(assemble)(orient['charts'], min_edges=1, edge_pixels=2.5, coplanar_pixels=.5)
        main = result['groups'][0] if result['groups'] else dict(origins={}, blocks={})
        if main['origins'] != archive['selected_origins'] or {p: typed(m) for p, m in main['blocks'].items()} != ordinary:
            raise ValueError(f'Could not reproduce local build before placement experiment: {marker}')
        diagnostics, options = predict(main, result['groups'][1:], charts)
        source_choices = {name: merge(main['origins'], charts, candidates, ordinary, None, None, selective=False)
                          for name, candidates in options.items()}
    native = reference(entry)
    visible = load_reference(entry)
    baseline, _ = aligned_summary(original, entry, native)
    arms = {'baseline': baseline}
    for name, (origins, cells, accepted) in source_choices.items():
        target = out / name / 'original' / marker
        arms[name] = dict(save_pack(entry, target, origins, cells, original, orient, archive, native, visible),
                          attached=accepted)
    receipt = dict(id=marker, arms=arms, diagnostics=diagnostics)
    save(out / 'cases' / f'{marker}.json', receipt)
    print(marker, diagnostics['reason'], [len(arms[arm]['attached']) for arm in ARMS], flush=True)
    return receipt


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ('baseline', 'fixtures', 'out'):
        p.add_argument('--' + key, required=True, type=Path)
    p.add_argument('--workers', type=int, default=4)
    p.add_argument('--case', nargs='+')
    args = p.parse_args()
    entries = [row for row in read(args.fixtures)['cases'] if not args.case or row['id'] in args.case]
    if not entries or (args.case and len(entries) != len(set(args.case))):
        p.error('Fixture is missing one or more requested views')
    with ProcessPoolExecutor(args.workers) as pool:
        cases = list(pool.map(job, [(entry, args.baseline, args.out) for entry in entries]))
    save(args.out / 'report.json', dict(fixture_sha256=digest(args.fixtures), cases=cases))


if __name__ == '__main__':
    main()
