"""Reference-only diagnostic for integer offsets on already accepted joins at fixed component membership."""

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import cv2
import numpy as np

from benchmark import relative_face_assembly as solver
from benchmark.expanded_baseline import digest, read, save
from benchmark.floating_corroborated_joins import check_input, copy_receipt, materialize, predict
from benchmark.floating_wall_grid_headroom import aggregate, aligned_summary, reference
from benchmark.front100_grid_match_provenance import face_overlap, owner_counts
from benchmark.mask_blocks import decoded_pack
from benchmark.relative_face_scoring import _yaw
from engine.geometry import UNIT, project


def chart_origin(chart, quarter, data):
    """Infer one evaluator-only local 3D origin from independently owned full source faces."""
    owners, faces, blocks, _, _ = data
    u, v = [solver.axis_vector(a) for a in chart['axes']]
    normal = solver.axis_vector(chart['normal_axis'])
    world_normal = tuple(_yaw(normal, quarter))
    offset = np.minimum(0, u) + np.minimum(0, v) - np.maximum(0, normal)
    allowed = set(map(tuple, chart['export_uv'])) if 'export_uv' in chart else None
    uv = np.asarray([(c['u'], c['v']) for c in chart['cells']
                     if allowed is None or (c['u'], c['v']) in allowed], dtype=int)
    if not len(uv):
        return dict(votes=[], matched=0, origin=None)
    h = np.asarray(chart['H'])
    quads = project(h, uv[:, None, :] + UNIT)
    centers = project(h, uv + .5)
    votes = Counter()
    for (a, b), quad, center in zip(uv, quads, centers, strict=True):
        if not np.isfinite(quad).all() or not np.isfinite(center).all():
            continue
        x, y = np.floor(center).astype(int)
        if not (0 <= x < owners.shape[1] and 0 <= y < owners.shape[0]):
            continue
        fid = int(owners[y, x])
        face = faces.get(fid)
        if face is None or tuple(face['normal_world']) != world_normal:
            continue
        block = blocks[face['block']]
        if block.get('geometry_kind', 'full_cube') != 'full_cube' or face_overlap(quad, face)[0] < .50:
            continue
        counts = owner_counts(quad, owners)
        if counts.get(fid, 0) * 2 < sum(counts.values()):
            continue
        # Invert the fixed registration rotation. Only differences between these chart origins are consumed.
        world = np.asarray(_yaw(block['xyz_world'], (-quarter) % 4))
        delta = world - (offset + a * u + b * v)
        votes[tuple(map(int, delta))] += 1
    top = votes.most_common(2)
    reliable = bool(top and top[0][1] >= 2 and 2 * top[0][1] > sum(votes.values()))
    return dict(votes=top, matched=sum(votes.values()), origin=top[0][0] if reliable else None)


def corrected_edges(assembly, charts, source_ass, data, quarter, scope, cache):
    old_pairs = {frozenset(j['chart_ids']) for j in source_ass['joins']}
    selected = set(assembly['selected'])
    edges, audits = [], []
    for edge in assembly['joins']:
        pair = set(edge['chart_ids'])
        if not (quarter is not None and edge['kind'] == 'edge' and pair <= selected and
                (scope == 'selected' or frozenset(pair) not in old_pairs)):
            edges.append(edge)
            continue
        i, j = (edge[k] for k in ('i', 'j'))
        for index in (i, j):
            if index not in cache:
                cache[index] = chart_origin(charts[index], quarter, data)
        a, b = cache[i]['origin'], cache[j]['origin']
        offset = tuple(int(n) for n in np.subtract(b, a)) if a is not None and b is not None else None
        audit = dict(chart_ids=edge['chart_ids'], observed=edge['shift'], reference=offset,
                     reliable=offset is not None, changed=offset is not None and tuple(edge['shift']) != offset,
                     offered_segments=edge['edges'])
        audits.append(audit)
        edges.append(dict(edge, shift=offset) if audit['changed'] else edge)
    return edges, audits


