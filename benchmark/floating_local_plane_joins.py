"""Test source-only coplanar joins supported locally by facing, depth and atlas crops."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
from pathlib import Path
from unittest.mock import patch

import cv2
import numpy as np
from PIL import Image

from benchmark import relative_face_assembly as solver
from benchmark.expanded_baseline import digest, read, save
from benchmark.floating_cloud_replay import check_handoff
from benchmark.floating_expanded_run import score_export
from benchmark.floating_selective_replay import assemble_arm
from benchmark.full_block_lattice import verify_sprite
from engine.geometry import UNIT, project
from runtime.mode import image_only


ORDINARY = solver.coplanar_joins


def points(chart):
    h = np.asarray(chart['H'])
    records = sorted((c['u'], c['v']) for c in chart['cells'])
    uv = np.asarray(records)[np.linspace(0, len(records)-1, min(len(records), 240)).astype(int)]
    centers = project(h, uv + .5)
    quads = project(h, uv[:, None] + UNIT)
    pitch = np.linalg.norm(quads - np.roll(quads, 1, axis=1), axis=-1).min(1)
    return uv, centers, quads, pitch


def close_points(a, b):
    a_uv, a_xy, _, a_pitch = a
    b_uv, b_xy, _, b_pitch = b
    distance = np.linalg.norm(a_xy[:, None] - b_xy[None, :], axis=2)
    i, j = distance.argmin(axis=1), distance.argmin(axis=0)
    scale_a = np.minimum(a_pitch, b_pitch[i])
    scale_b = np.minimum(b_pitch, a_pitch[j])
    near_a = np.flatnonzero(distance.min(axis=1) <= np.minimum(40., 2.3*scale_a))
    near_b = np.flatnonzero(distance.min(axis=0) <= np.minimum(40., 2.3*scale_b))
    return near_a, near_b


def verify_crops(samples, near, rgb):
    quads = samples[2]
    choices = near[np.linspace(0, len(near)-1, min(12, len(near))).astype(int)]
    hits = [verify_sprite(rgb, quad[[3, 2, 1, 0]]) for quad in quads[choices]]
    return sum(r is not None and r[2] >= .70 for r in hits)


def proposed_join(a, b, aa, bb, i, j, max_depth, rgb):
    if not aa or not bb or a['normal_axis'] != b['normal_axis'] or abs(a['normal_axis']) == 2:
        return None
    if np.dot(a['normal_camera'], b['normal_camera']) < .96:
        return None
    d1, d2 = a.get('relative_inverse_depth'), b.get('relative_inverse_depth')
    if d1 is None or d2 is None or abs(d1-d2) > max_depth:
        return None
    ia, ib = close_points(aa, bb)
    if min(len(ia), len(ib)) < 4:
        return None
    sa, sb = aa[0][ia] + .5, bb[0][ib] + .5
    if min(np.linalg.matrix_rank(s - s.mean(0)) for s in (sa, sb)) != 2:
        return None
    sa = sa[np.linspace(0, len(sa)-1, min(len(sa), 20)).astype(int)]
    sb = sb[np.linspace(0, len(sb)-1, min(len(sb), 20)).astype(int)]
    ha, ma, tangent = solver._tangent_coordinates(a)
    hb, mb, _ = solver._tangent_coordinates(b)
    sa, sb = sa @ ma.T, sb @ mb.T
    # Each chart must independently reproduce the other chart's integer offset at the photographed seam.
    delta_a = sa - project(np.linalg.solve(hb, ha), sa)
    delta_b = project(np.linalg.solve(ha, hb), sb) - sb
    offset_a = np.rint(np.median(delta_a, axis=0))
    offset_b = np.rint(np.median(delta_b, axis=0))
    if not np.isfinite(np.r_[delta_a, delta_b]).all() or not np.array_equal(offset_a, offset_b):
        return None
    error = np.max(np.abs(np.r_[delta_a, delta_b]-offset_a), axis=1)
    if np.quantile(error, .90) > .18 or error.max() > .26:
        return None
    native_a, native_b = verify_crops(aa, ia, rgb), verify_crops(bb, ib, rgb)
    if min(native_a, native_b) < 2:
        return None
    shift = np.zeros(3, dtype=int)
    shift[tangent] = offset_a.astype(int)
    return dict(i=i, j=j, shift=tuple(shift.tolist()), edges=0, error=float(error.mean()),
                independent_samples=len(error), image_edges=[], kind='local-plane', native_atlas=[native_a, native_b])


def joiner(rgb, accepted):
    def test(charts, pixel_tol):
        ordinary = ORDINARY(charts, pixel_tol)
        seen = {(j['i'], j['j']) for j in ordinary}
        caches = [points(c) if len(c['cells']) >= 6 else None for c in charts]
        depths = [c['relative_inverse_depth'] for c in charts if c.get('relative_inverse_depth') is not None]
        max_depth = max(.025, .12*np.ptp(depths)) if depths else .025
        added = []
        for i, j in combinations(range(len(charts)), 2):
            if (i, j) in seen:
                continue
            result = proposed_join(charts[i], charts[j], caches[i], caches[j], i, j, max_depth, rgb)
            if result is not None:
                added.append(result)
                accepted.append(dict(result, chart_ids=[charts[i]['id'], charts[j]['id']]))
        return ordinary + sorted(added, key=lambda r: (-min(r['native_atlas']), r['error']))
    return test


def run(job):
    entry, mask_root, input_root, out, mode = job
    cv2.setNumThreads(1)
    name = entry['id']
    source = Path(entry['variants']['original']['image'])
    base = read(input_root / 'case.json')
    handoff = mask_root / 'source-handoff'
    packet = read(input_root / 'charts.json')
    check_handoff(packet, handoff, entry['rgb_sha256'])
    if digest(source) != entry['rgb_sha256'] or digest(input_root / 'charts.json') != base['charts_sha256']:
        raise ValueError(f'Mismatched frozen source for {name}')
    planes = read(handoff / 'surfaces.json')['planes']
    offered = []
    dst = out / 'original' / name
    dst.parent.mkdir(parents=True, exist_ok=True)
    with image_only(), Image.open(source) as opened:
        rgb = np.asarray(opened.convert('RGB'))
        if mode == 'local-plane':
            with patch.object(solver, 'coplanar_joins', joiner(rgb, offered)):
                assembly = assemble_arm(packet, planes, rgb, {}, 2.5, dst, save_trace=True)
        else:
            assembly = assemble_arm(packet, planes, rgb, {}, 5., dst, save_trace=True)
    save(dst / 'charts.json', packet)
    score, aligned = score_export(entry, dst / 'reconstruction.zip', assembly)
    save(dst / 'aligned-placements.json.gz', [[*xyz, b] for xyz, b in sorted(aligned.items())])
    save(dst / 'case.json', dict(base, score=score, charts_sha256=digest(dst / 'charts.json'),
        oriented_charts_sha256=digest(dst / 'oriented-charts.json'), assembly_sha256=digest(dst / 'assembly.json')))
    return dict(id=name, before=base['score'], after=score, local_join_offers=offered,
                selected=assembly['selected'], actual_joins=assembly['joins'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ('fixtures', 'baseline', 'out'):
        parser.add_argument('--' + arg, type=Path, required=True)
    parser.add_argument('--input', type=Path)
    parser.add_argument('--case', nargs='+')
    parser.add_argument('--mode', choices=('local-plane', 'wide-edge'), default='local-plane')
    parser.add_argument('--workers', type=int, default=3)
    args = parser.parse_args()
    base = args.input or args.baseline
    jobs = [(entry, args.baseline / 'original' / entry['id'], base / 'original' / entry['id'], args.out, args.mode)
            for entry in read(args.fixtures)['cases'] if not args.case or entry['id'] in args.case]
    results = []
    with ProcessPoolExecutor(args.workers) as pool:
        for row in pool.map(run, jobs):
            results.append(row)
            print(row['id'], len(row['local_join_offers']), row['after']['geometry']['strict'], flush=True)
    save(args.out / 'results.json', dict(fixture_sha256=digest(args.fixtures), mode=args.mode, cases=results))


if __name__ == '__main__':
    main()
