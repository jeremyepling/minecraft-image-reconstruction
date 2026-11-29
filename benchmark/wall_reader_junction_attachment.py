"""Try screenshot-supported perpendicular chart junctions against a fixed epoch-20 build."""

import argparse
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

import cv2
import numpy as np

from benchmark import relative_face_assembly as solver
from benchmark import visible_block_training_score as score
from benchmark.expanded_scores import pooled_typed
from benchmark.typed_structures import pooled_scores
from benchmark.wall_reader_origin_replay import cell_offset, render
from runtime.mode import mark_image_only


@dataclass(frozen=True)
class AttachmentProposal:
    chart: str
    anchor: str
    offset: tuple
    image_edges: list
    error_px: float


def in_incumbent_frame(source_charts, anchors):
    oriented, _ = solver.oriented(source_charts)
    common = next((c for c in oriented if c['id'] in anchors), None)
    if common is None:
        return {}
    fixed = anchors[common['id']]
    source_axes = [*common['axes'], common['normal_axis']]
    fixed_axes = [*fixed['axes'], fixed['normal_axis']]
    axis_map = {a: b for a, b in zip(source_axes, fixed_axes, strict=True)}
    axis_map.update({-a: -b for a, b in zip(source_axes, fixed_axes, strict=True)})
    mapped = {c['id']: dict(c, axes=[axis_map[a] for a in c['axes']],
                           normal_axis=axis_map[c['normal_axis']]) for c in oriented}
    if any(c['id'] in anchors and
           (c['axes'], c['normal_axis']) != (anchors[c['id']]['axes'], anchors[c['id']]['normal_axis'])
           for c in mapped.values()):
        return {}
    return mapped


def supported_edge(edge, evidence, left, right):
    start, end = map(np.asarray, edge)
    if np.linalg.norm(end - start) < 7:
        return False
    xy = np.rint(start + np.linspace(.15, .85, 9)[:, None] * (end - start)).astype(int)
    if np.any(xy < 0) or np.any(xy >= evidence.shape[::-1]):
        return False
    x, y = xy.T
    return np.count_nonzero(evidence[y, x] & left[y, x] & right[y, x]) >= 6


def propose(donor, anchors, masks, edges):
    proposals = []
    examined = Counter()
    donor_id = donor['id']
    for anchor in anchors.values():
        anchor_id = anchor['id']
        if abs(anchor['normal_axis']) == abs(donor['normal_axis']):
            continue
        anchor_mask = masks.get(score.parent(anchor_id))
        if anchor_mask is None:
            continue
        examined['perpendicular_anchors'] += 1
        joins, _ = solver.propose_joins([anchor, donor], min_edges=1, edge_pixels=2.5)
        examined['aligned_edge_pairs'] += len(joins)
        for join in joins:
            supported = [edge for edge in join['image_edges']
                         if supported_edge(edge, edges, anchor_mask, masks[donor_id])]
            if supported:
                proposals.append(AttachmentProposal(donor_id, anchor_id, tuple(join['shift']),
                                                     supported, join['error']))
    return proposals, examined


def source_phase(entry, fixture, old, out):
    name = entry['id']
    ctrl = old / name
    receipt = score.read(ctrl / 'source-receipt.json')
    base = ctrl / 'learned'
    if (receipt['source_sha256'] != entry['rgb_sha256'] or
            any(score.digest(base / f) != h for f, h in receipt['arms']['learned'].items())):
        raise ValueError(f'{name}: changed source control')
    packet = score.read(base / 'assembly.json')
    origins = packet['selected_origins']
    chart_list = score.read(base / 'oriented-charts.json')['charts']
    anchors = {c['id']: c for c in chart_list if c['id'] in origins and abs(c['normal_axis']) != 2}
    saved = ctrl / 'source-proposals.json.gz'
    if score.digest(saved) != receipt['source_proposals_sha256']:
        raise ValueError(f'{name}: changed offers')
    candidates = {key: r['offered'] for key, r in score.read(saved)['learned'].items()
                  if key not in origins and (r.get('offered') or {}).get('cells')}
    if not candidates or not anchors:
        return dict(status='no offered donor' if not candidates else 'no selected wall anchor',
                    offered=len(candidates), donors={})
    inputs = score.SourceWallInputs.load(Path(entry['variants']['original']['image']), fixture / 'original' / name)
    native_masks = inputs.all_wall_masks | inputs.masks
    kernel = np.ones((5, 5), np.uint8)
    masks = {k: cv2.dilate(native_masks[k].astype('uint8'), kernel).astype(bool)
             for k in candidates.keys() | {score.parent(a) for a in anchors} if k in native_masks}
    gray = cv2.cvtColor(inputs.rgb, cv2.COLOR_RGB2GRAY)
    edge = cv2.dilate(cv2.Canny(gray, 40, 100), np.ones((3, 3), np.uint8)).astype(bool)
    mapped = in_incumbent_frame(inputs.packet['charts'] + list(candidates.values()), anchors)
    occupied = set(score.decoded_pack(base / 'reconstruction.zip'))
    added = []
    decisions = {}
    updated = dict(origins)
    for key in sorted(candidates):
        donor = mapped.get(key)
        if donor is None:
            decisions[key] = dict(status='orientation unresolved')
            continue
        proposals, examined = propose(donor, anchors, masks, edge)
        locations = {tuple(a + b for a, b in zip(origins[p.anchor], p.offset, strict=True)) for p in proposals}
        record = decisions[key] = dict(proposals=[asdict(p) for p in proposals], **examined)
        if len(locations) != 1:
            if locations:
                record['status'] = 'ambiguous offset'
            elif not examined['perpendicular_anchors']:
                record['status'] = 'no perpendicular anchor'
            elif not examined['aligned_edge_pairs']:
                record['status'] = 'no aligned grid edge'
            else:
                record['status'] = 'no photographed junction'
            continue
        (location,) = locations
        allowed = set(map(tuple, donor['export_uv'])) if 'export_uv' in donor else None
        visible = [(c['u'], c['v']) for c in donor['cells']]
        cells = {tuple((location + cell_offset(donor, uv)).tolist())
                 for uv in visible if allowed is None or uv in allowed}
        if not cells or cells & occupied:
            record['status'] = 'empty or occupied placement'
            continue
        occupied.update(cells)
        added.append(donor)
        updated[key] = list(location)
        record.update(status='accepted', origin=location)
    if added:
        out.mkdir()
        render(out / 'candidate', inputs, packet,
               [c for c in chart_list if c['id'] not in {a['id'] for a in added}] + added, updated)
        before = score.decoded_pack(base / 'reconstruction.zip')
        after = score.decoded_pack(out / 'candidate/reconstruction.zip')
        if any(after.get(xyz) != block for xyz, block in before.items()):
            raise ValueError(f'{name}: candidate changed an incumbent coordinate or material')
    return dict(status='evaluated', offered=len(candidates), donors=decisions)


