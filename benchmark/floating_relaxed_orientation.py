"""Replay only the signed-axis decision on frozen, image-derived chart packets."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import partial
from pathlib import Path
from shutil import copyfile
from time import time_ns
from unittest.mock import patch

import cv2
import numpy as np

from benchmark import floating_patch_combined as horizontal
from benchmark import relative_face_assembly as solver
from benchmark.expanded_baseline import digest, read, save
from benchmark.floating_cloud_replay import check_handoff
from benchmark.floating_expanded_run import score_export
from benchmark.floating_selective_replay import assemble_arm
from benchmark.mask_blocks import decoded_pack
from runtime.mode import image_only


ARMS = ('ordinary', 'lenient', 'seam', 'bypass', 'winding', 'hint-only', 'winding-hint', 'winding-fallback')


def compass(charts):
    walls = [c for c in charts if c.get('cells') and c.get('normal_camera') is not None
             and abs(c['normal_camera'][1]) < .67]
    if not walls:
        return [], None, None
    anchor = max(walls, key=lambda c: (len(c['cells']), c.get('confidence', 0), c['id']))
    forward = np.array(anchor['normal_camera'], dtype=float)
    forward[1] = 0
    forward /= np.linalg.norm(forward)
    up = np.array([0., -1., 0.])
    return walls, anchor, np.array([np.cross(up, forward), up, forward])


def alternatives(chart, basis, mode):
    """Offer only Manhattan walls in the anchor's original signed coordinate frame."""
    h = np.asarray(chart['H'])
    center = np.median([(c['u'], c['v']) for c in chart['cells']], axis=0) + .5
    at = solver.project(h, center)
    ends = [solver.project(h, center + d) for d in np.eye(2)]
    if at is None or any(p is None for p in ends):
        return []
    tangents = np.asarray(ends) - at
    lengths = np.linalg.norm(tangents, axis=1)
    if min(lengths) < 1e-6:
        return []
    vertical = abs(tangents[:, 1]) / lengths
    dots = basis @ chart['normal_camera']
    best_up = int(np.argmax(vertical))
    best_normal = int(np.argmax(abs(dots)))
    if mode == 'winding':
        # On a front face, projected winding is opposite the parity of U,V and its
        # outward normal. This recovers the side sign when its screen-X cue vanishes.
        winding = np.linalg.det(tangents)
        if (chart['normal_camera'][2] >= 0 or best_normal == 1 or abs(dots[best_normal]) < .65
                or vertical[best_up] < .75 or vertical[best_up] - vertical[1-best_up] < .20
                or abs(winding) < .08 * np.prod(lengths)):
            return []
        side = 2-best_normal
        normal_code = best_normal+1 if dots[best_normal] > 0 else -(best_normal+1)
        axes = [0, 0]
        axes[best_up] = 2 if tangents[best_up, 1] < 0 else -2
        axes[1-best_up] = side+1
        parity = np.dot(np.cross(*(solver.axis_vector(code) for code in axes)), solver.axis_vector(normal_code))
        if parity * winding > 0:
            axes[1-best_up] *= -1
        return [dict(chart, axes=axes, normal_axis=normal_code)]
    if mode == 'bypass':
        options = [(max((0, 2), key=lambda n: abs(dots[n])), best_up)]
    elif mode == 'lenient':
        if (best_normal == 1 or abs(dots[best_normal]) < .55 or vertical[best_up] < .60
                or vertical[best_up] - vertical[1-best_up] < .08):
            return []
        options = [(best_normal, best_up)]
    else:
        options = [(n, up) for n in (0, 2) for up in (0, 1)
                   if abs(dots[n]) >= .22 and vertical[up] >= .40]
    out = []
    for normal, up in options:
        side = 2 - normal
        if mode != 'bypass' and abs(basis[side, 0]) < (.12 if mode == 'lenient' else .05):
            continue
        axes = [0, 0]
        axes[up] = 2 if tangents[up, 1] < 0 else -2
        axes[1-up] = side+1 if tangents[1-up, 0] * basis[side, 0] > 0 else -(side+1)
        out.append(dict(chart, axes=axes, normal_axis=normal+1 if dots[normal] > 0 else -(normal+1)))
    return out


def seam_choice(options, anchors, boundaries):
    """Require two ordinary edge units to one existing chart and an unambiguous axis choice."""
    votes = []
    for chart in options:
        candidate_edges = solver.face_boundary(chart)
        def cached(c, depth):
            return candidate_edges if c is chart else boundaries[c['id']]
        with patch.object(solver, 'face_boundary', cached):
            joins, _ = solver.propose_joins([*anchors, chart], min_edges=2, edge_pixels=2.5)
        hits = [j for j in joins if j['j'] == len(anchors)]
        if hits:
            best = max(hits, key=lambda j: (j['edges'], -j['error']))
            votes.append((best['edges'], best['error'], chart, anchors[best['i']]['id']))
    votes.sort(key=lambda row: (-row[0], row[1]))
    if not votes:
        return None, []
    distinct = len(votes) == 1 or votes[0][0] > votes[1][0] or votes[1][1]-votes[0][1] >= .4
    report = [dict(edges=n, error=e, axes=c['axes'], normal=c['normal_axis'], neighbor=a)
              for n, e, c, a in votes]
    return votes[0][2] if distinct else None, report


