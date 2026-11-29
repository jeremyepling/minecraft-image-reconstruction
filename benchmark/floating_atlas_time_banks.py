"""Fit per-sprite RGB multipliers on development faces and compare pooled and time-specific atlases."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path

import numpy as np

from benchmark.expanded_baseline import read, save
from benchmark.floating_atlas_face_exposure import LIGHTS, WALLS, paired_samples, selected, verified
from engine.atlas_count import _prepare, rank_tile
from engine.floating_atlas_material import _agreement, _catalog


def collect(cases):
    atlas = _catalog()[0]
    observations = defaultdict(list)
    direction_sprite = {(side, block): label for side, mapping in atlas.face_choices.items()
                        for label, blocks in mapping.items() for block in blocks if label in atlas.labels}
    assert len(direction_sprite) == sum(len(blocks) for mapping in atlas.face_choices.values()
                                        for label, blocks in mapping.items() if label in atlas.labels)
    for (_, direction), triple in paired_samples([verified(case) for case in cases]):
        for light, (crop, mask, _, truth) in zip(LIGHTS, triple, strict=True):
            label = direction_sprite.get((direction, truth.removeprefix('minecraft:')))
            if label is None:
                continue
            tile = atlas.means[atlas.labels.index(label)]
            observations[(light, label)].append((np.mean(crop[mask], axis=0) + 2) / (.78 * tile + 2))
    return {k: np.median(v, axis=0).tolist() for k, v in observations.items()}


def fit(layouts):
    # A single global adjustment per sprite; require support in at least two different training layouts.
    result = {}
    for phase in (*LIGHTS, 'pooled'):
        label_values = defaultdict(list)
        for layout in layouts:
            by_label = defaultdict(list)
            for (light, label), value in layout.items():
                if phase == light or phase == 'pooled':
                    by_label[label].append(value)
            for label, values in by_label.items():
                label_values[label].append(np.median(values, axis=0))
        result[phase] = {label: np.median(values, axis=0).clip(.65, 1.35).tolist()
                         for label, values in sorted(label_values.items()) if len(values) >= 2}
    return result


def catalog(gains):
    base, wall, _ = _catalog()
    multipliers = np.array([gains.get(label, [1., 1., 1.]) for label in base.labels])
    pixels = np.rint(base.tiles * multipliers[:, None, None, :]).clip(0, 255).astype(np.uint8)
    atlas = _prepare(pixels, base.labels, base.ids, base.provenance)
    transformations = np.stack([np.rot90(tiles, k, axes=(1, 2)) for tiles in (pixels, pixels[:, :, ::-1])
                                for k in range(4)], axis=1)
    return atlas, wall, transformations


@lru_cache(maxsize=1)
def banks(path):
    calibration = read(path)
    return {k: catalog(v) for k, v in calibration.items()}


def evaluate(job):
    cases, path = job
    by_time = banks(path)
    rows = []
    for (position, direction), triple in paired_samples([verified(case) for case in cases]):
        for light, (crop, mask, h, truth) in zip(LIGHTS, triple, strict=True):
            predictions = {}
            for method, candidate in [('canonical', _catalog()), ('noon', by_time['noon']),
                                      ('pooled', by_time['pooled']), ('clock', by_time[light])]:
                base = rank_tile(dict(rgb=crop, mask=mask), candidate[0])['block_id']
                predictions[method] = (_agreement(crop, mask, h, base, candidate) if direction in WALLS else base)
            rows.append(dict(position=position, direction=direction, light=light, truth=truth, ids=predictions))
    return dict(layout=cases[0]['layout'], family=cases[0]['family'], split=cases[0]['split'], rows=rows)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('bank', type=Path)
    parser.add_argument('out', type=Path)
    parser.add_argument('--workers', type=int, default=3)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    _, layouts = selected(args.bank)
    with ProcessPoolExecutor(args.workers) as pool:
        trained = list(pool.map(collect, [cs for cs in layouts if cs[0]['split'] == 'train']))
        path = args.out / 'gains.json'
        save(path, fit(trained))
        rows = list(pool.map(evaluate, [(cs, path) for cs in layouts if cs[0]['split'] != 'train']))
    scores = defaultdict(Counter)
    for case in rows:
        for r in case['rows']:
            for group in ('held-out', case['split'], case['family']):
                count = scores[group + '/' + r['light']]
                count['tested'] += 1
                for name, block in r['ids'].items():
                    count[name] += int(block == r['truth'])
                    count[name + '_gain'] += int(block == r['truth'] != r['ids']['canonical'])
                    count[name + '_loss'] += int(block != r['truth'] == r['ids']['canonical'])
    save(args.out / 'summary.json', scores)
    save(args.out / 'faces.json.gz', rows)


if __name__ == '__main__':
    main()
