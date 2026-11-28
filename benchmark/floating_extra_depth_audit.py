"""Measure whether strict extras lie one world-axis block from native source owners."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path

import cv2

from benchmark.expanded_baseline import digest, read, save
from benchmark.floating_wall_grid_headroom import reference
from benchmark.front100_grid_match_provenance import audited_export, audit_cells


AXES = ('x', 'y', 'z')
BINS = ('1', '2', '3', '>3')
REPORT_DIRECTIONS = ('wall_front', 'wall_behind', 'above', 'below', 'lateral_same_height',
                     'vertical_in_plane', 'lateral_vertical_in_plane', 'mixed_front', 'mixed_behind')
SHELLS = {
    radius: [shift for shift in product(range(-radius, radius+1), repeat=3)
             if sum(map(abs, shift)) == radius]
    for radius in (1, 2, 3)
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def shifted(point, offset):
    x, y, z = point
    dx, dy, dz = offset
    return x+dx, y+dy, z+dz


def nearby(extra, truth, missing):
    first_axes, missing_axes = set(), set()
    for shift in SHELLS[1]:
        neighbor = shifted(extra, shift)
        axis = next(i for i, value in enumerate(shift) if value)
        if neighbor in truth:
            first_axes.add(AXES[axis])
        if neighbor in missing:
            missing_axes.add(AXES[axis])
    if first_axes:
        return '1', first_axes, missing_axes
    for radius in (2, 3):
        if any(shifted(extra, shift) in truth for shift in SHELLS[radius]):
            return str(radius), first_axes, missing_axes
    return '>3', first_axes, missing_axes


def delta_category(delta, normal):
    axis = next(i for i, value in enumerate(normal) if value)
    normal_steps = delta[axis] * normal[axis]
    tangential = [value for i, value in enumerate(delta) if i != axis and value]
    if tangential:
        return ('mixed' if normal_steps else 'in-plane'), normal_steps, axis
    if abs(normal_steps) == 1:
        return 'one-normal', normal_steps, axis
    if abs(normal_steps) > 1:
        return 'larger-normal', normal_steps, axis
    raise ValueError(f'An extra cannot equal its visible owner: {delta}, {normal}')


def physical_direction(delta, normal_steps):
    if normal_steps:
        axial = sum(map(abs, delta)) == abs(normal_steps)
        if axial:
            return 'front' if normal_steps > 0 else 'behind'
        return 'mixed_front' if normal_steps > 0 else 'mixed_behind'
    if delta[1] == 0:
        return 'lateral_same_height'
    if delta[0] == delta[2] == 0:
        return 'vertical_in_plane'
    return 'lateral_vertical_in_plane'


def distance_bin(distance):
    return str(distance) if distance <= 3 else '>3'


def verified_cell(proof):
    return (proof['dominant_face'] and proof['pixels'] and 2 * proof['dominant_pixels'] >= proof['pixels']
            and proof['face_iou'] >= .5)


def audit(folder, entry, data, include_claims):
    owners, faces, blocks, _, _ = data
    truth = {tuple(row['xyz_world']): row['block_id'] for row in blocks.values()}
    score, cells, exported = audited_export(folder, entry)
    correct = set(exported) & set(truth)
    missing = set(truth) - set(exported)
    extras = set(exported) - set(truth)
    strict = score['geometry']['strict']
    status = score['registration_status']
    counts = Counter(strict_correct=strict['correct'], strict_missed=strict['missed'],
                     strict_extras=strict['extras'], packed_blocks=score['exported'])
    counts[status + '_views'] += 1
    if status != 'resolved':
        counts['unresolved_extras'] = strict['extras']
        return dict(counts=dict(counts), registration=status, classes={}, roi={}, directions={},
                    eligible={}, chart_shifts=[], claims=[], pack_sha256=score['pack_sha256'])
    require((len(correct), len(missing), len(extras)) == (strict['correct'], strict['missed'], strict['extras']),
            f'The aligned export does not reproduce strict location counts: {entry["id"]}')
    counts['aligned_extras'] = len(extras)
    local_proofs, _ = audit_cells(cells, owners, faces, blocks)
    def strong_correct_at(position):
        proof = local_proofs[exported[position]['xyz']]
        return bool(verified_cell(proof) and proof['dominant_block'] == position)

    strong_correct = {position for position in correct if strong_correct_at(position)}
    counts['strong_correct'] = len(strong_correct)
    counts['strong_correct_id'] = sum(exported[position]['block'] == truth[position] for position in strong_correct)
    evidence = {}
    all_claims = defaultdict(list)
    groups = defaultdict(Counter)
    directions = defaultdict(Counter)
    for xyz in extras:
        distance, axes, missing_axes = nearby(xyz, truth, missing)
        counts['distance_' + distance] += 1
        counts['axis_adjacent_any'] += bool(axes)
        counts['axis_adjacent_missing'] += bool(missing_axes)
        counts.update('axis_adjacent_any_' + axis for axis in axes)
        counts.update('axis_adjacent_missing_' + axis for axis in missing_axes)
        cell = exported[xyz]
        proof = local_proofs[cell['xyz']]
        if not verified_cell(proof):
            counts['no_native_verified'] += 1
            if not proof['dominant_face'] or not proof['pixels']:
                counts['no_native_owner'] += 1
            elif 2 * proof['dominant_pixels'] < proof['pixels']:
                counts['native_minority'] += 1
            else:
                counts['native_low_iou'] += 1
            continue
        target = proof['dominant_block']
        require(target in truth, f'Native source owner is outside visible truth in {entry["id"]}')
        face = faces[proof['dominant_face']]
        delta = tuple(placed - observed for placed, observed in zip(xyz, target, strict=True))
        category, signed_steps, axis = delta_category(delta, face['normal_world'])
        direction = physical_direction(delta, signed_steps)
        owner_distance = sum(map(abs, delta))
        directions[direction][distance_bin(owner_distance)] += 1
        source_id_matches = cell['block'] == truth[target]
        owner_already_placed = target in exported
        occupied_strong = target in strong_correct
        record = dict(extra=xyz, owner=target, face=proof['dominant_face'], chart=cell['chart'], uv=cell['uv'],
                      delta=delta, category=category, axis=AXES[axis], signed_normal_steps=signed_steps,
                      direction=direction, owner_distance=owner_distance,
                      plane_coordinate=face['corners_world'][0][axis], owner_normal=face['normal_world'],
                      source_quad=cell['quad'], packed_id=cell['block'], reference_id=truth[target],
                      source_id_matches=source_id_matches, owner_already_placed=owner_already_placed,
                      owner_existing_id_matches=owner_already_placed and exported[target]['block'] == truth[target],
                      owner_existing_strong=occupied_strong, iou=proof['face_iou'],
                      native_pixel_fraction=proof['dominant_pixels'] / proof['pixels'])
        evidence[xyz] = record
        all_claims[target].append(record)
        counts['native_verified'] += 1
        typed_key = 'same_id' if source_id_matches else 'different_id'
        owner_key = 'owner_already_placed' if owner_already_placed else 'owner_missing'
        counts[f'{category}_{typed_key}'] += 1
        counts[f'{category}_{owner_key}'] += 1
        counts[f'{category}_owner_existing_id_matches'] += record['owner_existing_id_matches']
        counts[f'{category}_owner_existing_strong'] += occupied_strong
        counts[f'{category}_adjacent_to_any'] += bool(axes)
        counts[f'{category}_adjacent_to_any_missing'] += bool(missing_axes)
        if category == 'one-normal':
            counts[f'one_normal_{AXES[axis]}'] += 1
            counts['one_normal_positive' if signed_steps > 0 else 'one_normal_negative'] += 1
        if direction in ('front', 'behind') and owner_distance <= 3:
            groups[(record['chart'], delta)]['certified_claims'] += 1
            groups[(record['chart'], delta)]['missing_claims'] += not owner_already_placed
    classes = Counter(row['category'] for row in evidence.values())
    roi = Counter()
    eligible = defaultdict(Counter)
    for owner, claims in all_claims.items():
        classes['unique_owners'] += 1
        classes['unique_owners_missing'] += owner in missing
        classes['unique_owners_multiple_claims'] += len(claims) > 1
        if owner in missing and len(claims) == 1:
            [claim] = claims
            eligible[claim['direction']][distance_bin(claim['owner_distance'])] += 1
            eligible[claim['direction'] + '_correct_id'][distance_bin(claim['owner_distance'])] += claim['source_id_matches']
            claim['one_to_one_missing'] = True
            if claim['direction'] in ('front', 'behind') and claim['owner_distance'] <= 3:
                groups[(claim['chart'], claim['delta'])]['one_to_one_missing'] += 1
                groups[(claim['chart'], claim['delta'])]['one_to_one_missing_correct_id'] += claim['source_id_matches']
        axial = [row for row in claims if row['category'] == 'one-normal']
        if not axial:
            continue
        roi['unique_one_normal_owners'] += 1
        roi['unique_one_normal_missing_owners'] += owner in missing
        roi['unique_one_normal_owners_already_placed'] += owner in exported
        roi['duplicate_one_normal_claims'] += len(axial) - 1
        roi['one_normal_owner_has_multiple_verified_extra_claims'] += len(claims) > 1
        if owner in missing and len(claims) == 1:
            roi['one_to_one_missing'] += 1
            roi['one_to_one_missing_with_correct_id'] += axial[0]['source_id_matches']
    require(counts['native_verified'] + counts['no_native_verified'] == len(extras),
            f'Incomplete classification for {entry["id"]}')
    require(sum(sum(bins.values()) for bins in directions.values()) == counts['native_verified'],
            f'Signed distance and direction omit native-supported extras on {entry["id"]}')
    by_chart = defaultdict(set)
    for point, source in exported.items():
        by_chart[source['chart']].add(point)
    charts = []
    for (chart, delta), row in groups.items():
        current = by_chart[chart]
        stationary = set(exported) - current
        translated = {shifted(point, tuple(-step for step in delta)) for point in current}
        entire_chart = stationary | translated
        charts.append(dict(chart=chart, delta=delta, **row, chart_packed_blocks=len(current),
                           already_correct=len(current & correct), already_strong=len(current & strong_correct),
                           whole_chart_correct_gained=len((entire_chart & truth.keys()) - correct),
                           whole_chart_correct_lost=len(correct - entire_chart),
                           whole_chart_targets_already_occupied=len(translated & stationary),
                           whole_chart_conflicts_strong=len(translated & stationary & strong_correct)))
    claims = list(evidence.values()) if include_claims else []
    return dict(counts=dict(counts), registration=status, classes=dict(classes), roi=dict(roi),
                directions={k: dict(v) for k, v in directions.items()},
                eligible={k: dict(v) for k, v in eligible.items()},
                chart_shifts=sorted(charts, key=lambda row: (-row.get('one_to_one_missing', 0), row['chart'], row['delta'])),
                claims=sorted(claims, key=lambda row: row['extra']), pack_sha256=score['pack_sha256'])


def measure(job):
    entry, ordinary, appearance, include_claims = job
    cv2.setNumThreads(1)
    case = entry['id']
    require(digest(Path(entry['variants']['original']['image'])) == entry['rgb_sha256'], f'Source mismatch for {case}')
    data = reference(entry)
    return dict(id=case, family=entry['family'], layout=entry['layout'], split=entry['split'],
                source_sha256=entry['rgb_sha256'], reference_sha256=entry['reference_sha256'],
                ordinary=audit(ordinary / 'original' / case, entry, data, include_claims),
                appearance=audit(appearance / 'original' / case, entry, data, include_claims))


def total(cases, arm):
    pools = {name: Counter() for name in ('counts', 'classes', 'roi')}
    matrices = {name: defaultdict(Counter) for name in ('directions', 'eligible')}
    rank = []
    for case in cases:
        result = case[arm]
        for name, values in pools.items():
            values.update(result[name])
        for name, matrix in matrices.items():
            for direction, counts in result[name].items():
                matrix[direction].update(counts)
        if result['roi'].get('one_to_one_missing', 0):
            rank.append(dict(id=case['id'], **result['roi']))
    return dict({name: dict(values) for name, values in pools.items()},
                **{name: {k: dict(v) for k, v in matrix.items()} for name, matrix in matrices.items()},
                highest_roi_cases=sorted(rank, key=lambda row: (-row['one_to_one_missing'],
                    -row['one_to_one_missing_with_correct_id'], row['id'])))


def audit_cohort(args):
    ordinary, appearance, manifest = args.ordinary, args.appearance, args.fixtures
    for root in (ordinary, appearance):
        require(manifest.read_bytes() == (root / 'fixtures.json').read_bytes(), f'Different case manifest in {root}')
    entries = [entry for entry in read(manifest)['cases'] if not args.case or entry['id'] in args.case]
    require(entries and (not args.case or len(entries) == len(set(args.case))), 'Unrecognized frame request')
    jobs = [(entry, ordinary, appearance, args.claims) for entry in entries]
    rows = []
    with ProcessPoolExecutor(args.workers) as pool:
        for row in pool.map(measure, jobs):
            rows.append(row)
            print(row['id'], {arm: (row[arm]['counts'].get('aligned_extras', 0), row[arm]['roi'].get('one_to_one_missing', 0))
                              for arm in ('ordinary', 'appearance')}, flush=True)
    status = dict(fixture_sha256=digest(manifest), tested=len(rows), claims_included=args.claims,
                  direction_rule='Extra minus verified visible owner. Front is pure positive along the photographed face outward normal and behind pure negative. Mixed has both normal and tangent displacement.',
                  eligibility_rule='Single majority first-hit own face with projected IoU >= .50. Eligible owner is currently missed and has one verified extra claimant.',
                  aggregate={arm: total(rows, arm) for arm in ('ordinary', 'appearance')}, cases=rows)
    save(args.out, status)
    print(args.out, flush=True)


def report_direction(claim):
    direction = claim['direction']
    if direction not in ('front', 'behind'):
        return direction
    if claim['axis'] == 'y':
        return 'above' if claim['delta'][1] > 0 else 'below'
    return 'wall_' + direction


def compact_panel(receipts):
    cases = [row for receipt in receipts for row in receipt['cases']]
    arms = {}
    for arm in ('ordinary', 'appearance'):
        counts, direction_counts, eligible, typed = Counter(), Counter(), Counter(), Counter()
        for case in cases:
            row = case[arm]
            counts.update(row['counts'])
            if row['registration'] + '_views' not in row['counts']:
                counts[row['registration'] + '_views'] += 1
            require(len(row['claims']) == row['counts'].get('native_verified', 0),
                    f'Compact report requires the claim list from {case["id"]}')
            for claim in row['claims']:
                key = report_direction(claim), distance_bin(claim['owner_distance'])
                direction_counts[key] += 1
                if claim.get('one_to_one_missing'):
                    eligible[key] += 1
                    typed[key] += claim['source_id_matches']
        def matrix(values):
            return {direction: [values[direction, distance] for distance in BINS]
                    for direction in REPORT_DIRECTIONS}

        require(sum(direction_counts.values()) == counts['native_verified']
                and counts['native_verified'] + counts['no_native_verified'] == counts['aligned_extras']
                and counts['aligned_extras'] + counts['unresolved_extras'] == counts['strict_extras'],
                f'Incomplete pooled extra classification for {arm}')
        arms[arm] = dict(
            counts=dict(counts), nearest_any=[counts['distance_' + b] for b in BINS],
            own_face_directions=matrix(direction_counts), one_to_one_missing=matrix(eligible),
            one_to_one_missing_correct_id=matrix(typed))
    return dict(tested=len(cases), arms=arms)


def summarize(args):
    cohorts = {}
    for item in args.receipts:
        name, filename = item.split('=', 1)
        require(name and name not in cohorts, f'Duplicate or empty cohort name in {item}')
        cohorts[name] = read(Path(filename))
    if args.transfer:
        require(set(args.transfer) <= cohorts.keys(), 'Unknown transfer cohort')
    if args.fixed_lighting:
        require(set(args.fixed_lighting) <= cohorts.keys(), 'Unknown fixed-lighting cohort')
    groups = {'all_captures': list(cohorts.values())}
    if args.transfer:
        groups['transfer_captures'] = [cohorts[name] for name in args.transfer]
    if args.fixed_lighting:
        groups['fixed_lighting_captures'] = [cohorts[name] for name in args.fixed_lighting]
    first = next(iter(cohorts.values()))
    results = dict(
        distance_bins=BINS, source_rule=first['eligibility_rule'], direction_rule=first['direction_rule'],
        direction_note='For a horizontal face, pure normal displacement is measured as above or below in world Y.',
        cohorts={name: dict(fixture_sha256=record['fixture_sha256'], **compact_panel([record]))
                 for name, record in cohorts.items()},
        pooled={name: compact_panel(receipts) for name, receipts in groups.items()})
    save(args.out, results)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True)
    audit_parser = commands.add_parser('audit')
    for path in ('fixtures', 'ordinary', 'appearance', 'out'):
        audit_parser.add_argument('--' + path, required=True, type=Path)
    audit_parser.add_argument('--workers', type=int, default=3)
    audit_parser.add_argument('--case', action='append')
    audit_parser.add_argument('--claims', action='store_true')
    audit_parser.set_defaults(run=audit_cohort)
    summary_parser = commands.add_parser('summarize')
    summary_parser.add_argument('--receipts', required=True, nargs='+', metavar='COHORT=FILE')
    summary_parser.add_argument('--transfer', nargs='+')
    summary_parser.add_argument('--fixed-lighting', nargs='+')
    summary_parser.add_argument('--out', type=Path, required=True)
    summary_parser.set_defaults(run=summarize)
    args = parser.parse_args()
    args.run(args)


if __name__ == '__main__':
    main()
