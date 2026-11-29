"""Compare one vanilla atlas under paired lighting on identical, first-hit-verified face crops."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path
import json

import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from engine.atlas_count import rank_tile
from engine.floating_atlas_material import _agreement, _catalog, _crop
from engine.geometry import transform

LIGHTS = ('morning', 'noon', 'afternoon')
WALLS = {'east', 'west', 'north', 'south'}
ARMS = ('current', 'source_normalized', 'time_calibrated', 'exact_direction')


def selected(bank, per_family=2):
    manifests = [bank / ('guard-' + ('noon' if light == 'noon' else light + '-full')) /
                 'appearance/fixtures.json' for light in LIGHTS]
    by_light = [{case['layout']: case for case in read(manifest)['cases']} for manifest in manifests]
    counts = Counter()
    rows = []
    for layout, case in sorted(by_light[1].items()):
        family = case['family']
        if per_family is None or counts[family] < per_family:
            rows.append([cases[layout] for cases in by_light])
            counts[family] += 1
    return manifests, rows


def verified(case):
    folder = Path(case['frame'])
    if any(digest(folder / name) != value for name, value in case['reference_sha256'].items()):
        raise ValueError(f'Changed reference in {folder}')
    if digest(folder / 'rgb.png') != case['rgb_sha256']:
        raise ValueError(f'Changed image in {folder}')
    labels = read(folder / 'labels.json')
    blocks = {b['id']: b for b in labels['blocks']}
    faces = {(tuple(blocks[f['block']]['xyz_local']), f['direction']): (f, blocks[f['block']])
             for f in labels['faces'] if blocks[f['block']].get('geometry_kind', 'full_cube') == 'full_cube'}
    with np.load(folder / 'labels.npz', allow_pickle=False) as data:
        owners = data['face_id']
    with Image.open(folder / 'rgb.png') as image:
        return np.asarray(image.convert('RGB')), owners, faces


def paired_samples(frames):
    shared = sorted(set.intersection(*(set(frame[2]) for frame in frames)))
    by_direction = defaultdict(list)
    for key in shared:
        by_direction[key[1]].append(key)
    for direction, choices in by_direction.items():
        # Fixed ordering across lighting. Spread both positions and materials without using ranking outcomes.
        rng = np.random.default_rng(28)
        accepted = 0
        for i in rng.permutation(len(choices)):
            key = choices[i]
            triple = []
            for rgb, owners, faces in frames:
                face, block = faces[key]
                h = transform(np.asarray(face['corners_px']))
                crop = _crop(h, rgb, owners == face['id'])
                if crop is None:
                    break
                triple.append((crop[0], crop[1], h, block['block_id']))
            if len(triple) == 3:
                if len({v[-1] for v in triple}) != 1:
                    raise ValueError(f'Inconsistent target at {key}')
                yield key, triple
                accepted += 1
                if accepted == 10:
                    break


@lru_cache(maxsize=6)
def side_catalog(direction):
    atlas, _, rotations = _catalog()
    choices = atlas.face_choices[direction]
    ids = [[b for b in group if b.removeprefix('minecraft:') in choices.get(label, [])]
           for label, group in zip(atlas.labels, atlas.ids, strict=True)]
    return atlas, ids, rotations


def anchor(crop, mask):
    atlas = _catalog()[0]
    result = rank_tile(dict(rgb=crop, mask=mask), atlas)
    evidence = result['evidence']
    if evidence['correlation'] < .65 or evidence['material_score'] < .45:
        return None
    color = atlas.means[atlas.labels.index(result['texture'])]
    measured = np.mean(crop[mask], axis=0)
    return np.clip(.78 * (color + 2.) / (measured + 2.), .70, 1.40)


def source_gain(samples):
    anchors = [a for crop, mask in samples if (a := anchor(crop, mask)) is not None]
    return np.median(anchors, axis=0).clip(.80, 1.25) if len(anchors) >= 3 else np.ones(3)


def current(crop, mask, h, direction, exact_side=False):
    atlas = _catalog()[0]
    base = rank_tile(dict(rgb=crop, mask=mask), atlas)['block_id']
    if not exact_side and direction not in WALLS:
        return base
    return _agreement(crop, mask, h, base, side_catalog(direction) if exact_side else _catalog())


def process(job):
    cases, calibration = job
    samples = list(paired_samples([verified(case) for case in cases]))
    metadata = {k: cases[0][k] for k in ('layout', 'family', 'split')}
    if calibration is None:
        ratios = defaultdict(list)
        for (_, direction), triple in samples:
            means = [np.mean(crop[mask], axis=0) for crop, mask, _, _ in triple]
            for light, mean in zip(LIGHTS, means, strict=True):
                ratios[light].append(((means[1] + 2) / (mean + 2)).tolist())
        return dict(**metadata, ratios=ratios)
    rows = []
    gains = [source_gain((triple[i][0], triple[i][1]) for _, triple in samples) for i in range(3)]
    for (position, direction), triple in samples:
        for i, (crop, mask, h, truth) in enumerate(triple):
            light = LIGHTS[i]
            def gain_read(gain):
                return current(np.clip(crop * gain, 0, 255), mask, h, direction)
            baseline = current(crop, mask, h, direction)
            labels = (baseline, gain_read(gains[i]), gain_read(calibration[light]),
                      current(crop, mask, h, direction, True))
            rows.append(dict(xyz=position, direction=direction, light=light, truth=truth, ids=labels))
    return dict(**metadata, cases=[dict(id=c['id'], image=c['rgb_sha256'], reference=c['reference_sha256'])
                                   for c in cases], source_gain=[g.tolist() for g in gains], rows=rows)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('bank', type=Path)
    parser.add_argument('out', type=Path)
    parser.add_argument('--workers', type=int, default=2)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    manifests, cases = selected(args.bank)
    with ProcessPoolExecutor(args.workers) as pool:
        development = list(pool.map(process, [(c, None) for c in cases if c[0]['split'] == 'train']))
        calibration = {}
        for light in LIGHTS:
            ratios = [np.median(r['ratios'][light], axis=0) for r in development if r['ratios'].get(light)]
            calibration[light] = np.median(ratios, axis=0).clip(.70, 1.40).tolist()
        results = list(pool.map(process, [(c, calibration) for c in cases]))
    counts = defaultdict(Counter)
    for r in results:
        for row in r['rows']:
            exact = [choice == row['truth'] for choice in row['ids']]
            for group in ('all', 'split/' + r['split'], 'facing/' + row['direction'],
                          'material/' + row['truth'], 'family/' + r['family']):
                if group != 'all' and not group.startswith('split/') and r['split'] == 'train':
                    continue
                total = counts[group + '/' + row['light']]
                total.update(tested=1, oracle=int(any(exact)))
                for name, correct in zip(ARMS, exact, strict=True):
                    total[name] += int(correct)
                    total[name + '_gain'] += int(correct and not exact[0])
                    total[name + '_loss'] += int(exact[0] and not correct)
    save(args.out / 'faces.json.gz', results)
    summary = dict(source_revision='d391937', arms=ARMS, atlas=_catalog()[0].provenance,
                   fixtures={str(p): digest(p) for p in manifests}, calibration=calibration,
                   views=len(results)*3, development_layouts=len(development),
                   gain_limits=[.80, 1.25], counts=counts, faces_sha256=digest(args.out / 'faces.json.gz'))
    (args.out / 'summary.json').write_text(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
