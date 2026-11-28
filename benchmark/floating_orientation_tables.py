"""Package the frozen orientation comparison and a bounded reference-choice ceiling."""
import argparse
from collections import Counter
from fractions import Fraction
from pathlib import Path

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import pooled_typed
from benchmark.typed_structures import pooled_scores


ARMS = ['ordinary', 'hint-only', 'lenient', 'seam', 'bypass', 'winding', 'winding-hint', 'winding-fallback']
COHORTS = ['new-layouts', 'additional-views', 'noon', 'morning', 'afternoon']


def choose(cases, table):
    """Maximize pooled strict F1 exactly over one frozen, decoded arm per frame."""
    ratio = Fraction(0)
    while True:
        winners = []
        for case in cases:
            def utility(arm):
                counts = case['arms'][arm]['score'][table]['strict']
                tp, fn, fp = (counts[k] for k in ('correct', 'missed', 'extras'))
                return 2*tp*ratio.denominator - ratio.numerator*(2*tp+fn+fp)
            winners.append(max(ARMS, key=utility))
        selected = [c['arms'][arm]['score'] for c, arm in zip(cases, winners, strict=True)]
        scores = pooled_typed([s['scores'] for s in selected])
        geometry = pooled_scores([s['geometry'] for s in selected])
        strict = (scores if table == 'scores' else geometry)['strict']
        new = Fraction(2*strict['correct'], 2*strict['correct']+strict['extras']+strict['missed'])
        if new == ratio:
            return dict(choices=dict(Counter(winners)), geometry=geometry, scores=scores,
                        changed_cases={c['id']: a for c, a in zip(cases, winners, strict=True) if a != 'ordinary'})
        ratio = new


def compact(report):
    cases = []
    for case in report['cases']:
        changed = {}
        ordinary = case['arms']['ordinary']
        for arm in ARMS[1:]:
            candidate = case['arms'][arm]
            counts = candidate['counts']
            if not counts['rescued'] and not counts['registered_old_unresolved']:
                continue
            changed[arm] = dict(counts=counts,
                strict=candidate['score']['geometry']['strict'], ids=candidate['score']['scores']['strict'],
                registered=candidate['score']['registration_status'],
                contributors=candidate['trace'].get('writer_owners', {}),
                attribution={tag: candidate['trace'][tag]['categories'] for tag in ('gained', 'lost')
                             if tag in candidate['trace']})
        if changed:
            cases.append(dict(id=case['id'], split=case['split'], family=case['family'], changes=changed,
                baseline=dict(strict=ordinary['score']['geometry']['strict'], ids=ordinary['score']['scores']['strict'],
                              native=ordinary['counts']['native_exported'], registered=ordinary['score']['registration_status'])))
    return dict(frames=report['frames'], fixture_sha256=report['fixture_sha256'], wall_faces=report['wall_faces'],
                summary=report['summary'], strict_perfect_choice=choose(report['cases'], 'geometry'),
                typed_perfect_choice=choose(report['cases'], 'scores'), changed_cases=cases)


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    reports = {}
    for cohort in COHORTS:
        text = [f'# {cohort}', '', 'Every arm reuses the source packet and the ordinary horizontal charts for its grid input. '
                'Strict and facade scores use one geometry-selected translation. Counts are pooled across frames.', '']
        for grid in ('ordinary-grid', 'appearance-grid'):
            directory = args.root / cohort / grid
            receipt = directory / 'orientation-review.json.gz'
            group = compact(read(receipt))
            group['review_sha256'] = digest(receipt)
            reports[cohort+'/'+grid] = group
            rows = group['summary']
            text.extend([f'## {grid}', '',
                f"{group['frames']} views and {group['wall_faces']:,} visible wall faces. "
                f"Ordinary orientation accepted {rows['ordinary']['counts']['original_admitted']:,} of "
                f"{rows['ordinary']['counts']['eligible_walls']:,} supplied nonempty wall charts.", '',
                '| Arm | Placed / missed / extra | Strict / facade placement F1 | Exact IDs | Strict / facade XYZ + ID F1 | Native faces / IDs |',
                '| --- | --- | --- | ---: | --- | --- |'])
            for arm in [*ARMS, 'Perfect strict choice', 'Perfect ID choice']:
                row = rows.get(arm, group['strict_perfect_choice' if arm == 'Perfect strict choice' else 'typed_perfect_choice'])
                geo, ids = row['geometry'], row['scores']
                c = geo['strict']
                native = '–'
                if arm in rows:
                    n = row['counts']
                    native = f"{n['native_exported']:,} / {n['native_typed']:,}"
                text.append(f"| {arm} | {c['correct']:,} / {c['missed']:,} / {c['extras']:,} | "
                    f"{geo['strict']['f1']:.2%} / {geo['facade']['f1']:.2%} | {ids['strict']['correct']:,} | "
                    f"{ids['strict']['f1']:.2%} / {ids['facade']['f1']:.2%} | {native} |")
            text.extend(['', '| Arm | Rescued / remaining rejected | Joined / selected / contributed | Written by rescued charts | '
                'Local packs changed | Previously unresolved now registered | Correct gained / lost | Registered extras added / removed | Unresolved extra charge change |',
                '| --- | --- | --- | ---: | ---: | ---: | --- | --- | ---: |'])
            for arm in ARMS:
                r = rows[arm]['counts']
                text.append(f"| {arm} | {r['rescued']} / {r['rejected']} | {r['rescued_joined']} / "
                    f"{r['rescued_selected']} / {r['rescued_writer_charts']} | {r['rescued_owners']:,} | "
                    f"{r['local_pack_changed']} | {r['registered_old_unresolved']} | {r['recovered']} / {r['lost']} | "
                    f"{r['added_extras']} / {r['removed_extras']} | {r['delta_unresolved_extra_charge']:+} |")
            text.extend(['', 'A selected chart contributes only when the writer credits it with at least one visible cell. '
                'For an unresolved nonempty pack the scorer charges its full size as extras. Resolving it removes that '
                'charge before counting any newly registered extras. Perfect choice uses reference scores to choose one '
                'of the eight complete packs for each image. Each objective maximizes its own pooled strict F1.', ''])
        (args.out / (cohort+'.md')).write_text('\n'.join(text).rstrip()+'\n', encoding='utf-8')
    save(args.out / 'results.json.gz', reports)


if __name__ == '__main__':
    run()
