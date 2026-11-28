"""Bound selection headroom among the measured lighting options with reference answers."""

import argparse
from collections import Counter
from pathlib import Path

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import pooled_typed
from benchmark.typed_structures import pooled_scores


METHODS = ('baseline', 'keep-compass', 'compass-area-owner')
FULL_FACE = 'same_block_majority_and_full_face_overlap'


def metrics(scores):
    return dict(geometry=pooled_scores([s['geometry'] for s in scores]), scores=pooled_typed([s['scores'] for s in scores]))


def full_face_losses(row):
    if 'native' in row:
        return row['native']['lost']['categories'].get(FULL_FACE, 0)
    if row.get('pack_changed'):
        raise ValueError('Changed packs require a native face audit for this chooser')
    return 0


def cost(row, miss_price):
    s = row['score']['geometry']['strict']
    return miss_price * s['missed'] + s['extras']


def oracle(rows, miss_price, protect):
    selected = Counter()
    results, different = [], []
    for row in rows:
        choices = row['comparison']
        allowed = [k for k in METHODS if not protect or full_face_losses(choices[k]) == 0]
        actual = choices['compass-area-owner']
        choice = min(allowed, key=lambda k: (cost(choices[k], miss_price),
                     -choices[k]['score']['scores']['strict']['correct'], k != 'compass-area-owner'))
        chosen = choices[choice]
        a, b = actual['score']['geometry']['strict'], chosen['score']['geometry']['strict']
        selected[choice] += 1
        results.append(chosen['score'])
        if any(chosen['score'][key] != actual['score'][key] for key in ('geometry', 'scores')):
            different.append(dict(id=row['id'], split=row['split'], chosen=choice,
                                  delta_correct=b['correct'] - a['correct'], delta_extras=b['extras'] - a['extras'],
                                  full_face_losses_avoided=full_face_losses(actual) - full_face_losses(chosen),
                                  cost_saved=cost(actual, miss_price) - cost(chosen, miss_price)))
    return dict(miss_price=miss_price, preserve_all_face_backed_matches=protect, oracle=metrics(results),
                measured_full=metrics([r['comparison']['compass-area-owner']['score'] for r in rows]),
                selected=dict(selected), different_scores=len(different), changes=different)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--review', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    report = read(args.review)
    conditions = {}
    for light, rows in report['cases'].items():
        informative = [row for row in rows if len({tuple(row['comparison'][k]['score']['geometry']['strict'][m]
                       for m in ('correct', 'missed', 'extras')) for k in METHODS}) > 1]
        choice_between_challengers = sum(row['comparison']['keep-compass']['score']['geometry']
                                         != row['comparison']['compass-area-owner']['score']['geometry'] for row in rows)
        splits = Counter(row['split'] for row in informative)
        options = [oracle(rows, weight, protect) for weight in (1, 5, 10) for protect in (False, True)]
        conditions[light] = dict(informative_cases=len(informative), informative_by_split=dict(splits),
                                 different_geometry_between_challengers=choice_between_challengers, results=options)
    save(args.out, dict(review_sha256=digest(args.review), matched_layouts=len(report['layouts']),
                        lighting=conditions, reference_only=True))


if __name__ == '__main__':
    main()
