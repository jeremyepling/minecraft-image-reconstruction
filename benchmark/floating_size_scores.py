"""Verify the source-scale safeguard against ordinary, frozen orientation and area exports."""
import argparse
from collections import Counter
from pathlib import Path

from benchmark.expanded_baseline import digest, read, save
from benchmark.floating_expanded_run import summarize
from benchmark.front100_harmonic_assembly import SIZE_ARM
from benchmark.front100_lighting_grid_scores import checked_result, paired_positions
from benchmark.front100_lighting_grid_transfer import ARMS


def chart_filter(folder):
    charts = read(folder/'charts.json')['charts']
    planes = {p['id'] for p in read(folder/'source-handoff/surfaces.json')['planes']}
    charts_with_plane = [chart for chart in charts if chart['id'].partition('~p')[0] in planes]
    walls = [chart for chart in charts_with_plane if abs(chart['normal_camera'][1]) < .67]
    dense = [chart for chart in walls if len(chart['cells']) >= 192]
    eligible = [chart for chart in dense if chart['confidence'] < .15]
    return dict(all_charts=len(charts), with_named_source_plane=len(charts_with_plane),
                vertical_among_named=len(walls), dense_among_named_vertical=len(dense),
                low_confidence_among_named_vertical_dense=len(eligible))


def report_cohort(base, fitted, size_owner, frame_id=None):
    manifest = base/'fixtures.json'
    roots = {'ordinary': base, **{arm: fitted/'assembly'/arm for arm in ARMS}, SIZE_ARM: size_owner}
    rows = {arm: [] for arm in roots}
    comparisons = {arm: Counter() for arm in roots if arm != SIZE_ARM}
    cases, counts, filter_totals = {}, Counter(), Counter()
    for entry in read(manifest)['cases']:
        cid = entry['id']
        if frame_id and cid != frame_id:
            continue
        folders = {arm: root/'original'/cid for arm, root in roots.items()}
        placements, fingerprints, summaries = {}, {}, {}
        for arm, src in folders.items():
            row = checked_result(src, entry)
            rows[arm].append(row)
            placements[arm] = {tuple(v[:3]): v[3] for v in read(src/'aligned-placements.json.gz')}
            fingerprints[arm] = {name: digest(src/name) for name in
                                 ('charts.json', 'assembly.json', 'oriented-charts.json', 'aligned-placements.json.gz')}
            summaries[arm] = dict(strict=row['score']['geometry']['strict'],
                                  exact_id=row['score']['scores']['strict']['correct'],
                                  selected=read(src/'assembly.json')['selected'], sha256=fingerprints[arm])
        decision = folders[SIZE_ARM]/'size-evidence.json'
        size = read(decision) if decision.exists() else {}
        proposals = read(fitted/'predictions'/f'{cid}.json')['charts']
        filter_counts = chart_filter(folders['ordinary'])
        if filter_counts['low_confidence_among_named_vertical_dense'] != len(proposals):
            raise ValueError(f'Source eligibility and saved predictions disagree on {cid}')
        filter_totals.update(filter_counts)
        counts.update(frames=1, eligible_charts=len(proposals),
                      accepted_charts=sum(v['selected'] is not None for v in proposals.values()),
                      size_checked_frames=int(bool(size)),
                      size_rejected_frames=int(any(not v['accepted'] for v in size.values())))
        equals = {arm: fingerprints[arm] == fingerprints[SIZE_ARM] for arm in comparisons}
        counts.update({f'same_as_{arm}': int(equal) for arm, equal in equals.items()})
        if not (equals[ARMS[0]] or equals[ARMS[1]]):
            raise ValueError(f'Guard yielded an export outside the frozen choices: {cid}')
        deltas = {}
        truth = None
        for arm in comparisons:
            diff = Counter()
            if not equals[arm]:
                if truth is None:
                    truth = {tuple(b['xyz_world']): b['block_id']
                             for b in read(Path(entry['frame'])/'labels.json')['blocks']}
                diff.update(paired_positions(placements[arm], placements[SIZE_ARM], truth))
            for name, label in ((arm, 'old'), (SIZE_ARM, 'new')):
                score = rows[name][-1]['score']
                if score['registration_status'] == 'unresolved':
                    diff[f'unregistered_{label}_extras'] = score['geometry']['strict']['extras']
            comparisons[arm].update(diff)
            deltas[arm] = dict(diff)
        cases[cid] = dict(size=size, source_chart_filter=filter_counts,
                          proposals={key: value['selected'] for key,value in proposals.items()},
                          source_sprites={key:dict(scored=len(v['scores']),
                              best_score=max((s['score'] for s in v['scores'].values()),default=None),
                              best_verified=max((s.get('verified',0) for s in v['scores'].values()),default=None))
                              for key,v in proposals.items()},
                          source_sha256=entry['rgb_sha256'], reference_sha256=entry['reference_sha256'],
                          arms=summaries, guard_equal=equals, guard_minus_other=deltas)
    return dict(manifest_sha256=digest(manifest), counts=counts, source_chart_filter=filter_totals,
                guard_minus_other=comparisons,
                totals={arm:summarize(items) for arm, items in rows.items()}, cases=cases)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--lighting-root', type=Path, required=True)
    p.add_argument('--new-baseline', type=Path, required=True)
    p.add_argument('--paired-baseline', type=Path)
    p.add_argument('--noon-baseline', type=Path)
    p.add_argument('--noon-fitted', type=Path)
    p.add_argument('--size-root', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    args = p.parse_args()
    results = {}
    for light in ('morning','afternoon'):
        results[light] = report_cohort(args.lighting_root/f'{light}-baseline',
            args.lighting_root/'grid'/light/'repeated100', args.size_root/'controls'/light/SIZE_ARM)
    results['portico-development'] = report_cohort(args.lighting_root/'afternoon-baseline',
        args.lighting_root/'grid/afternoon/repeated100', args.size_root/'portico'/SIZE_ARM,
        'front-075-portico-full-afternoon')
    new = args.size_root/'new-layouts/repeated100'
    results['new-layouts'] = report_cohort(args.new_baseline, new, new/'assembly'/SIZE_ARM)
    if bool(args.noon_baseline) != bool(args.noon_fitted):
        p.error('Provide both noon replay inputs')
    if args.noon_baseline:
        results['noon'] = report_cohort(args.noon_baseline, args.noon_fitted,
                                        args.size_root/'controls/noon'/SIZE_ARM)
    if args.paired_baseline:
        paired = args.size_root/'paired-views/repeated100'
        results['paired-views'] = report_cohort(args.paired_baseline, paired, paired/'assembly'/SIZE_ARM)
    save(args.out, results)
