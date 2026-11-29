"""Tentatively attach one isolated, photographed full-face grid to a fixed component."""
import re

import numpy as np

from benchmark.relative_face_assembly import _tangent_coordinates, axis_vector
from engine.geometry import project
from engine.surface_model import SETTINGS, intrinsic

GRID_METHODS = {'independent-texture-fold', 'local-texture-anchors'}
SPLIT_SUFFIX = re.compile(r'(?:-(?:wall|depth|junction)-\d+|~p\d+)+$')


def witnesses(chart, matrix):
    cells = [(cell['u'] + .5, cell['v'] + .5) for cell in chart['cells']
             if not cell.get('fallback') and cell.get('mask_coverage', 0) >= .9
             and cell.get('confidence', 0) >= .5]
    if len(cells) < 12 or len({u for u, v in cells}) < 3 or len({v for u, v in cells}) < 3:
        return None
    return np.array(cells) @ matrix.T


def fit(anchor, donor, size):
    """Estimate a relative integer origin and test it independently on each visible chart."""
    ha, ma, tangent = _tangent_coordinates(anchor)
    hb, mb, _ = _tangent_coordinates(donor)
    a, b = witnesses(anchor, ma), witnesses(donor, mb)
    if a is None or b is None:
        return dict(reason='insufficient full-face matches')
    try:
        at_b = project(np.linalg.solve(hb, ha), a) - a
        at_a = project(np.linalg.solve(ha, hb), b) - b
    except np.linalg.LinAlgError:
        return dict(reason='singular grid')
    if not np.isfinite(at_a).all() or not np.isfinite(at_b).all():
        return dict(reason='unbounded projection')
    shift = np.rint(np.median(at_a, axis=0))
    if not np.array_equal(shift, -np.rint(np.median(at_b, axis=0))):
        return dict(reason='reciprocal offsets disagree')
    phase = max(np.max(abs(at_a - shift)), np.max(abs(at_b + shift)))
    if phase > .375:
        return dict(reason='full-face phase disagreement', phase=float(phase))

    # Verify in both directions near the gap. The farther side of the gap is
    # an extrapolation; only native high-coverage cell centers supply witnesses.
    nearest = []
    for here, there, error in ((a, b + shift, at_b + shift), (b + shift, a, at_a - shift)):
        distance = np.array([np.min(np.sum((there - p)**2, axis=1)) for p in here])
        indices = np.argsort(distance, kind='stable')[:6]
        if distance[indices[0]] > 100 or np.max(abs(error[indices])) > .15:
            return dict(reason='weak near-gap agreement')
        nearest.append(float(np.sqrt(distance[indices[0]])))

    # Lifting each one-block tangent independently estimates camera-space depth
    # in block units. Check the normal separation at both charts' visible cells.
    focal = size[1] / (2 * np.tan(np.deg2rad(SETTINGS['assumed_vertical_fov_degrees'] / 2)))
    k = intrinsic(size, focal)
    left, right = np.linalg.solve(k, ha), np.linalg.solve(k, hb)
    uv = np.vstack((a - shift, b))
    normals = [np.cross(c[:, 0], c[:, 1]) for c in (left, right)]
    if any(np.linalg.norm(n) < 1e-10 for n in normals):
        return dict(reason='degenerate grid')
    normals = np.stack([n / np.linalg.norm(n) for n in normals])
    separation = 0.
    for axis in (0, 1):
        lhs = ((uv + shift) @ left[:, :2].T + left[:, 2]) / np.linalg.norm(left[:, axis])
        rhs = (uv @ right[:, :2].T + right[:, 2]) / np.linalg.norm(right[:, axis])
        separation = max(separation, float(np.max(abs((lhs - rhs) @ normals.T))))
    if separation > .35:
        return dict(reason='metric depth disagreement', separation=separation)
    pixels = np.linalg.norm(project(ha, uv + shift) - project(hb, uv), axis=1)
    offset = np.zeros(3, dtype=int)
    offset[tangent] = shift
    return dict(reason='verified', shift=offset.tolist(), separation=separation,
                phase=float(phase), nearest=nearest, witnesses=[len(a), len(b)],
                mean_projection_error_px=float(np.mean(pixels)))


def attach(charts, main, joins, size, members):
    """Return at most one new chart. Existing positions, IDs and orientation stay anchored."""
    origins, blocks = main['origins'], main['blocks']
    used = {cid for edge in joins for cid in edge['chart_ids']}
    options, checks = [], []
    for donor in charts:
        if donor['id'] in origins or donor['id'] in used or donor.get('method') not in GRID_METHODS:
            continue
        for anchor in charts:
            if (anchor['id'] not in origins or anchor.get('method') not in GRID_METHODS
                    or anchor['normal_axis'] != donor['normal_axis']):
                continue
            parent_a = SPLIT_SUFFIX.sub('', members.get(anchor['id'], anchor['id']))
            parent_b = SPLIT_SUFFIX.sub('', members.get(donor['id'], donor['id']))
            if parent_a == parent_b:
                checks.append(dict(anchor=anchor['id'], donor=donor['id'], reason='explicit surface split'))
                continue
            check = fit(anchor, donor, size)
            checks.append(dict(anchor=anchor['id'], donor=donor['id'], **check))
            if check['reason'] != 'verified':
                continue
            origin = np.asarray(origins[anchor['id']]) + check['shift']
            u, v = (axis_vector(axis) for axis in donor['axes'])
            base = origin + np.minimum(0, u) + np.minimum(0, v) - np.maximum(0, axis_vector(donor['normal_axis']))
            allowed = set(map(tuple, donor['export_uv'])) if 'export_uv' in donor else None
            cells = {tuple((base + p['u'] * u + p['v'] * v).tolist()): p for p in donor['cells']
                     if allowed is None or (p['u'], p['v']) in allowed}
            if not cells or blocks.keys() & cells.keys():
                checks[-1]['reason'] = 'empty or occupied target'
                continue
            options.append((donor['id'], origin.tolist(), cells, checks[-1]))
    if len(options) == 1:
        cid, origin, cells, check = options[0]
        origins[cid] = origin
        blocks.update({p: cell['block_id'] for p, cell in cells.items()})
        main['assigned'].update(p for p, cell in cells.items() if not cell.get('fallback'))
        check['accepted'] = True
        ids = [c['id'] for c in charts]
        joins.append(dict(i=ids.index(check['anchor']), j=ids.index(cid), shift=check['shift'], edges=0,
                          error=check['mean_projection_error_px'], independent_samples=sum(check['witnesses']),
                          image_edges=[], kind='anchored-coplanar', chart_ids=[check['anchor'], cid]))
    return checks
