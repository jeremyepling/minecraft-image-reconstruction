"""Measure option headroom and cross-fit a small source-only wall-grid ranker."""

import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path

import numpy as np

from benchmark.expanded_baseline import read, save
from benchmark.expanded_scores import pooled_typed
from benchmark.floating_candidate_bank import FEATURES
from benchmark.typed_structures import pooled_scores


NATIVE = 'same_block_majority_and_full_face_overlap'
FOLDS = 4
STUMPS = 24
LEARNING_RATE = .15


def utility(row, option, extra_cost):
    before = row['baseline']['geometry']['strict']
    after = option['score']['geometry']['strict']
    votes = option['paired']
    native = votes['gain_native'].get(NATIVE,0) - votes['loss_native'].get(NATIVE,0)
    return native - extra_cost*(after['extras']-before['extras'])


def eligible_features(option):
    f = option['features']
    return bool(f['orientation_resolved'] and f['anchor_cell_fraction'] >= .75 and f['join_delta'] >= 0)


def heuristic(option):
    f = option['features']
    if not eligible_features(option) or not f['kept_chart']:
        return 0.
    if f['atlas_coverage_delta'] < .025:
        return 0.
    return (f['atlas_coverage_delta'] + .5*f['same_sprite_pairs_delta'] + .1*f['edge_delta']
            - .04*abs(f['density_log_ratio']))


def best(row, rank, *, minimum=0.):
    options = row['options']
    if not options:
        return None
    selected = max(options,key=rank)
    return selected if rank(selected) > minimum else None


def train(rows):
    inputs, targets, weights = [], [], []
    for row in rows:
        options = [p for p in row['options'] if eligible_features(p)]
        for option in options:
            inputs.append([option['features'][f] for f in FEATURES])
            targets.append(np.clip(utility(row,option,1.)/max(20,row['baseline']['exported']), -2., 2.))
            weights.append(1./len(options))
    if not inputs:
        return []
    x, truth, w = np.array(inputs), np.array(targets), np.array(weights)
    predicted = np.zeros(len(x))
    tests = []
    for feature in range(x.shape[1]):
        thresholds = np.unique(np.quantile(x[:,feature], np.linspace(.10,.90,17)))
        for boundary in thresholds:
            left = x[:,feature] <= boundary
            if left.sum() >= 8 and (~left).sum() >= 8:
                tests.append((feature,float(boundary),left))
    model = []
    for _ in range(STUMPS):
        residual = truth - predicted
        best_test = None
        best_error = float((w*residual**2).sum())
        for feature, boundary, left in tests:
            a = float(np.average(residual[left],weights=w[left]))
            b = float(np.average(residual[~left],weights=w[~left]))
            correction = LEARNING_RATE*np.where(left,a,b)
            error = float((w*(residual-correction)**2).sum())
            if error < best_error:
                best_error = error
                best_test = feature,boundary,LEARNING_RATE*a,LEARNING_RATE*b,correction
        if best_test is None:
            break
        feature,boundary,a,b,delta = best_test
        model.append([FEATURES[feature],boundary,a,b])
        predicted += delta
    return model


def predict(model, option):
    if not eligible_features(option):
        return 0.
    return sum(a if option['features'][feature] <= boundary else b
               for feature,boundary,a,b in model)


def folds(rows):
    families = sorted({r['family'] for r in rows},key=lambda f:sha256(f.encode()).digest())
    return {family:index%FOLDS for index,family in enumerate(families)}


