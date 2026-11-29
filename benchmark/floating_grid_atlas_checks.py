"""Independently score visible-face material, scene axes, and wall-depth ordering."""

import argparse
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference
from benchmark.floating_appearance_join_replay import native_reference
from engine.atlas_count import _prepare, load_atlas, rank_tile
from engine.cube_axes import fit_axes
from engine.geometry import bilinear, project, transform


GRID = (np.arange(16) + .5) / 16
TEXELS = np.stack(np.meshgrid(GRID, GRID), axis=-1)


def test_atlas(rgb, owners, surfaces, blocks, atlas, filtered):
    """Use exact visible corners as a reference-only diagnostic, then perturb one crop property."""
    stats = defaultdict(Counter)
    for faces in surfaces.values():
        for i in np.linspace(0, len(faces)-1, min(8, len(faces)), dtype=int):
            face = faces[i]
            block = blocks[face['block']]['block_id']
            quad = np.asarray(face['corners_px'])
            side = np.linalg.norm(quad - np.roll(quad, 1, axis=0), axis=1).min()
            if side < 8:
                continue
            h = transform(quad)
            xy = project(h, TEXELS)
            x, y = xy.astype(int).transpose(2, 0, 1)
            exact = (x >= 0) & (x < rgb.shape[1]) & (y >= 0) & (y < rgb.shape[0])
            valid = np.zeros(exact.shape, dtype=bool)
            valid[exact] = owners[y[exact], x[exact]] == face['id']
            if valid.mean() < .90:
                continue
            exact_sample = dict(rgb=bilinear(rgb, xy), mask=valid)
            # Filtering is preselected by native sampling size. Two geometry
            # controls leave the vanilla sprites and ranking parameters fixed.
            options = [('stock exact', exact_sample, atlas),
                       ('size-filtered exact', exact_sample, filtered if side < 18 else atlas)]
            for name, uv in (('quarter-cell translation', TEXELS + [.25, .25]),
                             ('double pitch', (TEXELS - .5)*2 + .5)):
                xy = project(h, uv)
                x, y = xy.astype(int).transpose(2, 0, 1)
                inside = (x >= 0) & (x < rgb.shape[1]) & (y >= 0) & (y < rgb.shape[0])
                coverage = np.zeros(inside.shape, dtype=bool)
                coverage[inside] = owners[y[inside], x[inside]] != 0
                options.append((name, dict(rgb=bilinear(rgb, xy), mask=coverage), atlas))
            for name, sample, candidate in options:
                order = rank_tile(sample, candidate)
                stats[name].update(tested=1, top1=int(block == order['block_id']),
                                   top5=int(block in order['ranked_ids']),
                                   compatible_texture=int(block in order['same_texture_ids']))
    return {arm: dict(values) for arm, values in stats.items()}


def scene_axes(gray, line_distance=None):
    segments, _, _, _ = cv2.createLineSegmentDetector(cv2.LSD_REFINE_STD).detect(gray)
    lines = []
    if segments is None:
        return []
    size = gray.shape[::-1]
    for first, last in segments.reshape(-1, 2, 2):
        if np.linalg.norm(last - first) < .016 * max(size):
            continue
        support = 1.
        if line_distance is not None:
            points = (first + np.linspace(.10, .90, 11)[:, None] * (last-first)).astype(int)
            x, y = points.T
            support = float((line_distance[y, x] < 1.5).mean())
        lines.append(dict(p=first, q=last, support=support))
    return fit_axes(lines, size)


def angular_errors(vps, faces):
    """Score the closest distinct pair of fitted image directions at each known unit face."""
    if len(vps) != 3:
        return []
    vps = np.asarray(vps)
    errors = []
    for face in faces:
        q = np.asarray(face['corners_px'])
        u, v = q[1]-q[0], q[3]-q[0]
        rays = vps[:, :2] - vps[:, 2, None] * q[0]
        angle = []
        for delta in (u, v):
            cross = abs(rays[:, 0]*delta[1] - rays[:, 1]*delta[0])
            sine = cross / np.maximum(1e-9, np.linalg.norm(delta)*np.linalg.norm(rays, axis=1))
            angle.append(np.rad2deg(np.arcsin(np.clip(sine, 0, 1))))
        pair = min(((angle[0][i], angle[1][j]) for i in range(3) for j in range(3) if i != j),
                   key=sum)
        errors.append(float(max(pair)))
    return errors


def model_cache(path):
    return {row['id']: row for row in read(path / 'manifest.json')['cases']}


def cache_field(path, row, case, name):
    if row is None:
        return None
    blob = path / f'{case["id"]}.npz'
    if row['source_sha256'] != case['rgb_sha256'] or digest(blob) != row['sha256']:
        raise ValueError(f'Model field does not match source: {blob}')
    with np.load(blob, allow_pickle=False) as field:
        return field[name].astype(np.float32)


def depth_order(truth, owners, wall_groups, proposals):
    """Use the same observed pixels and score only well-separated same-facing wall pairs."""
    rows = []
    for axis, faces in wall_groups.items():
        ids = np.array([f['id'] for f in faces])
        mask = np.isin(owners, ids) & np.isfinite(truth) & (truth > 0)
        if mask.sum() < 1000:
            continue
        rows.append((axis, float(np.median(truth[mask])),
                     {name: float(np.nanmedian(value[mask])) for name, value in proposals.items()}))
    stats = defaultdict(Counter)
    for (a_axis, a, left), (b_axis, b, right) in combinations(rows, 2):
        if a_axis[0] != b_axis[0] or abs(a-b) < .08 * min(a,b):
            continue
        for name in proposals:
            delta = left[name] - right[name]
            stats[name].update(tested=1, correct=int(np.isfinite(delta) and delta * (b-a) > 0))
    return {name: dict(stats[name]) for name in proposals}


