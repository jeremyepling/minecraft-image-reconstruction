"""Refit observed wall grids from native texture repeats and separated atlas anchors."""

import numpy as np

from benchmark.expanded_wall_rulers import resample
from benchmark.floating_package_rechecks import border_filter, native_mask
from benchmark.front100_single_plane_fit import judge, refine, template_proposals
from benchmark.independent_texture_grid import select_grid
from benchmark.texture_grid_support import coherent_with, empirical_cells


def _largest_walls(planes, minimum_area, maximum):
    walls = [plane for plane in planes if plane['support_area'] >= minimum_area and plane.get('support')
             and plane.get('normal_camera') is not None and abs(plane['normal_camera'][1]) < .67]
    return sorted(walls, key=lambda plane: -plane['support_area'])[:maximum]


def _observed_pixels(mask):
    return np.column_stack(np.nonzero(mask)[::-1]) + .5


def _fit_chart(plane, incumbent, option, method, mask, rgb):
    seed = {key: value for key, value in incumbent.items()
            if key not in ('axes', 'normal_axis', 'export_uv', 'export_cells')}
    seed.update(id=plane['id'], method=method, normal_camera=plane['normal_camera'],
                relative_inverse_depth=plane['relative_inverse_depth'], cells=[])
    if plane.get('quad') is not None:
        seed['surface_quad'] = plane['quad']
    return resample(seed, np.asarray(option['H']), mask, rgb, _observed_pixels(mask))


def _choose_wall_grid(rgb, mask, incumbent, *, local):
    chosen, _, _ = select_grid(rgb, mask, local=local)
    if chosen is not None and incumbent:
        cap = 6000 if local else 1800
        score, _ = judge(np.asarray(incumbent['H']), _observed_pixels(mask)[::5], mask, rgb, max_cells=cap)
        if chosen['score'] < 1.15 * score + .02:
            return None
    return chosen


def _legacy_repeated_grid(rgb, mask):
    points = _observed_pixels(mask)[::4]
    options = []
    for scale in (.25, .38):
        proposals, _ = template_proposals(rgb, mask, scale, repeat=True)
        for name, h in proposals:
            score, proof = judge(h, points, mask, rgb)
            options.append(dict(name=f'repeat-{scale}-{name}', H=h, score=score, proof=proof))
    for option in sorted(options, key=lambda item: -item['score'])[:3]:
        if option['proof'].get('verified', 0) < 3:
            continue
        h = refine(option['H'], mask, rgb, points)
        if h is not None:
            score, proof = judge(h, points, mask, rgb)
            options.append(dict(name=option['name']+'-refit', H=h, score=score, proof=proof))
    eligible = [item for item in options if item['score'] >= .12
                and item['proof'].get('verified', 0) >= max(4, .30 * item['proof'].get('tested', 0))
                and item['proof'].get('verified_span_fraction', 0) >= .35]
    return max(eligible, key=lambda item: item['score'], default=None)


def propose_grids(packet, planes, rgb, sky):
    """Return screened grid replacements and their image-only evidence."""
    incumbent = {chart['id']: chart for chart in packet['charts']}
    supports = []
    for plane in _largest_walls(planes, 1000, 3):
        if any(key.startswith(plane['id']+'~p') for key in incumbent):
            continue
        mask = native_mask(plane, rgb.shape[1::-1]) & ~sky
        if mask.sum() >= 1000:
            supports.append((plane, mask))

    charts, evidence = {}, {}
    for local, method in ((False, 'independent-texture-fold'), (True, 'local-texture-anchors')):
        for plane, mask in supports:
            key = plane['id']
            previous = incumbent.get(key, {})
            try:
                option = _choose_wall_grid(rgb, mask, previous, local=local)
                if option is None:
                    continue
                chart = _fit_chart(plane, previous, option, method, mask, rgb)
                if not chart['cells']:
                    continue
                if 'anchor_cells' in option and not (option['anchor_cells'] >= 80 and option['anchor_tiles'] >= 8):
                    fold = charts.get(key)
                    footprint = [(cell['u'], cell['v']) for cell in chart['cells']]
                    if fold is None or not coherent_with(fold['H'], option['H'], footprint):
                        continue
            except np.linalg.LinAlgError:
                # An ambiguous or edge-on source grid can yield a singular homography.
                continue
            if option['score'] <= evidence.get(key, {}).get('score', 0):
                continue
            charts[key] = border_filter([chart], sky)[0][0]
            evidence[key] = dict(method=method, option=option['name'], score=option['score'])
    return charts, evidence


def recover_empty_grid(planes, rgb, sky):
    """Try the pinned whole-sprite fallback on an otherwise empty export."""
    charts, evidence = {}, {}
    for plane in _largest_walls(planes, 750, 4):
        mask = native_mask(plane, rgb.shape[1::-1]) & ~sky
        if mask.sum() < 750:
            continue
        try:
            option = _legacy_repeated_grid(rgb, mask)
            if option is None:
                continue
            method = 'empty-grid-native-atlas'
            chart = _fit_chart(plane, {}, option, method, mask, rgb)
        except np.linalg.LinAlgError:
            continue
        chart['cells'] = [cell for cell in chart['cells'] if not cell.get('fallback')]
        if chart['cells']:
            charts[plane['id']] = border_filter([chart], sky)[0][0]
            evidence[plane['id']] = dict(method=method, option=option['name'], score=option['score'])
    return charts, evidence


def apply_appearance(packet, proposals, evidence, rgb):
    """Keep verified or appearance-supported cells within each photographed footprint."""
    fitted, trace = {}, {}
    for key, chart in proposals.items():
        support = empirical_cells(chart, rgb)
        cells = [cell for cell in chart['cells'] if (cell['u'], cell['v']) in support]
        trace[key] = dict(evidence[key], offered=len(chart['cells']), retained=len(cells))
        if cells:
            fitted[key] = dict(chart, cells=cells)
    original = packet['charts']
    existing = {chart['id'] for chart in original}
    charts = [fitted.get(chart['id'], chart) for chart in original]
    charts.extend(chart for key, chart in fitted.items() if key not in existing)
    return dict(packet, charts=charts), trace