def evaluate(rows):
    assignment = folds(rows)
    models = {}
    for fold in range(FOLDS):
        prepared = [row for row in rows if assignment[row['family']] != fold]
        testing = [family for family,split in assignment.items() if split==fold]
        models[fold] = dict(held_out_families=testing, stumps=train(prepared))
    predictions = []
    for row in rows:
        base = row['baseline']['geometry']['strict']
        rank_oracle = lambda p: utility(row,p,1.)
        native = best(row,rank_oracle)
        printed = best(row,lambda p:p['score']['geometry']['strict']['f1']-base['f1'])
        control = best(row,heuristic)
        trained = best(row,lambda p:predict(models[assignment[row['family']]]['stumps'],p),minimum=.03)
        predictions.append(dict(id=row['id'],family=row['family'],cohort=row['cohort'],baseline=row['baseline'],
                                shape=dict(native_oracle=native,placement_oracle=printed,
                                           source_rule=control,boosted_stumps=trained)))
    return predictions, models


def transfer(rows, models):
    predictions = []
    for row in rows:
        stored = next((m['stumps'] for m in models.values() if row['family'] in m['held_out_families']), None)
        if stored is None:
            raise ValueError(f"Unexpected transfer family: {row['family']}")
        baseline = row['baseline']['geometry']['strict']
        selections = dict(native_oracle=best(row,lambda p:utility(row,p,1.)),
                          placement_oracle=best(row,lambda p:p['score']['geometry']['strict']['f1']-baseline['f1']),
                          source_rule=best(row,heuristic),
                          boosted_stumps=best(row,lambda p:predict(stored,p),minimum=.03))
        predictions.append(dict(id=row['id'],family=row['family'],cohort=row['cohort'],
                                baseline=row['baseline'],shape=selections))
    return predictions


def summary(rows, arm):
    chosen = [row['shape'].get(arm) for row in rows]
    scores = [pick['score'] if pick else row['baseline'] for row,pick in zip(rows,chosen,strict=True)]
    paired = Counter()
    for option in chosen:
        if option:
            evidence = option['paired']
            paired.update(gained=evidence['gained'],lost=evidence['lost'],
                          native_gained=evidence['gain_native'].get(NATIVE,0),
                          native_lost=evidence['loss_native'].get(NATIVE,0))
    return dict(tested=len(rows),changed=sum(bool(p) for p in chosen),
                families=len({row['family'] for row,p in zip(rows,chosen,strict=True) if p}),
                geometry=pooled_scores([row['geometry'] for row in scores]),
                material=pooled_typed([row['scores'] for row in scores]),
                paired=dict(paired))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('bank',type=Path)
    parser.add_argument('out',type=Path)
    parser.add_argument('--transfer',type=Path)
    args=parser.parse_args()
    bank=read(args.bank)
    rows=bank['rows']
    if len(rows)!=123:
        raise ValueError(f'The frozen comparison should contain 123 views, got {len(rows)}.')
    if tuple(bank['features'])!=FEATURES:
        raise ValueError('Feature schema differs from the frozen candidate bank.')
    rankings,model=evaluate(rows)
    grouping={'all':rankings, **{key:[row for row in rankings if row['cohort']==key]
                                for key in ('noon','new-layouts')}}
    if args.transfer:
        new = read(args.transfer)
        if new['revision']!=bank['revision'] or tuple(new['features'])!=FEATURES:
            raise ValueError('Transfer bank does not match training provenance.')
        grouping['additional-views'] = transfer(new['rows'], model)
    results={}
    for group,subset in grouping.items():
        arms=('baseline','source_rule','boosted_stumps','native_oracle','placement_oracle')
        results[group]={arm:summary(subset,arm) for arm in arms}
    sensitivity={}
    for penalty in (.5,1.,2.):
        ceiling=[best(row,lambda p:utility(row,p,penalty)) for row in rows]
        selected=[(r,p) for r,p in zip(rows,ceiling,strict=True) if p]
        gains=sum(utility(row,p,penalty) for row,p in selected)
        sensitivity[penalty]=dict(changed=len(selected),native_utility=float(gains))
    save(args.out,dict(revision=bank['revision'],options=sum(len(row['options']) for row in rows),
                       models=model,results=results,rankings=rankings,sensitivity=sensitivity,
                       transfer_rankings=grouping.get('additional-views',[])))


if __name__ == '__main__':
    main()
