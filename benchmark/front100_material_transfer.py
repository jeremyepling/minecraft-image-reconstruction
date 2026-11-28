"""Test material-only readout from a second source grid and audit the reference ruler."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_score_validation import _native_owners
from benchmark.expanded_scores import load_reference
from benchmark.front100_grid_match_provenance import audited_export, face_overlap, owner_counts
from benchmark.mobile_surface_evidence import parent
from benchmark.relative_face_scoring import _yaw
from benchmark.typed_structures import pooled_scores, score, typed_pack
from engine.geometry import project

UNIT = np.array([[0, 0], [1, 0], [1, 1], [0, 1]])


def donor_grids(packet):
    result = {}
    for chart in packet['charts']:
        if chart.get('method') != 'local-atlas-window':
            continue
        allowed = set(map(tuple, chart['export_uv'])) if 'export_uv' in chart else None
        verified = {(c['u'], c['v']): c for c in chart['cells']
                    if not c.get('fallback', True) and c.get('confidence', 0) >= .75
                    and c.get('mask_coverage', 0) >= .78
                    and (allowed is None or (c['u'], c['v']) in allowed)}
        if verified:
            matrix = np.asarray(chart['H'])
            result.setdefault(parent(chart['id']), []).append((matrix, np.linalg.inv(matrix), verified))
    return result


def transfer(cells, donor):
    """A donor must contain the receiver's center and cover 70% of its native quad."""
    blocks = {cell['xyz']: cell['block'] for cell in cells}
    changes = {}
    grids = donor_grids(donor)
    for cell in cells:
        if not cell['fallback'] or cell['chart'].startswith('horizontal-'):
            continue
        quad = np.array(cell['quad'], dtype='float32')
        area = cv2.contourArea(quad)
        if area <= 0:
            continue
        labels = set()
        for matrix, inverse, verified in grids.get(parent(cell['chart']), ()):
            center_uv = np.floor(project(inverse, quad.mean(axis=0))).astype(int)
            donor_cell = verified.get(tuple(center_uv))
            if donor_cell is None:
                continue
            donor_quad = project(matrix, UNIT + center_uv).astype('float32')
            covered, _ = cv2.intersectConvexConvex(quad, donor_quad)
            if covered >= .70 * area:
                labels.add('minecraft:' + donor_cell['block_id'].removeprefix('minecraft:'))
        if len(labels) == 1:
            label = labels.pop()
            changes[cell['xyz']] = label
            blocks[cell['xyz']] = label
    return blocks, changes


def paired_ids(before, after, truth):
    common = before.keys() & after.keys() & truth.keys()
    old = {p for p in common if before[p]['block'] == truth[p]}
    new = {p for p in common if after[p]['block'] == truth[p]}
    return dict(common=len(common), old_correct=len(old), new_correct=len(new), gained=len(new-old),
                lost=len(old-new), unchanged_correct=len(old & new))


def native_faces(chart, ids, labels):
    """One winner per observed reference face, selected by native overlap independently of IDs."""
    allowed = set(map(tuple, chart['export_uv'])) if 'export_uv' in chart else None
    hits = {'center': {}, 'full': {}}
    for cell in chart['cells']:
        uv = cell['u'], cell['v']
        if allowed is not None and uv not in allowed:
            continue
        matrix = np.asarray(chart['H'])
        quad = project(matrix, UNIT + uv)
        x, y = np.floor(project(matrix, np.asarray(uv) + .5)).astype(int)
        if not (0 <= y < ids.shape[0] and 0 <= x < ids.shape[1]):
            continue
        idx = int(ids[y, x])
        if idx == 0:
            continue
        face = labels['faces'][idx - 1]
        iou, _ = face_overlap(quad, face)
        block = 'minecraft:' + cell['block_id'].removeprefix('minecraft:')
        record = (iou, uv, block, cell['fallback'])
        old = hits['center'].get(idx)
        if old is None or (iou, uv) > old[:2]:
            hits['center'][idx] = record
        if iou >= .5:
            counts = owner_counts(quad, ids)
            if counts.get(idx, 0) >= .5 * sum(counts.values()):
                old = hits['full'].get(idx)
                if old is None or (iou, uv) > old[:2]:
                    hits['full'][idx] = record
    return hits


def native_pair(before, after, labels):
    result = {}
    for gate in before:
        a, b = before[gate], after[gate]
        common = a.keys() & b.keys()
        def tally(hits, keys):
            return sum(hits[i][2] == labels['blocks'][labels['faces'][i-1]['block']-1]['block_id'] for i in keys)
        result[gate] = dict(common=len(common), old_correct=tally(a, common), new_correct=tally(b, common),
                            old_paired_fallback=sum(a[i][3] for i in common),
                            new_paired_fallback=sum(b[i][3] for i in common), old_faces=len(a), new_faces=len(b),
                            old_all_correct=tally(a, a), new_all_correct=tally(b, b))
    return result


def world(p, receipt):
    return tuple(a + b for a, b in zip(_yaw(p, receipt['yaw_quarters']), receipt['translation'], strict=True))


def evaluate_change(method, entry, source, donor, out):
    receipt, cells, registered = source
    proposed, changed = transfer(cells, donor)
    payload, decoded = typed_pack({p: b.removeprefix('minecraft:') for p, b in proposed.items()})
    dest = out / method / entry['id'] / 'reconstruction.zip'
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(payload)
    assert decoded == proposed and set(decoded) == {c['xyz'] for c in cells}
    result = dict(pack_sha256=digest(dest), donors_accepted=len(changed),
                  ids_changed=sum(c['xyz'] in changed and c['block'] != changed[c['xyz']] for c in cells),
                  geometry=receipt['geometry'], registration_status=receipt['registration_status'])
    return result, changed, decoded


