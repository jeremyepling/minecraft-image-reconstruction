"""Measure how within-face crop geometry affects the fixed Java atlas matcher."""

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_score_validation import _native_owners
from benchmark.full_block_lattice import atlas, verify_sprite
from engine.atlas_count import rank_tile
from engine.geometry import UNIT, face, project, transform


LIGHTING = ('noon', 'morning', 'afternoon')
POINTS = (np.arange(9) + .5) / 9.
PROBES = np.stack(np.meshgrid(POINTS, POINTS), axis=-1)
PIVOT = np.array([.5, .5])


def crop_shapes():
    results = {'exact': (UNIT,)}
    for axis, step in zip(('u', 'v'), np.eye(2), strict=True):
        for name, shift in (('eighth', .125), ('quarter', .25), ('half', .5)):
            results[f'{axis}-phase-{name}'] = tuple(UNIT + sign * shift * step for sign in (-1, 1))
    for name, scale in (('size-minus-20pct', .8), ('size-plus-20pct', 1.2)):
        results[name] = (PIVOT + scale * (UNIT - PIVOT),)
    slope = np.tan(np.radians(7))
    results['local-skew-seven-degrees'] = tuple(UNIT + np.column_stack((sign*slope*(UNIT[:, 1] - .5), np.zeros(4)))
                                               for sign in (-1, 1))
    return results


def visible_faces(frame, entry):
    proofs = ('rgb.png', 'camera.json', 'labels.json', 'labels.npz')
    metadata = read(frame / 'frame.json')
    if metadata['id'] != entry['id'] or metadata['files'] != entry['files']:
        raise ValueError(f'Unexpected frame metadata for {frame.name}')
    for f in proofs:
        if digest(frame / f) != metadata['files'][f]:
            raise ValueError(f'Unexpected frozen file at {frame / f}')
    labels = read(frame / 'labels.json')
    blocks = {b['id']: b for b in labels['blocks']}
    with np.load(frame / 'labels.npz', allow_pickle=False) as raster:
        owners = raster['face_id']
        _native_owners(labels, owners, raster['depth_z'], read(frame / 'camera.json'))
    by_key = {}
    for face in labels['faces']:
        block = blocks[face['block']]
        if face['normal_world'][1] or block.get('geometry_kind', 'full_cube') != 'full_cube':
            continue
        # Recorded wall corners go around the face starting at its lower edge.
        quad = np.asarray(face['corners_px'])[[3, 2, 1, 0]]
        width = np.linalg.norm(quad - np.roll(quad, -1, axis=0), axis=1).min()
        if width < 6.:
            continue
        h = transform(quad)
        sample = np.floor(project(h, PROBES)).astype(int)
        xx, yy = sample[..., 0], sample[..., 1]
        if ((xx < 0) | (xx >= owners.shape[1]) | (yy < 0) | (yy >= owners.shape[0])).any():
            continue
        if (owners[yy, xx] == face['id']).mean() < .95:
            continue
        key = (*block['xyz_world'], face['direction'])
        if key in by_key:
            raise ValueError(f'Duplicate visible full-cube wall face at {key}')
        by_key[key] = (h, block['block_id'].removeprefix('minecraft:'), quad)
    return by_key


def classify(rgb, h, shapes, block, matcher):
    tallies = Counter()
    for shape in shapes:
        quad = project(h, shape)
        if matcher == 'verifier':
            result = verify_sprite(rgb, quad)
            guessed = result[0] if result is not None else None
        else:
            result = rank_tile(dict(rgb=face(rgb, quad, 16)), atlas())['block_id']
            guessed = result.removeprefix('minecraft:') if result else None
        tallies['tested'] += 1
        if guessed is None:
            tallies['abstained'] += 1
        elif guessed == block:
            tallies['exact'] += 1
        else:
            tallies['other'] += 1
    return tallies


def run(job):
    layout, path, frames, limit, matcher = job
    cv2.setNumThreads(1)
    all_faces = {light: visible_faces(path / frames[light]['id'], frames[light]) for light in LIGHTING}
    common = set.intersection(*(set(faces) for faces in all_faces.values()))
    selection = sorted(common)
    if len(selection) > limit:
        # One deterministic, light-independent sample so all arms read the same photographed blocks.
        rng = np.random.default_rng(int.from_bytes(layout.encode(), 'little') % (2**32))
        indices = sorted(rng.choice(len(selection), limit, replace=False))
        selection = [selection[i] for i in indices]
    shapes = crop_shapes()
    output = {}
    for light in LIGHTING:
        source = path / frames[light]['id'] / 'rgb.png'
        with Image.open(source) as image:
            rgb = np.asarray(image.convert('RGB'))
        results = {arm: Counter() for arm in shapes}
        materials = Counter()
        for key in selection:
            h, block, quad = all_faces[light][key]
            _, expected, exact_quad = all_faces['noon'][key]
            if block != expected or not np.allclose(quad, exact_quad, atol=1e-6, rtol=0):
                raise ValueError(f'Between-light face mismatch for {layout} at {key}')
            materials[block] += 1
            for arm, perturbations in shapes.items():
                results[arm].update(classify(rgb, h, perturbations, block, matcher))
        output[light] = dict(source_sha256=digest(source), materials=dict(materials),
                             arms={arm: dict(c) for arm, c in results.items()})
    return dict(layout=layout, matched_faces=len(common), sampled_faces=len(selection), lighting=output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fixture', required=True, type=Path, help='The staged Floating Front 100 frame folder')
    parser.add_argument('--noon-pilot', required=True, type=Path)
    parser.add_argument('--out', required=True, type=Path)
    parser.add_argument('--workers', type=int, default=2)
    parser.add_argument('--per-layout', type=int, default=80)
    parser.add_argument('--matcher', choices=('verifier', 'ranker'), default='verifier')
    args = parser.parse_args()
    manifest = args.fixture / 'manifest.json'
    rows = {row['id']: row for row in read(manifest)['frames']}
    jobs = []
    for base in read(args.noon_pilot)['cases']:
        name = base['id'].removesuffix('-noon')
        layouts = {light: rows[f'{name}-{light}'] for light in LIGHTING}
        jobs.append((name, args.fixture, layouts, args.per_layout, args.matcher))
    with ProcessPoolExecutor(args.workers) as pool:
        results = list(pool.map(run, jobs))
    totals = {}
    for light in LIGHTING:
        totals[light] = {}
        for arm in crop_shapes():
            tally = Counter()
            for row in results:
                tally.update(row['lighting'][light]['arms'][arm])
            totals[light][arm] = dict(tally)
    save(args.out, dict(fixture_manifest_sha256=digest(manifest), pilot_sha256=digest(args.noon_pilot),
                        atlas=atlas().provenance, totals=totals, layouts=results, reference_only=True,
                        matcher=args.matcher))


if __name__ == '__main__':
    main()