def score_phase(entry, old, out, result):
    name = entry['id']
    ctrl = old / name
    base = ctrl / 'learned'
    baseline = score.read(ctrl / 'score.json')['arms']['learned']['score']
    accepted = {wall for wall, d in result['donors'].items() if d['status'] == 'accepted'}
    if not accepted:
        return dict(baseline=baseline, candidate=baseline, paired={}, own_faces=0, own_positions=0)
    reference = score.load_reference(entry)
    owners, faces, _ = score.native_reference(entry, reference)
    assembly = score.read(base / 'assembly.json')
    _, before = score._exported_cells(base, assembly, baseline)
    candidate = out / 'candidate'
    record = score.read(candidate / 'assembly.json')
    measured, _ = score.score_export(entry, candidate / 'reconstruction.zip', record, reference=reference)
    _, after = score._exported_cells(candidate, record, measured)
    matched = own = 0
    for xyz, cell in after.items():
        if cell['chart'] in accepted:
            _, native = score._face_matches([np.asarray(cell['quad'])], owners, faces)
            matched += bool(native)
            own += any(tuple(faces[f]['xyz_world']) == xyz for f in native)
    return dict(baseline=baseline, candidate=measured,
                paired=score._paired(before, after, reference.truth, accepted), own_faces=matched, own_positions=own)


def main():
    mark_image_only()
    cv2.setNumThreads(1)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('data', type=Path)
    parser.add_argument('out', type=Path)
    args = parser.parse_args()
    fixture = args.data / 'pilot-source-v2/validation'
    epoch = args.data / 'evaluations/pv2v/epoch-020/all'
    manifest = fixture / 'fixtures.json'
    entries = score.read(manifest)['cases']
    digest = score.digest(manifest)
    if (digest != score.read(epoch / 'summary.json')['fixtures_sha256']
            or len(entries) != 48 or any(e['split'] != 'validation' for e in entries)):
        raise ValueError('Expected the frozen 48-view validation manifest')
    args.out.mkdir(parents=True)
    original = epoch / 'cases'
    rows = {e['id']: source_phase(e, fixture, original, args.out / e['id']) for e in entries}
    score.save(args.out / 'source-decisions.json', rows)
    scored = {e['id']: score_phase(e, original, args.out / e['id'], rows[e['id']]) for e in entries}
    arms = {arm: dict(geometry=pooled_scores([r[arm]['geometry'] for r in scored.values()]),
                      ids=pooled_typed([r[arm]['scores'] for r in scored.values()]))
            for arm in ('baseline', 'candidate')}
    statuses = Counter(d['status'] for r in rows.values() for d in r['donors'].values())
    score.save(args.out / 'summary.json', dict(fixtures_sha256=digest, frames=len(entries), arms=arms,
               view_status=Counter(r['status'] for r in rows.values()), donor_status=statuses,
               offered=sum(r['offered'] for r in rows.values()), own_faces=sum(r['own_faces'] for r in scored.values()),
               own_positions=sum(r['own_positions'] for r in scored.values()),
               source_decisions_sha256=score.digest(args.out / 'source-decisions.json'),
               decisions=rows, accepted_views={k: r for k, r in scored.items() if r['paired']}))


if __name__ == '__main__':
    main()
