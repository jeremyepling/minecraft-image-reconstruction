"""Retain documented shared corners when replacing a source chart, using screenshot-only decisions."""

import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from benchmark import relative_face_assembly as solver
from benchmark.expanded_baseline import digest, read, save
from benchmark.floating_cloud_replay import check_handoff
from benchmark.floating_corroborated_joins import check_input, copy_receipt, materialize, predict
from benchmark.floating_expanded_run import score_export
from benchmark.floating_selective_replay import assemble_arm
from benchmark.floating_wall_grid_headroom import aggregate, aligned_summary, reference
from runtime.mode import image_only


def pair(edge):
    return frozenset(edge['chart_ids'])


def lost_selected_seams(ordinary, alternate):
    """A selected incumbent edge needs at least two independently measured unit segments."""
    selected = set(ordinary['selected'])
    offered = {pair(j) for j in alternate['joins'] if j['kind'] == 'edge'}
    return [j for j in ordinary['joins'] if j['kind'] == 'edge' and j['edges'] >= 2 and
            pair(j) <= selected and pair(j) not in offered]


def measured_segment(chart, pixels):
    inverse = np.linalg.inv(np.array(chart['H']))
    try:
        uv = np.stack([solver.project(inverse, p) for p in pixels])
        rounded = np.rint(uv).astype(int)
    except (ValueError, TypeError):
        return None
    if np.abs(uv - rounded).max() > .19 or np.abs(rounded[1] - rounded[0]).sum() != 1:
        return None
    projected = np.array([solver.project(np.array(chart['H']), p) for p in rounded])
    error = float(np.linalg.norm(projected - pixels, axis=1).max())
    if error > min(5., .19 * np.linalg.norm(pixels[1] - pixels[0])):
        return None
    # One directly seen adjacent cell must own this chart edge. Never export a seam cell.
    lo = rounded.min(axis=0)
    off_axis = 1 - int(np.argmax(np.abs(rounded[1] - rounded[0])))
    other = lo.copy()
    other[off_axis] -= 1
    present = {(c['u'], c['v']) for c in chart['cells']}
    if tuple(lo) not in present and tuple(other) not in present:
        return None
    basis = np.array([solver.axis_vector(a) for a in chart['axes']])
    return rounded @ basis, error


def transport(seam, charts):
    ids = [c['id'] for c in charts]
    if any(k not in ids for k in seam['chart_ids']):
        return None
    i, j = sorted(ids.index(k) for k in seam['chart_ids'])
    a, b = charts[i], charts[j]
    if abs(a['normal_axis']) == abs(b['normal_axis']):
        return None
    votes = defaultdict(dict)
    for segment in seam['image_edges']:
        points = np.asarray(segment)
        left, right = measured_segment(a, points), measured_segment(b, points)
        if left is None or right is None:
            continue
        shifts = left[0] - right[0]
        if np.array_equal(shifts[0], shifts[1]):
            key = tuple(shifts[0].tolist())
            segment_key = tuple(sorted(tuple(p) for p in left[0]))
            votes[key][segment_key] = (segment, max(left[1], right[1]))
    options = sorted(votes, key=lambda key: -len(votes[key]))
    if not options or len(votes[options[0]]) < 2:
        return None
    best = options[0]
    if len(options) > 1 and len(votes[options[1]]) == len(votes[best]):
        return None
    evidence = list(votes[best].values())
    return dict(i=i, j=j, shift=best, edges=len(evidence), error=float(np.mean([e[1] for e in evidence])),
                image_edges=[e[0] for e in evidence], kind='carried-seam')


def rollback(changed, lost, original, alt):
    endpoints = set().union(*(pair(j) for j in lost)) if lost else set()
    rollback_ids = endpoints.intersection(changed)
    if not rollback_ids:
        return None, []
    old = {c['id']: c for c in original['charts']}
    charts = [old[c['id']] if c['id'] in rollback_ids else c for c in alt['charts']
              if c['id'] not in rollback_ids or c['id'] in old]
    # The bank replaces by chart ID and appends new charts. Restore a dropped incident chart if needed.
    chart_ids = {c['id'] for c in charts}
    charts += [c for c in original['charts'] if c['id'] in rollback_ids - chart_ids]
    packet = dict(alt, charts=charts)
    return packet, sorted(rollback_ids)


def save_rollback(entry, packet, base, rgb, src, dst):
    planes = read(src / 'source-handoff' / 'surfaces.json')['planes']
    check_handoff(packet, src / 'source-handoff', entry['rgb_sha256'])
    dst.parent.mkdir(parents=True, exist_ok=True)
    assembly = assemble_arm(packet, planes, rgb, {}, 2.5, dst, save_trace=True)
    save(dst / 'charts.json', packet)
    return assembly


