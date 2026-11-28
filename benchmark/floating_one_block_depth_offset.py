"""Measure placement from correcting observed short wall-normal offsets only."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference
from benchmark.floating_detached_placement_oracle import add, component_cells, save_pack
from benchmark.floating_wall_grid_headroom import aligned_summary, reference
from benchmark.front100_grid_match_provenance import audit_cells, audited_export
from benchmark.mask_blocks import decoded_pack
from benchmark.relative_face_assembly import axis_vector
from benchmark.relative_face_scoring import _yaw


ARMS = ('single-cell-depth-reference', 'contiguous-depth-reference')


def candidates(registered, oriented, native, score, visible, maximum):
    owners, faces, blocks, wall, _ = native
    yaw = score['yaw_quarters']
    extras = [cell for pos, cell in registered.items() if pos not in visible]
    examples, nominated = Counter(), []
    for piece in audit_cells(extras, owners, faces, blocks)[0].values():
        key = piece['chart']
        closest = piece['dominant_block']
        if (piece['dominant_face'] not in wall or piece['face_iou'] < .50 or
                piece['dominant_pixels'] * 2 < piece['pixels']):
            examples['unverified_native_wall'] += 1
            continue
        pos = add(_yaw(piece['xyz'], yaw), score['translation'])
        normal = _yaw(axis_vector(oriented[key]['normal_axis']).tolist(), yaw)
        if tuple(faces[piece['dominant_face']]['normal_world']) != normal:
            examples['incompatible_wall_direction'] += 1
            continue
        delta = tuple(a - b for a, b in zip(closest, pos, strict=True))
        signed_steps = sum(d * n for d, n in zip(delta, normal, strict=True))
        if not 1 <= abs(signed_steps) <= maximum or delta != tuple(signed_steps * n for n in normal):
            examples['other_offsets'] += 1
            continue
        steps = abs(signed_steps)
        examples[f'confirmed_{steps}_block_normal'] += 1
        # Delta is the corrective move. Moving inward repairs a block pasted
        # in front of its own photographed face, and vice versa.
        examples[f'{steps}_block_' + ('front' if signed_steps < 0 else 'behind')] += 1
        if closest in registered:
            examples['expected_position_already_pasted'] += 1
            continue
        if closest not in visible:
            raise ValueError('Native full wall witness was absent from visible score targets')
        local_shift = _yaw(delta, (-yaw) % 4)
        nominated.append(dict(piece, local_shift=local_shift, target=add(piece['xyz'], local_shift), steps=steps))
    return nominated, dict(examples)


def contiguous(offered):
    memberships = defaultdict(set)
    for move in offered:
        memberships[move['chart'], move['local_shift']].add(tuple(move['uv']))
    for move in offered:
        u, v = move['uv']
        others = memberships[move['chart'], move['local_shift']]
        if any(p in others for p in ((u-1, v), (u+1, v), (u, v-1), (u, v+1))):
            yield move


def select(offered, ordinary):
    winners = {}
    for move in sorted(offered, key=lambda c: -c['face_iou']):
        target = move['target']
        if target not in ordinary:
            winners.setdefault(target, move)
    return list(winners.values())


def move_cells(charts, existing, exported, changes, ordinary):
    by_chart = defaultdict(dict)
    for cell in exported:
        by_chart[cell['chart']][tuple(cell['uv'])] = cell
    new = {key: dict(chart) for key, chart in charts.items()}
    origins = dict(existing)
    moved = {(c['chart'], tuple(c['uv'])): c for c in changes}
    for chart_id, origin in existing.items():
        original = [cell for cell in charts[chart_id]['cells']
                    if (cell['u'], cell['v']) in by_chart[chart_id]]
        kept, shifted = [], defaultdict(list)
        for cell in original:
            proposal = moved.get((chart_id, (cell['u'], cell['v'])))
            if proposal:
                shifted[proposal['local_shift']].append(cell)
            else:
                kept.append(cell)
        new[chart_id].update(cells=kept)
        for index, (shift, subset) in enumerate(shifted.items(), 700):
            name = f'{chart_id}~p{index}'
            new[name] = dict(new[chart_id], id=name, cells=subset)
            origins[name] = list(add(origin, shift))
    cells = component_cells(origins, new)
    expected = dict(ordinary)
    for move in changes:
        material = expected.pop(tuple(move['xyz']))
        expected[move['target']] = material
    if {p: cell[2] for p, cell in cells.items()} != expected:
        raise ValueError('Depth replay changed a cell outside the selected moves')
    return new, origins, cells


def job(args):
    entry, root, out, *requested = args
    maximum = requested[0] if requested else 1
    cv2.setNumThreads(1)
    name = entry['id']
    original = root / 'original' / name
    native = reference(entry)
    labels = load_reference(entry)
    visible = labels.truth.keys()
    baseline, _ = aligned_summary(original, entry, native)
    score, exported, registered = audited_export(original, entry)
    chart_record = read(original / 'oriented-charts.json')
    chart_map = {c['id']: c for c in chart_record['charts']}
    assembly = read(original / 'assembly.json')
    ordinary = decoded_pack(original / 'reconstruction.zip')
    offered, proof = candidates(registered, chart_map, native, score, visible, maximum) if registered else ([], {})
    arms = {'baseline': baseline}
    for arm, raw in zip(ARMS, (offered, contiguous(offered)), strict=True):
        accepted = select(raw, ordinary)
        if accepted:
            updated, origins, cells = move_cells(chart_map, assembly['selected_origins'], exported, accepted, ordinary)
            orient = dict(chart_record, charts=list(updated.values()))
        else:
            origins, cells, orient = assembly['selected_origins'], {}, chart_record
        output = out / arm / 'original' / name
        row = save_pack(entry, output, origins, cells, original, orient, assembly, native, labels)
        arms[arm] = dict(row, moved=len(accepted), moved_by_steps=dict(Counter(move['steps'] for move in accepted)))
    receipt = dict(id=name, proof=proof, selected_distinct_targets=len(select(offered, ordinary)),
                   max_offset=maximum, arms=arms)
    save(out / 'cases' / f'{name}.json', receipt)
    print(name, [proof.get(f'confirmed_{steps}_block_normal', 0) for steps in range(1, maximum + 1)],
          [arms[arm]['moved'] for arm in ARMS], flush=True)
    return receipt


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ('baseline', 'fixtures', 'out'):
        p.add_argument('--' + key, required=True, type=Path)
    p.add_argument('--workers', type=int, default=4)
    p.add_argument('--case', nargs='+')
    p.add_argument('--max-offset', type=int, choices=(1, 2, 3), default=1)
    args = p.parse_args()
    entries = [row for row in read(args.fixtures)['cases'] if not args.case or row['id'] in args.case]
    if not entries or (args.case and len(entries) != len(set(args.case))):
        p.error('Fixture is missing one or more requested views')
    with ProcessPoolExecutor(args.workers) as pool:
        cases = list(pool.map(job, [(entry, args.baseline, args.out, args.max_offset) for entry in entries]))
    save(args.out / 'report.json', dict(fixture_sha256=digest(args.fixtures), cases=cases))


if __name__ == '__main__':
    main()
