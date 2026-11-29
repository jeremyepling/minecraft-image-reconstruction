"""Package the full guard's per-view evidence and paired sensitivity checks."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from pathlib import Path

from benchmark.expanded_baseline import read, save
from benchmark.floating_independent_depth_placement import GUARD_ARMS, GUARDS, summarize_guard


DIAGNOSTIC_FAMILIES = {
    'gabled-hall', 'gatehouse', 'portico', 'sawtooth', 'skybridge',
}
EXTRA_COSTS = (.25, .5, 1., 2., 4.)


def replay_parity(row, previous):
    for field in ('id', 'baseline', 'source', 'charts', 'assembly', 'checks', 'decisions'):
        assert row[field] == previous[field], (row['id'], field)
    for arm, before in previous['arms'].items():
        now = row['arms'][arm]
        result = ('accepted', 'paired', 'native', 'origins', 'native_offset_votes', 'gains_by_chart',
                  'extras', 'gained', 'lost', 'removed_extras', 'exact_id_gained', 'exact_id_lost',
                  'registration_changed')
        for field in result:
            assert now.get(field) == before.get(field), (row['id'], arm, field)
        # ZIP timestamps vary across writes. The decoded companion evidence and scores must agree.
        def result_only(candidate):
            return {k: v for k, v in candidate['score'].items() if k != 'pack_sha256'}

        assert result_only(now) == result_only(before), (row['id'], arm, 'score')


def extras_support(extras):
    out = {}
    grouped = defaultdict(list)
    for extra in extras:
        grouped[extra['chart']].append(extra)
    for chart, cells in grouped.items():
        verified = [c for c in cells if c['dominant_block'] and c['dominant_pixels'] > .5 * c['pixels']
                    and c['face_iou'] >= .5]
        offsets = Counter(tuple(b - a for a, b in zip(c['position'], c['dominant_block'], strict=True))
                          for c in verified)
        planes = Counter(tuple(c['dominant_plane']) for c in cells if c['dominant_plane'])
        out[chart] = dict(extras=len(cells), fallback=sum(c['fallback'] for c in cells),
                          majority_background=sum(c['background'] > .5 * c['pixels'] for c in cells),
                          foreground_pixels=sum(c['pixels'] - c['background'] for c in cells),
                          background_pixels=sum(c['background'] for c in cells),
                          majority_full_face_other_block=len(verified), native_plane_counts=planes.most_common(),
                          native_offset_world_votes=offsets.most_common(3))
    return out


def subset(rows):
    summary = summarize_guard(rows)
    for arm in GUARD_ARMS:
        score = summary[arm]
        a = score['geometry']['strict']
        b = summary['baseline']['geometry']['strict']
        correct, extras = a['correct'] - b['correct'], a['extras'] - b['extras']
        score['net_correct_after_extra_cost'] = {str(penalty): correct - penalty * extras for penalty in EXTRA_COSTS}
        score['registration_shifts'] = sum(row['arms'][arm].get('registration_changed', False) for row in rows)
    return summary


def top_differences(rows):
    rankings = {}
    for arm in GUARD_ARMS:
        affected = []
        for row in rows:
            candidate = row['arms'][arm]
            if not candidate['accepted']:
                continue
            delta = candidate['score']['geometry']['strict']['f1'] - row['baseline']['geometry']['strict']['f1']
            affected.append(dict(id=row['id'], cohort=row['cohort'], delta=delta, paired=candidate['paired'],
                                 native=candidate['native'], diagnoses=extras_support(candidate['extras'])))
        affected.sort(key=lambda result: result['delta'])
        rankings[arm] = dict(worst=affected[:6], best=affected[:-7:-1])
    return rankings


def package(root, output, earlier):
    by_cohort = {}
    for label, expected in GUARDS.items():
        files = sorted((root / label).glob('*/receipt.json'))
        assert len(files) == expected, label
        rows = [dict(read(path), cohort=label) for path in files]
        by_cohort[label] = rows
        for row in rows:
            for prior_root in earlier:
                replay_parity(row, read(prior_root / label / row['id'] / 'receipt.json'))
    all_rows = [row for group in by_cohort.values() for row in group]
    diagnostic = [row for row in all_rows if row['family'] in DIAGNOSTIC_FAMILIES]
    other_front = [row for label in ('noon', 'morning-full', 'afternoon-full') for row in by_cohort[label]
                   if row['family'] not in DIAGNOSTIC_FAMILIES]
    transfer = by_cohort['new-layouts'] + by_cohort['additional-views']
    by_family = {name: subset([row for row in all_rows if row['family'] == name])
                 for name in sorted({row['family'] for row in all_rows})}
    summary = {name: subset(rows) for name, rows in by_cohort.items()}
    summary.update(all=subset(all_rows), diagnostic_families=subset(diagnostic), other_front_families=subset(other_front),
                   new_layout_and_additional_views=subset(transfer))
    replayed = read(root / 'guard.json')
    for name, group in replayed.items():
        for arm in ('baseline', *GUARD_ARMS):
            assert all(summary[name][arm][key] == value for key, value in group[arm].items()), (name, arm)
    rankings = top_differences(all_rows)
    save(output, dict(integration_revision='2dfdc52', frozen_rule_revision='695a9b7', cohort_scores=summary,
                      family_scores=by_family, rankings=rankings, cases=all_rows))


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('run', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--prior', action='append', type=Path, default=[])
    args = parser.parse_args()
    package(args.run, args.output, args.prior)