def run_case(job):
    entry, src, alt, out, stages, wall_faces = job
    cv2.setNumThreads(1)
    name = entry['id']
    base, alt_base = check_input(src, entry), check_input(alt, entry)
    assert base['score']['pack_sha256'] == stages['baseline']['score']['pack_sha256']
    assert alt_base['score']['pack_sha256'] == stages['alternate']['score']['pack_sha256']
    assert digest(Path(entry['variants']['original']['image'])) == entry['rgb_sha256']
    old_ass, alt_ass = [read(f / 'assembly.json') for f in (src, alt)]
    old, new = [read(f / 'charts.json') for f in (src, alt)]
    before, after = [{c['id']: c for c in p['charts']} for p in (old, new)]
    changed = {k for k in before.keys() | after.keys() if before.get(k) != after.get(k)}
    lost = lost_selected_seams(old_ass, alt_ass)
    rollback_packet, rollback_ids = rollback(changed, lost, old, new)
    rollback_dir = out / 'rollback' / 'original' / name
    transport_dir = out / 'transport' / 'original' / name
    row = dict(id=name, family=entry['family'], split=entry['split'], wall_faces=wall_faces, arms=dict(stages),
               lost=[dict(charts=j['chart_ids'], edges=j['edges']) for j in lost],
               changed=sorted(changed), rollback=rollback_ids)
    carried = []
    rollback_ass = None
    transport_ass = None
    with image_only():
        if rollback_packet is not None:
            if rollback_packet['charts'] == old['charts']:
                rollback_source = 'baseline'
            else:
                rollback_source = 'new'
                with Image.open(entry['variants']['original']['image']) as image:
                    rollback_ass = save_rollback(entry, rollback_packet, base, np.array(image.convert('RGB')), src, rollback_dir)
        else:
            rollback_source = 'alternate'
        if lost:
            charts = read(alt / 'oriented-charts.json')['charts']
            carried = [e for j in lost if (e := transport(j, charts))]
            if carried:
                strict, _ = solver.propose_joins(charts, 1, edge_pixels=2.5)
                planes = solver.coplanar_joins(charts, .5)
                # All incumbent strict image joins have priority over transported seams.
                transport_ass, blocks = predict(new['charts'], charts, alt_ass['orientation'], [*strict, *carried], planes)
    # Visible reference enters only after both predictions have been decided.
    data = None
    if rollback_source == 'new':
        score, aligned = score_export(entry, rollback_dir / 'reconstruction.zip', rollback_ass)
        save(rollback_dir / 'aligned-placements.json.gz', [[*p, b] for p, b in sorted(aligned.items())])
        save(rollback_dir / 'case.json', dict(base, score=score,
             charts_sha256=digest(rollback_dir / 'charts.json'), assembly_sha256=digest(rollback_dir / 'assembly.json'),
             oriented_charts_sha256=digest(rollback_dir / 'oriented-charts.json')))
        data = reference(entry)
        row['arms']['rollback'] = aligned_summary(rollback_dir, entry, data)[0]
    else:
        copy_receipt(src if rollback_source == 'baseline' else alt, rollback_dir)
        row['arms']['rollback'] = stages[rollback_source]
    if transport_ass is not None:
        materialize(entry, alt, transport_dir, alt_base, transport_ass, blocks)
        if data is None:
            data = reference(entry)
        row['arms']['transport'] = aligned_summary(transport_dir, entry, data)[0]
        assert row['arms']['transport']['face_sets']['offers'] == row['arms']['alternate']['face_sets']['offers']
    else:
        copy_receipt(alt, transport_dir)
        row['arms']['transport'] = stages['alternate']
    row['rollback_source'] = rollback_source
    row['transported'] = carried
    row['selected'] = {k: read(p / 'assembly.json')['selected'] for k, p in
                       (('baseline', src), ('alternate', alt), ('rollback', rollback_dir), ('transport', transport_dir))}
    row['changed_anchor_on_rollback'] = read(rollback_dir / 'assembly.json')['orientation'] != alt_ass['orientation']
    save(out / 'cases' / (name + '.json'), row)
    return row


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for k in ('baseline', 'alternate', 'stages', 'out'):
        ap.add_argument('--' + k, type=Path, required=True)
    ap.add_argument('--stage-arm', required=True)
    ap.add_argument('--case', nargs='+')
    ap.add_argument('--workers', type=int, default=4)
    args = ap.parse_args()
    stages = read(args.stages / 'report.json')
    fixture = args.baseline / 'fixtures.json'
    assert digest(fixture) == stages['fixture_sha256']
    look = {r['id']: r for r in stages['cases']}
    jobs = []
    for entry in read(fixture)['cases']:
        n = entry['id']
        if args.case and n not in args.case:
            continue
        row = look[n]
        receipts = dict(baseline=row['arms']['baseline'], alternate=row['arms'][args.stage_arm])
        jobs.append((entry, args.baseline / 'original' / n, args.alternate / 'original' / n, args.out,
                     receipts, row['wall_faces']))
    rows = []
    with ProcessPoolExecutor(args.workers) as pool:
        for future in as_completed([pool.submit(run_case, job) for job in jobs]):
            row = future.result()
            rows.append(row)
            print(row['id'], len(row['lost']), len(row['transported']), len(rows), flush=True)
    rows.sort(key=lambda r: r['id'])
    save(args.out / 'report.json', dict(fixture_sha256=digest(fixture), cases=rows, aggregate=aggregate(rows)))


if __name__ == '__main__':
    main()