def orient(charts, original, fixed_horizontal, mode):
    ordinary, hint = solver._walls(charts)
    if ordinary != original:
        raise ValueError('Frozen wall orientation differs from the production compass')
    accepted = {c['id']: c for c in ordinary}
    walls, anchor, basis = compass(charts)
    rejected = [c for c in walls if c['id'] not in accepted]
    anchors = [*ordinary, *fixed_horizontal]
    candidates, votes = {}, {}
    boundaries = {}
    fallback = mode == 'winding-fallback'
    winding = mode in ('winding-hint', 'winding-fallback')
    if mode not in ('ordinary', 'hint-only') and (not fallback or hint is None):
        for c in rejected:
            options = alternatives(c, basis, 'winding' if winding else mode)
            candidates[c['id']] = len(options)
            chosen = options[0] if options else None
            if mode == 'seam' and options:
                if not boundaries:
                    boundaries = {a['id']: solver.face_boundary(a) for a in anchors}
                chosen, votes[c['id']] = seam_choice(options, anchors, boundaries)
            if chosen is not None:
                accepted[c['id']] = chosen
    if hint is None and anchor and anchor['id'] in accepted:
        hint = dict(normal_camera=anchor['normal_camera'], local_normal_axis=accepted[anchor['id']]['normal_axis'])
    if (mode == 'hint-only' or winding) and hint is None and anchor and accepted:
        # basis[2] was constructed from this very normal. Its own UV quality cannot
        # change the compass shared by the other admitted walls.
        hint = dict(normal_camera=anchor['normal_camera'], local_normal_axis=3)
    rescued = sorted(accepted.keys() - {c['id'] for c in ordinary})
    return [accepted[c['id']] for c in walls if c['id'] in accepted], hint, dict(
        input_walls=len(walls), ordinary_admitted=len(ordinary), ordinary_rejected=[c['id'] for c in rejected],
        alternatives=candidates, seam_votes=votes, rescued=rescued)


def replay(entry, base, source, target, mode):
    cv2.setNumThreads(1)
    target.parent.mkdir(parents=True, exist_ok=True)
    source_case = read(source / 'case.json')
    packet = read(source / 'charts.json')
    check_handoff(packet, base / 'source-handoff', entry['rgb_sha256'])
    for name in ('charts', 'oriented-charts', 'assembly'):
        if digest(source / (name+'.json')) != source_case[name.replace('-', '_')+'_sha256']:
            raise ValueError(f'Changed {name} for {entry["id"]}')
    trace = read(source / 'oriented-charts.json')['charts']
    fixed_horizontal = [c for c in trace if abs(c['normal_axis']) == 2]
    original = [c for c in trace if abs(c['normal_axis']) != 2]
    with image_only():
        walls, hint, audit = orient(packet['charts'], original, fixed_horizontal, mode)
        with (patch.object(solver, 'oriented', return_value=(walls, hint)),
              patch.object(horizontal, 'horizontal_charts', return_value=fixed_horizontal)):
            assembly = assemble_arm(packet, [], np.empty((0, 0, 3)), {}, 2.5, target, save_trace=True)
    copyfile(source / 'charts.json', target / 'charts.json')
    if mode == 'ordinary':
        if (decoded_pack(target / 'reconstruction.zip') != decoded_pack(source / 'reconstruction.zip')
                or read(target / 'assembly.json') != read(source / 'assembly.json')
                or read(target / 'oriented-charts.json')['charts'] != trace):
            raise ValueError(f'Frozen no-op failed for {source}')
    if mode == 'hint-only':
        archived = read(source / 'assembly.json')
        if (decoded_pack(target / 'reconstruction.zip') != decoded_pack(source / 'reconstruction.zip')
                or {k: v for k, v in read(target / 'assembly.json').items() if k != 'orientation'}
                != {k: v for k, v in archived.items() if k != 'orientation'}):
            raise ValueError('Hint-only modified local assembly')
    scored, aligned = score_export(entry, target / 'reconstruction.zip', assembly)
    save(target / 'aligned-placements.json.gz', [[*p, m] for p, m in sorted(aligned.items())])
    rescued = set(audit['rescued'])
    audit.update(rescued_joined=sorted(rescued.intersection(c for j in assembly['joins'] for c in j['chart_ids'])),
                 rescued_selected=sorted(rescued.intersection(assembly['selected'])),
                 remaining_rejected=sorted(set(audit['ordinary_rejected']) - rescued),
                 selected=assembly['selected'], selected_blocks=assembly['size'])
    save(target / 'orientation.json', audit)
    save(target / 'case.json', dict(id=entry['id'], source_sha256=entry['rgb_sha256'], score=scored,
         **{name.replace('-', '_')+'_sha256': digest(target / (name+'.json')) for name in
            ('charts', 'oriented-charts', 'assembly')}))


def case(job, base, source, out, arms):
    entry = job
    marker = Path('original') / entry['id']
    for arm in arms:
        dest = out / arm / marker
        if not (dest / 'case.json').is_file():
            if dest.exists():
                dest.rename(dest.with_name(f'{dest.name}.incomplete-{time_ns()}'))
            replay(entry, base / marker, source / marker, dest, arm)
    return entry['id']


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    for flag in ('baseline', 'source', 'out'):
        parser.add_argument('--'+flag, type=Path, required=True)
    parser.add_argument('--workers', type=int, default=3)
    parser.add_argument('--arms', nargs='+', choices=ARMS, default=ARMS)
    parser.add_argument('--case', action='append')
    opts = parser.parse_args()
    entries = read(opts.baseline / 'fixtures.json')['cases']
    opts.out.mkdir(parents=True, exist_ok=True)
    for arm in opts.arms:
        (opts.out / arm).mkdir(exist_ok=True)
        copyfile(opts.baseline / 'fixtures.json', opts.out / arm / 'fixtures.json')
    if opts.case:
        entries = [e for e in entries if e['id'] in opts.case]
    worker = partial(case, base=opts.baseline, source=opts.source, out=opts.out, arms=opts.arms)
    with ProcessPoolExecutor(opts.workers) as pool:
        for marker in pool.map(worker, entries):
            print(marker, flush=True)


if __name__ == '__main__':
    run()
