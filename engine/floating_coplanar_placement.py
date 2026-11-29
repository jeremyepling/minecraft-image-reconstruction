"""Place visible walls on an existing plane using independently measured unit grids."""

import numpy as np

from benchmark.floating_appearance_join import GRID_METHODS, SPLIT_SUFFIX, witnesses
from benchmark.mobile_surface_evidence import parent
from benchmark.relative_face_assembly import axis_vector
from engine.surface_model import SETTINGS, intrinsic


def _lift(chart, camera):
    uv = witnesses(chart, np.eye(2))
    if uv is None:
        return None
    basis = np.stack([axis_vector(code) for code in chart['axes']])
    center = np.median(uv, axis=0)
    lifted = np.linalg.solve(camera, chart['H'])
    point = lifted @ [*center, 1.]
    if point[2] < 0:
        lifted *= -1
        point *= -1
    lengths = np.linalg.norm(lifted[:, :2], axis=0)
    if np.min(lengths) < 1.e-8 or not np.isfinite(lifted).all():
        return None
    left, _, right = np.linalg.svd(lifted[:, :2] / lengths, full_matrices=False)
    tangents = left @ right
    rotation = np.column_stack((tangents, np.cross(*tangents.T))) @ np.vstack((basis, np.cross(*basis)))
    return dict(basis=basis, center=center, position=point / lengths.mean(),
                trials=np.stack([point / length for length in lengths]),
                rotation=rotation, witnesses=len(uv))


def _measure(anchor, donor):
    tangent_shift = anchor['center'] @ anchor['basis'] - donor['center'] @ donor['basis']
    center_delta = donor['position'] - anchor['position']
    offset = anchor['rotation'].T @ center_delta + tangent_shift
    trials = (donor['trials'][:, None] - anchor['trials'][None, :]) @ anchor['rotation'] + tangent_shift
    integer = np.rint(offset).astype(int)
    spread = float(np.max(np.abs(trials - integer)))
    cosine = (np.trace(anchor['rotation'].T @ donor['rotation']) - 1.) / 2.
    angle = float(np.rad2deg(np.arccos(np.clip(cosine, -1, 1))))
    return offset, integer, trials, spread, angle


def _cells(chart, origin, basis):
    u, v = basis
    normal = axis_vector(chart['normal_axis'])
    base = origin + np.minimum(0, u) + np.minimum(0, v) - np.maximum(0, normal)
    allowed = set(map(tuple, chart['export_uv'])) if 'export_uv' in chart else None
    return {tuple((base + c['u']*u + c['v']*v).tolist()): c for c in chart['cells']
            if allowed is None or (c['u'], c['v']) in allowed}


def _would_rejoin_split(chart, origin, charts, origins):
    cid = chart['id']
    axis = abs(chart['normal_axis'])-1
    ancestor = SPLIT_SUFFIX.sub('', cid)
    return any(abs(charts[other]['normal_axis']) == axis+1
               and SPLIT_SUFFIX.sub('', other) == ancestor
               and position[axis] == origin[axis] for other, position in origins.items())


def attach(charts, main, joins, size):
    """Append independently verified same-plane donors, preserving the original component."""
    origins, blocks = main['origins'], main['blocks']
    if not blocks:
        return []
    fov = SETTINGS['assumed_vertical_fov_degrees']
    camera = intrinsic(size, size[1] / (2 * np.tan(np.deg2rad(fov / 2))))
    measurements = {c['id']: fit for c in charts if c.get('method') in GRID_METHODS
                    and (fit := _lift(c, camera)) is not None}
    anchored = [c for c in charts if c['id'] in origins and c['id'] in measurements]
    if not anchored:
        return []
    anchor = max(anchored, key=lambda c: (measurements[c['id']]['witnesses'], c['id']))
    stable_id = anchor['id']
    fixed_origin = np.array(origins[stable_id])
    chart_by_id = {c['id']: c for c in charts}
    linked = {cid for join in joins for cid in join['chart_ids']}
    options, checks = [], []

    for chart in charts:
        cid = chart['id']
        if cid in origins or cid in linked or cid not in measurements:
            continue
        row = dict(anchor=stable_id, donor=cid)
        checks.append(row)
        if chart['normal_axis'] != anchor['normal_axis']:
            row['reason'] = 'different facing'
            continue
        axis = abs(chart['normal_axis']) - 1
        donor = measurements[cid]
        offset, integer, trials, spread, angle = _measure(measurements[stable_id], donor)
        low, high = trials[:, :, axis].min(), trials[:, :, axis].max()
        row.update(offset=offset.tolist(), rounded_offset=integer.tolist(),
                   normal_estimates=[float(low), float(high)], spread=spread, angle=angle,
                   witnesses=donor['witnesses'])
        if spread > .75 or angle > 6.:
            row['reason'] = 'unit grids disagree'
            continue
        initial = fixed_origin + integer
        if _would_rejoin_split(chart, initial, chart_by_id, origins):
            row['reason'] = 'explicit surface split'
            continue
        original_cells = _cells(chart, initial, donor['basis'])
        if not original_cells or original_cells.keys() & blocks.keys():
            row['reason'] = 'empty or occupied initial placement'
            continue
        lower, upper = np.rint([low, high]).astype(int)
        target = initial.copy()
        if parent(cid) != parent(stable_id) and upper - lower == 1:
            target[axis] = fixed_origin[axis] + min((lower, upper), key=abs)
        row['final_offset'] = (target - fixed_origin).tolist()
        if target[axis] != fixed_origin[axis]:
            row['reason'] = 'nonzero normal offset'
            continue
        cells = original_cells if np.array_equal(target, initial) else _cells(chart, target, donor['basis'])
        options.append((chart, target, cells, row))

    pending_cells, pending_origins, accepted = {}, {}, []
    for chart, origin, cells, row in sorted(options, key=lambda option: -option[3]['witnesses']):
        if not np.array_equal(origin, fixed_origin + row['rounded_offset']) and _would_rejoin_split(
                chart, origin, chart_by_id, origins | pending_origins):
            row['reason'] = 'explicit surface split after rounding'
            continue
        if cells.keys() & blocks.keys() or cells.keys() & pending_cells.keys():
            row['reason'] = 'occupied final placement'
            continue
        pending_cells.update(cells)
        pending_origins[chart['id']] = origin.tolist()
        row['cells'] = len(cells)
        accepted.append(row)
    if len(pending_cells) > len(blocks):
        for row in accepted:
            row.update(reason='donor blocks would outweigh the original component',
                       donor_blocks=len(pending_cells), original_blocks=len(blocks))
        return checks
    origins.update(pending_origins)
    blocks.update({p: c['block_id'] for p, c in pending_cells.items()})
    main['assigned'].update(p for p, c in pending_cells.items() if not c.get('fallback'))
    for row in accepted:
        row['reason'] = 'placed on the incumbent plane'
        row['accepted'] = True
    return checks
