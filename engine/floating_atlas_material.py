"""Improve IDs of already placed wall cells with verified vanilla atlas samples."""

from functools import lru_cache

import numpy as np

from benchmark.floating_package_rechecks import native_mask
from benchmark.mobile_surface_evidence import parent
from benchmark.relative_face_assembly import axis_vector
from engine.atlas_count import _shortlist, load_atlas
from engine.geometry import UNIT, bilinear, project


TEXEL_CENTERS = (np.arange(16) + .5) / 16
TEXELS = np.stack(np.meshgrid(TEXEL_CENTERS, TEXEL_CENTERS), axis=-1)
PIXEL_NEIGHBORS = np.array([[0, 0], [1, 0], [0, 1], [1, 1]])
WALL_DIRECTIONS = ('north', 'east', 'south', 'west')


@lru_cache(maxsize=1)
def _catalog():
    atlas = load_atlas(verify_material_index=True)
    wall_ids = []
    for label, ids in zip(atlas.labels, atlas.ids, strict=True):
        allowed = {'minecraft:' + block for direction in WALL_DIRECTIONS
                   for block in atlas.face_choices[direction].get(label, ())}
        wall_ids.append([block for block in ids if block in allowed])
    rotations = np.stack([np.rot90(tiles, k, axes=(1, 2))
                          for tiles in (atlas.tiles, atlas.tiles[:, :, ::-1]) for k in range(4)], axis=1)
    return atlas, wall_ids, rotations


def _similarity(templates, query):
    template = templates - templates.mean(axis=-1, keepdims=True)
    target = query - query.mean()
    denominator = np.linalg.norm(template, axis=-1) * np.linalg.norm(target)
    return (template @ target) / np.maximum(1e-5, denominator)


def _projected_samples(h, uv):
    """Use the same four native screenshot pixels as the rectified observation."""
    xy = project(h, uv)
    base = np.floor(xy - .5)
    fraction = xy - .5 - base
    neighbors = project(np.linalg.inv(h), base[:, None, :] + PIXEL_NEIGHBORS + .5)
    usable = ((neighbors >= 0) & (neighbors < 1)).all(axis=(1, 2))
    texels = np.clip(np.floor(16 * neighbors).astype(int), 0, 15)
    weights = np.prod(np.where(PIXEL_NEIGHBORS, fraction[:, None, :], 1. - fraction[:, None, :]), axis=-1)
    return texels, weights.astype(np.float32), usable


def _winner(indices, scores, wall_ids):
    best = scores.max(axis=1)
    order = np.argsort(-best, kind='stable')
    first = order[0]
    compatible = wall_ids[indices[first]]
    label = compatible[0]
    runner_up = next((k for k in order[1:] if wall_ids[indices[k]][0] != label), None)
    margin = float(best[first] - best[runner_up]) if runner_up is not None else 0.
    return label, compatible, margin


def _agreement(rgb, mask, h, current, catalog):
    atlas, wall_ids, rotations = catalog
    _, prior = _shortlist(rgb, mask, atlas)
    order = np.argsort(prior, kind='stable')
    wall = np.array([i for i in order if wall_ids[i]])
    observed = rgb[mask].astype(np.float32)
    texels, weights, usable = _projected_samples(h, TEXELS[mask])
    if usable.sum() < 16:
        indices = wall[:96]
        scores = _similarity(atlas.patterns[indices][:, :, mask], observed.mean(axis=-1))
        label, compatible, margin = _winner(indices, scores - prior[indices, None]/45., wall_ids)
        return label if margin >= .10 and current not in compatible else current
    indices = wall[:32]
    texels, weights = texels[usable], weights[usable]
    observed = observed[usable]
    candidates = rotations[indices][:, :, texels[..., 1], texels[..., 0], :].astype(np.float32)
    templates = (candidates * weights[None, None, :, :, None]).sum(axis=3)
    correlation = _similarity(templates.mean(axis=-1), observed.mean(axis=-1))
    color_label, _, _ = _winner(indices, correlation - prior[indices, None]/45., wall_ids)
    gain = np.clip(np.einsum('ij,krij->kr', observed, templates) /
                   np.maximum(1., np.einsum('krij,krij->kr', templates, templates)), .22, 1.25)
    residual = np.abs(templates * gain[:, :, None, None] - observed).mean(axis=(2, 3))
    exposure = correlation - residual/45. - .06*np.abs(np.log(gain/.78))
    label, compatible, margin = _winner(indices, exposure, wall_ids)
    return label if label == color_label and margin >= .10 and current not in compatible else current


def _crop(h, rgb, support):
    quad = project(h, UNIT).round(3)
    if (not np.isfinite(quad).all() or
            np.linalg.norm(quad - np.roll(quad, 1, axis=0), axis=1).min() < 8.):
        return None
    xy = project(h, TEXELS)
    if not np.isfinite(xy).all():
        return None
    x, y = np.floor(xy).astype(int).transpose(2, 0, 1)
    inside = (x >= 0) & (x < support.shape[1]) & (y >= 0) & (y < support.shape[0])
    mask = np.zeros((16, 16), dtype=bool)
    mask[inside] = support[y[inside], x[inside]]
    return (bilinear(rgb, xy), mask) if mask.mean() >= .90 else None


def reassign(charts, main, rgb, planes):
    """Change only the IDs of exported wall cells with adequate source-image coverage."""
    by_chart = {chart['id']: chart for chart in charts}
    by_plane = {plane['id']: plane for plane in planes if plane.get('support')}
    origins, blocks = main['origins'], main['blocks']
    seen, masks = set(), {}
    eligible, assignments = 0, []
    sort_key = lambda cid: -by_chart[cid].get('confidence', 0.)
    for cid in sorted(origins, key=sort_key):
        chart = by_chart[cid]
        parent_id = parent(cid)
        wall = abs(chart['normal_axis']) != 2 and parent_id in by_plane
        if wall and parent_id not in masks:
            masks[parent_id] = native_mask(by_plane[parent_id], rgb.shape[1::-1])
        support = masks.get(parent_id) if wall else None
        h = np.asarray(chart['H'])
        u, v = (axis_vector(axis) for axis in chart['axes'])
        normal = axis_vector(chart['normal_axis'])
        base = np.asarray(origins[cid]) + np.minimum(0, u) + np.minimum(0, v) - np.maximum(0, normal)
        allowed = set(map(tuple, chart['export_uv'])) if 'export_uv' in chart else None
        for cell in chart['cells']:
            uv = cell['u'], cell['v']
            if allowed is not None and uv not in allowed:
                continue
            xyz = tuple((base + uv[0]*u + uv[1]*v).tolist())
            if xyz in seen or xyz not in blocks:
                continue
            seen.add(xyz)
            if support is None:
                continue
            face = h @ [[1, 0, uv[0]], [0, 1, uv[1]], [0, 0, 1]]
            sample = _crop(face, rgb, support)
            if sample is None:
                continue
            eligible += 1
            current = 'minecraft:' + blocks[xyz].removeprefix('minecraft:')
            replacement = _agreement(*sample, face, current, _catalog())
            if replacement != current:
                blocks[xyz] = replacement
                assignments.append([*xyz, current, replacement])
    return dict(eligible=eligible, changed=len(assignments), assignments=assignments)