def run_case(job):
    entry, strict, photo, out, row = job
    cv2.setNumThreads(1)
    name = entry['id']
    verified = {p: check_input(p, entry) for p in (strict, photo)}
    records = {p: read(p / 'assembly.json') for p in (strict, photo)}
    assert verified[strict]['oriented_charts_sha256'] == verified[photo]['oriented_charts_sha256']
    assert verified[strict]['charts_sha256'] == verified[photo]['charts_sha256']
    assert records[strict]['orientation'] == records[photo]['orientation']
    charts = read(strict / 'oriented-charts.json')['charts']
    packet = read(strict / 'charts.json')['charts']
    report = dict(id=name, family=entry['family'], split=entry['split'], wall_faces=row['wall_faces'],
                  arms={}, edges={}, origins={})
    data = None
    cache = {}
    for kind, src, label, scope in [('strict-offset', strict, 'strict', 'selected'),
                                    ('photo-offset', photo, 'photo-edge', 'selected'),
                                    ('relaxed-only-offset', photo, 'photo-edge', 'new')]:
        base, assembly = verified[src], records[src]
        stage = row['arms'][label]
        assert stage['score']['pack_sha256'] == base['score']['pack_sha256']
        report['arms'][label] = stage
        selected = set(assembly['selected'])
        anchor = assembly['orientation']
        quarter = base['score']['yaw_quarters']
        # Leaving the offsets alone through this exact path must retain coordinates and assigned materials.
        replay, no_op = predict(packet, charts, anchor, assembly['joins'], [], fixed_component=selected)
        if no_op != decoded_pack(src / 'reconstruction.zip') or set(map(tuple, replay['assigned'])) != set(map(tuple, assembly['assigned'])):
            raise AssertionError(f'Offset intervention no-op changed the selected build on {name}')
        has_edge = any(j['kind'] == 'edge' and set(j['chart_ids']) <= selected for j in assembly['joins'])
        if has_edge and quarter is not None and data is None:
            data = reference(entry)
        edges, audits = corrected_edges(assembly, charts, records[strict], data, quarter, scope, cache)
        report['edges'][kind] = audits
        dst = out / kind / 'original' / name
        if any(a['changed'] for a in audits):
            rec, blocks = predict(packet, charts, anchor, edges, [], fixed_component=selected)
            assert set(rec['selected']) == selected
            materialize(entry, src, dst, base, rec, blocks)
            stats = aligned_summary(dst, entry, data)[0]
            assert stats['face_sets']['offers'] == stage['face_sets']['offers']
        else:
            copy_receipt(src, dst)
            stats = stage
        report['arms'][kind] = stats
    report['origins'] = {charts[k]['id']: v for k, v in cache.items()}
    save(out / 'cases' / (name + '.json'), report)
    return report


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for k in ('fixtures', 'joined', 'out'):
        ap.add_argument('--' + k, type=Path, required=True)
    ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--case', nargs='+')
    args = ap.parse_args()
    ref = read(args.joined / 'report.json')
    assert ref['fixture_sha256'] == digest(args.fixtures)
    lookup = {r['id']: r for r in ref['cases']}
    jobs = []
    for e in read(args.fixtures)['cases']:
        n = e['id']
        if not args.case or n in args.case:
            paths = [args.joined / a / 'original' / n for a in ('strict', 'photo-edge')]
            jobs.append((e, *paths, args.out, lookup[n]))
    rows = []
    with ProcessPoolExecutor(args.workers) as pool:
        for f in as_completed([pool.submit(run_case, job) for job in jobs]):
            row = f.result()
            rows.append(row)
            print(row['id'], len(rows), flush=True)
    rows.sort(key=lambda r: r['id'])
    save(args.out / 'report.json', dict(fixture_sha256=ref['fixture_sha256'], cases=rows, aggregate=aggregate(rows)))


if __name__ == '__main__':
    main()