def wall_groups(faces, blocks):
    groups = defaultdict(list)
    for face in faces.values():
        n = face['normal_world']
        if n[1] == 0 and blocks[face['block']].get('geometry_kind', 'full_cube') == 'full_cube':
            k = next(i for i in (0, 2) if n[i])
            groups[(tuple(n), face['corners_world'][0][k])].append(face)
    return groups


def checked_cases(runs, frozen, line_rows, all_front_noon):
    bank = runs / 'floating-grid-headroom-round/grid-bank'
    for group, subsets in frozen.items():
        if group not in ('debug', 'transfer'):
            continue
        for subgroup, case_ids in subsets.items():
            path = bank / f'guard-{subgroup}/appearance/fixtures.json'
            if digest(path) != frozen['cohorts'][subgroup]['fixtures_sha256']:
                raise ValueError(f'Changed fixture: {path}')
            for case in read(path)['cases']:
                if case['id'] in case_ids:
                    yield group, case
    noon = bank / 'guard-noon/appearance/fixtures.json'
    if digest(noon) != frozen['cohorts']['noon']['fixtures_sha256']:
        raise ValueError(f'Changed fixture: {noon}')
    cases = read(noon)['cases']
    for case in cases:
        if case['id'] in line_rows:
            yield 'model-pilot', case
    if all_front_noon:
        for case in cases:
            yield 'front-100-noon', case


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ('runs', 'frozen', 'models', 'out'):
        parser.add_argument(arg, type=Path)
    parser.add_argument('--all-front-noon', action='store_true')
    args = parser.parse_args()
    frozen = read(args.frozen)
    line_dir = args.models / 'deeplsd-megadepth/front100-pilot-noon'
    depth_dir = args.models / 'depth-anything-3-mono-large/front100-pilot-noon'
    line_rows, depth_rows = model_cache(line_dir), model_cache(depth_dir)
    atlas = load_atlas(verify_material_index=True)
    blur = np.stack([cv2.GaussianBlur(tile, (3, 3), .65) for tile in atlas.tiles])
    filtered = _prepare(blur, atlas.labels, atlas.ids, atlas.provenance)
    cv2.setNumThreads(1)
    records = []
    memo = {}
    for group, case in checked_cases(args.runs, frozen, line_rows, args.all_front_noon):
        key = case['id']
        if key in memo:
            records.append(dict(memo[key], group=group))
            continue
        source = Path(case['variants']['original']['image'])
        if digest(source) != case['rgb_sha256']:
            raise ValueError(f'Changed source image: {source}')
        with Image.open(source) as image:
            rgb = np.asarray(image.convert('RGB'))
        gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
        distance = cache_field(line_dir, line_rows.get(key), case, 'distance')
        try_axes = {'LSD': scene_axes(gray)}
        if distance is not None:
            try_axes['LSD weighted by DeepLSD'] = scene_axes(gray, distance)
        reference = load_reference(case)
        owners, faces, blocks = native_reference(case, reference)
        walls = wall_groups(faces, blocks)
        eligible = [f for group in walls.values() for f in group
                    if float(np.linalg.norm(np.asarray(f['corners_px'])[1] - f['corners_px'][0])) >= 8.]
        atlas_scores = test_atlas(rgb, owners, walls, blocks, atlas, filtered)
        axes_scores = {name: angular_errors(axes, eligible) for name, axes in try_axes.items()}
        alternate = cache_field(depth_dir, depth_rows.get(key), case, 'value')
        depth_scores = {}
        if alternate is not None:
            earlier = args.runs / 'front100-main-loop-20261128/baseline/original' / key / 'fields'
            cache = read(earlier / 'receipt.json')
            source_hash = cache.get('source_sha256', cache.get('image_sha256'))
            if source_hash != case['rgb_sha256'] or digest(earlier / 'depth.npz') != cache['fields_sha256']['depth']:
                raise ValueError(f'Changed depth comparison input: {earlier}')
            with np.load(earlier/'depth.npz', allow_pickle=False) as fields, np.load(
                    Path(case['frame'])/'labels.npz', allow_pickle=False) as native:
                def resize(value):
                    return cv2.resize(value, gray.shape[::-1], interpolation=cv2.INTER_LINEAR)
                depth_scores = depth_order(native['depth_z'], owners, walls,
                                           {'Depth Anything V2': resize(fields['value']), 'Depth Anything 3': resize(alternate)})
        memo[key] = dict(id=key, group=group, source_sha256=case['rgb_sha256'], atlas=atlas_scores,
                         direction_targets=len(eligible), axes=axes_scores, depth=depth_scores)
        records.append(memo[key])
        print(group, key, {k: v['tested'] for k, v in atlas_scores.items()},
              {k: len(v) for k,v in axes_scores.items()}, depth_scores, flush=True)
    save(args.out, dict(cases=records, grid_samples_per_surface=8, atlas=atlas.provenance,
                        model_manifests={str(path): digest(path / 'manifest.json') for path in (line_dir, depth_dir)},
                        frozen_sha256=digest(args.frozen)))


if __name__ == '__main__':
    main()