def grade(entry, source, result, changed, decoded, assigned_local, reference):
    receipt, _, registered = source
    # Material assignment in the original writer can reflect any contributor to a shared XYZ.
    assigned = assigned_local | changed.keys()
    if receipt['registration_status'] == 'resolved':
        aligned = {world(p, receipt): label for p, label in decoded.items()}
        assert aligned.keys() == registered.keys()
        scores = score(aligned, reference.truth, reference.optional, {world(p, receipt) for p in assigned})
        assert score({p: c['block'] for p, c in registered.items()}, reference.truth, reference.optional,
                     {world(p, receipt) for p in assigned_local}) == receipt['scores']
        new = {p for p in aligned.keys() & reference.truth.keys() if aligned[p] == reference.truth[p]}
        old = {p for p in registered.keys() & reference.truth.keys() if registered[p]['block'] == reference.truth[p]}
        result.update(gained=len(new-old), lost=len(old-new))
    else:
        scores = dict(receipt['scores'], assigned=len(assigned), fallback=len(decoded)-len(assigned))
        result.update(gained=0, lost=0)
    result['scores'] = scores


def run(job):
    args, entry = job
    marker = entry['id']
    cv2.setNumThreads(1)
    assert digest(Path(entry['variants']['original']['image'])) == entry['rgb_sha256']
    paths = dict(base=args.base/'original'/marker, harmonic=args.harmonic/'original'/marker)
    golden_path = args.skew / 'exact' / 'original' / marker
    if golden_path.is_dir():
        paths.update(identity=args.skew/'identity'/'original'/marker, golden=golden_path)
    arms = {k: audited_export(v, entry) for k, v in paths.items()}
    packets = {k: read(v/'oriented-charts.json') for k, v in paths.items()}
    candidates = {}
    for receiver, donor in [('base', 'harmonic'), ('harmonic', 'base')]:
        candidates[receiver] = evaluate_change(receiver, entry, arms[receiver], packets[donor], args.out)
    reference = load_reference(entry)
    assert reference.hashes == entry['reference_sha256']
    summary = dict(id=marker, split=entry['split'], source_sha256=entry['rgb_sha256'], reference_sha256=reference.hashes,
                   saved={k: dict(geometry=rec['geometry'], scores=rec['scores'], pack_sha256=rec['pack_sha256'],
                                  translation=rec['translation'], yaw_quarters=rec['yaw_quarters'])
                          for k, (rec, _, _) in arms.items()}, transfer={})
    for receiver, (result, changed, decoded) in candidates.items():
        assigned = set(map(tuple, read(paths[receiver]/'assembly.json')['assigned']))
        grade(entry, arms[receiver], result, changed, decoded, assigned, reference)
        summary['transfer'][receiver] = result
    if 'golden' in arms:
        summary['common_positions'] = {a: paired_ids(arms[a][2], arms['golden'][2], reference.truth)
                                       for a in ('base','identity','harmonic')}
        detail = read(args.skew/'measure'/(marker+'.json'))
        assert detail['source_sha256'] == entry['rgb_sha256'] and detail['reference_sha256'] == reference.hashes
        labels = read(Path(entry['frame'])/'labels.json')
        with np.load(Path(entry['frame'])/'labels.npz') as raster:
            ids = raster['face_id']
            _native_owners(labels, ids, raster['depth_z'], reference.pose)
        hits = {}
        for arm in ('identity','golden'):
            packet = read(paths[arm]/'charts.json')
            hits[arm] = native_faces(next(c for c in packet['charts'] if c['id'] == detail['chart']), ids, labels)
        summary['same_native_faces_identity_golden'] = native_pair(hits['identity'], hits['golden'], labels)
    save(args.out/'cases'/(marker+'.json'), summary)
    print(marker, {k: (v['ids_changed'], v['gained'], v['lost']) for k,v in summary['transfer'].items()}, flush=True)
    return summary


def pool(rows):
    result = {}
    for category in ('saved', 'transfer'):
        result[category] = {}
        for arm in sorted({arm for r in rows for arm in r[category]}):
            selected = [r[category][arm] for r in rows if arm in r[category]]
            pooled = dict(frames=len(selected), geometry=pooled_scores([a['geometry'] for a in selected]),
                          scores=pooled_scores([a['scores'] for a in selected]))
            if category == 'transfer':
                for key in ('donors_accepted','ids_changed','gained','lost'):
                    pooled[key] = sum(r[key] for r in selected)
            result[category][arm] = pooled
    for category in ('same_native_faces_identity_golden','common_positions'):
        result[category] = {}
        for case in rows:
            for key, counts in case.get(category, {}).items():
                result[category].setdefault(key, Counter()).update(counts)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('base','harmonic','skew','out'):
        parser.add_argument('--'+name, type=Path, required=True)
    parser.add_argument('--all', action='store_true', help='Also score ordinary and harmonic source transfer on nonpilot views.')
    parser.add_argument('--workers', type=int, default=1)
    args = parser.parse_args()
    entries = read(args.base/'fixtures.json')['cases']
    if not args.all:
        entries = [e for e in entries if (args.skew/'exact'/'original'/e['id']).is_dir()]
    with ProcessPoolExecutor(max_workers=args.workers) as executor:
        rows = list(executor.map(run, [(args, e) for e in entries]))
    groups = {'all': rows, 'ruler_pilot': [r for r in rows if 'common_positions' in r]}
    groups.update({k: [r for r in rows if r['split'] == k] for k in sorted({r['split'] for r in rows})})
    save(args.out/'summary.json', {k: pool(v) for k, v in groups.items()})
    print('Completed', len(rows), flush=True)


if __name__ == '__main__':
    main()

