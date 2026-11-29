"""Measure atlas retrieval with fixed native face geometry and a frozen texture catalog."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference
from benchmark.floating_appearance_join_replay import native_reference
from benchmark.floating_grid_atlas_checks import TEXELS, wall_groups
from engine.atlas_count import _labels, _shortlist, load_atlas, rank_tile
from engine.geometry import bilinear, project, transform


ARMS = ('baseline', 'wide', 'horizontal-faces', 'projected', 'projected-exposure')
DEBUG = {
    'additional-views': ['validation-cloister3-cool-high-right'],
    'afternoon-full': ['front-060-terrace-full-afternoon', 'front-080-gabled-hall-full-afternoon'],
    'morning-full': ['front-080-gabled-hall-full-morning'],
    'noon': ['front-080-gabled-hall-full-noon'],
}
WALL_DIRECTIONS = ('north', 'east', 'south', 'west')


@lru_cache(maxsize=1)
def catalog():
    atlas = load_atlas(verify_material_index=True)
    wall_ids = []
    for label in atlas.labels:
        wall = {'minecraft:' + block for direction in WALL_DIRECTIONS
                for block in atlas.face_choices[direction].get(label, ())}
        wall_ids.append([block for block in atlas.ids[len(wall_ids)] if block in wall])
    variants = np.stack([np.rot90(tile, k, axes=(1, 2))
                         for tile in (atlas.tiles, atlas.tiles[:, :, ::-1]) for k in range(4)], axis=1)
    return atlas, wall_ids, variants


def projected_pixels(h, uv):
    """Map rectified texel centers to their four screenshot samples and back."""
    xy = project(h, uv)
    base = np.floor(xy - .5)
    frac = xy - .5 - base
    relative = np.array([[0, 0], [1, 0], [0, 1], [1, 1]])
    neighbors = project(np.linalg.inv(h), base[:, None, :] + relative + .5)
    usable = ((neighbors >= 0) & (neighbors < 1)).all(axis=(1, 2))
    texels = np.clip(np.floor(16 * neighbors).astype(int), 0, 15)
    weights = np.prod(np.where(relative, frac[:, None, :], 1. - frac[:, None, :]), axis=-1)
    return texels, weights.astype(np.float32), usable


def gray_similarity(templates, query):
    template = templates - templates.mean(axis=-1, keepdims=True)
    target = query - query.mean()
    denominator = np.linalg.norm(template, axis=-1) * np.linalg.norm(target)
    return (template @ target) / np.maximum(1e-5, denominator)


def rankings(rgb, mask, h):
    """Return the current rank and four alternatives for the same supplied wall crop."""
    atlas, wall_ids, variants = catalog()
    baseline = rank_tile(dict(rgb=rgb, mask=mask), atlas)
    baseline['margin'] = None
    if np.count_nonzero(mask) < 16:
        return dict.fromkeys(ARMS, baseline)
    _, prior = _shortlist(rgb, mask, atlas)
    order = np.argsort(prior, kind='stable')
    wide = order[:96]
    wall = np.array([k for k in order if wall_ids[k]])[:96]
    observed = rgb[mask].astype(np.float32)

    def summary(indices, scores, restrict_to_wall):
        scores = scores.max(1)
        ranked = np.argsort(-scores, kind='stable')
        top = ranked[0]
        if restrict_to_wall:
            primary = list(dict.fromkeys(wall_ids[indices[k]][0] for k in ranked))
            chosen = indices[top]
            result = dict(block_id=primary[0], ranked_ids=primary[:5],
                          same_texture_ids=wall_ids[chosen], texture=atlas.labels[chosen])
        else:
            result = _labels(atlas, indices[ranked])
        next_distinct = next((q for q in ranked[1:] if
                              (wall_ids[indices[q]][0] if restrict_to_wall else atlas.ids[indices[q]][0])
                              != result['block_id']), None)
        return dict(result, margin=float(scores[top]-scores[next_distinct]) if next_distinct is not None else None)

    def stock(indices, restrict_to_wall):
        scores = gray_similarity(atlas.patterns[indices][:, :, mask], observed.mean(axis=-1))
        return summary(indices, scores - prior[indices, None]/45., restrict_to_wall)

    result = {'baseline': baseline, 'wide': stock(wide, False), 'horizontal-faces': stock(wall, True)}
    indices = wall[:32]
    texels, weights, usable = projected_pixels(h, TEXELS[mask])
    if usable.sum() < 16:
        result.update(projected=result['horizontal-faces'], **{'projected-exposure': result['horizontal-faces']})
        return result
    texels, weights = texels[usable], weights[usable]
    observed = observed[usable]
    templates = variants[indices][:, :, texels[..., 1], texels[..., 0], :].astype(np.float32)
    templates = (templates * weights[None, None, :, :, None]).sum(3)
    score = gray_similarity(templates.mean(axis=-1), observed.mean(axis=-1))
    result['projected'] = summary(indices, score - prior[indices, None]/45., True)
    gain = np.clip(np.einsum('ij,krij->kr', observed, templates) /
                   np.maximum(1., np.einsum('krij,krij->kr', templates, templates)), .22, 1.25)
    residual = np.abs(templates * gain[:, :, None, None] - observed).mean((2, 3))
    exposure = score - residual/45. - .06*np.abs(np.log(gain/.78))
    result['projected-exposure'] = summary(indices, exposure, True)
    return result


def samples(rgb, owners, surfaces, blocks):
    for faces in surfaces.values():
        for i in np.linspace(0, len(faces)-1, min(8, len(faces)), dtype=int):
            face = faces[i]
            quad = np.asarray(face['corners_px'])
            minimum_side = np.linalg.norm(quad - np.roll(quad, 1, axis=0), axis=1).min()
            if minimum_side < 8:
                continue
            h = transform(quad)
            xy = project(h, TEXELS)
            x, y = np.floor(xy).astype(int).transpose(2, 0, 1)
            inside = (x >= 0) & (y >= 0) & (x < rgb.shape[1]) & (y < rgb.shape[0])
            mask = np.zeros((16, 16), dtype=bool)
            mask[inside] = owners[y[inside], x[inside]] == face['id']
            if mask.mean() >= .90:
                yield face['id'], blocks[face['block']]['block_id'], minimum_side, bilinear(rgb, xy), mask, h


def run(case):
    cv2.setNumThreads(1)
    source = Path(case['variants']['original']['image'])
    if digest(source) != case['rgb_sha256']:
        raise ValueError(f'Changed source: {source}')
    with Image.open(source) as image:
        rgb = np.asarray(image.convert('RGB'))
    reference = load_reference(case)
    owners, faces, blocks = native_reference(case, reference)
    groups = wall_groups(faces, blocks)
    counts = {arm: defaultdict(Counter) for arm in ARMS}
    disagreements = {arm: Counter() for arm in ARMS}
    for face, material, size, crop, mask, h in samples(rgb, owners, groups, blocks):
        options = rankings(crop, mask, h)
        baseline = options['baseline']['block_id']
        for name, ordered in options.items():
            picked = ordered['block_id']
            exact = int(picked == material)
            rank = int(material in ordered['ranked_ids'])
            compatible = int(material in ordered['same_texture_ids'])
            confident = ordered['margin'] is not None and ordered['margin'] >= .10
            band = '8–15px' if size < 16 else '16–23px' if size < 24 else '24px and up'
            for group in ('all', band):
                counts[name][group].update(tested=1, exact=exact, top5=rank, compatible=compatible,
                                           above_margin=int(confident), wrong_above_margin=int(confident and not exact),
                                           gained=int(exact and baseline != material),
                                           lost=int(not exact and baseline == material))
            if not exact:
                disagreements[name][(material, picked or '<empty>')] += 1
    return dict(id=case['id'], dataset=case['dataset'], split=case['split'], family=case['family'],
                source_sha256=case['rgb_sha256'], reference_sha256=case['reference_sha256'],
                counts=counts, common_confusions={arm: [[*pair, n] for pair, n in rows.most_common(10)]
                                                  for arm, rows in disagreements.items()})


def cohort_cases(bank, phase, cohort):
    choice = DEBUG if phase == 'development' else {cohort: None}
    for name, selected in choice.items():
        fixture = bank / f'guard-{name}/appearance/fixtures.json'
        for case in read(fixture)['cases']:
            if selected is None or case['id'] in selected:
                yield case


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('bank', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('phase', choices=('development', 'transfer'))
    parser.add_argument('--cohort', choices=('noon', 'morning-full', 'afternoon-full', 'new-layouts'))
    parser.add_argument('--workers', type=int, default=3)
    args = parser.parse_args()
    if args.phase == 'transfer' and not args.cohort:
        parser.error('Transfer requires a named cohort.')
    cases = list(cohort_cases(args.bank, args.phase, args.cohort))
    totals = {name: defaultdict(Counter) for name in ARMS}
    rows = []
    with ProcessPoolExecutor(args.workers) as pool:
        for row in pool.map(run, cases):
            rows.append(row)
            for name, groups in row['counts'].items():
                for band, counts in groups.items():
                    totals[name][band].update(counts)
            print(row['id'], {name: data.get('all', {}).get('exact', 0)
                              for name, data in row['counts'].items()}, flush=True)
    save(args.output, dict(atlas=catalog()[0].provenance, phase=args.phase, cohort=args.cohort,
                           cases=rows, counts=totals))


if __name__ == '__main__':
    main()
