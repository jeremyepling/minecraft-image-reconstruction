"""Summarize the frozen close-plane, boundary direction and pack selection receipts."""
import argparse
import gzip
import json
from collections import Counter
from pathlib import Path

import numpy as np


def load(path):
    with (gzip.open(path,'rt') if path.suffix=='.gz' else path.open()) as stream:
        return json.load(stream)


def report_depth(cases):
    result = {}
    for key, group in [('noon',[c for c in cases if c['group']=='noon']),
                       ('other_frozen',[c for c in cases if c['group']!='noon']),
                       ('original_model_cache',[c for c in cases if c['input_set'].startswith('front100')])]:
        result[key] = {'views':len(group)}
        for label, low, high in [('one',1,1),('two_three',2,3),('four_plus',4,1.e10)]:
            pairs = [p for c in group for p in c['pairs'] if low<=abs(p['target'])<=high]
            by_mode = {}
            for mode in ('all','interior','interior_normal'):
                usable = [p for p in pairs if all(p['predictions'][m+'_'+mode] is not None for m in ('v2','da3','oracle'))]
                truth = np.array([p['target'] for p in usable])
                arms = {}
                for model, sampling in [('oracle',mode),('v2',mode),('da3',mode),('da3_same_pairs_all','all')]:
                    m='da3' if model=='da3_same_pairs_all' else model
                    value=np.array([p['predictions'][m+'_'+sampling] for p in usable])
                    ae=abs(value-truth)
                    arms[model] = dict(sign=int((value*truth>0).sum()),exact=int((np.rint(value)==truth).sum()),
                                       median_p90_abs_error=np.quantile(ae,[.5,.9]).tolist())
                by_mode[mode]=dict(usable=len(usable),arms=arms)
            result[key][label]=dict(pairs=len(pairs),sampling=by_mode)
    return result


def report_line(rows, prior, guard):
    rows={r['id']:r for r in rows}
    passed={r['id'] for r in guard['rows'] if r['method']=='native' and r['passed']}
    selected=[r for r in prior['cases'] if r['group']=='front-100-noon']
    result={}
    for arm in ('classical','fallback','guarded'):
        values,per_view=[],{}
        for row in selected:
            errors=row['axes']['LSD']
            if not errors and (arm=='fallback' or arm=='guarded' and row['id'] in passed):
                errors=rows[row['id']]['measurements']['native']['errors']
            if errors:
                values.extend(errors)
                per_view[row['id']]=float(np.quantile(errors,.9))
        result[arm]=dict(views=len(per_view),p90_within_two_deg=sum(v<=2. for v in per_view.values()),
                         faces=len(values),targets=sum(r['direction_targets'] for r in selected),
                         within_two_deg=int((np.array(values)<=2.).sum()), median_p90=np.quantile(values,[.5,.9]).tolist())
    result['rim_all_33']={arm:sum(r['measurements'][arm]['rim_hits'] for r in rows.values()) for arm in ('classical','native')}
    result['rim_all_33']['eligible']=sum(r['rim_targets'] for r in rows.values())
    return result


def report_packs(rows):
    output={}
    for group in ('all',*sorted({r['group'] for r in rows})):
        applied=[r for r in rows if group=='all' or r['group']==group]
        rates={}
        for arm in ('baseline','coplanar','v2','da3','v2_affine','da3_affine','v2_patch_affine','da3_patch_affine','two_model_split_veto'):
            metrics={}
            select=lambda r: arm=='coplanar' or r['gate'].get(arm,False)
            for category in ('geometry','scores'):
                for metric in ('strict','facade'):
                    data=Counter()
                    for row in applied:
                        data.update(row['geometry_only']['coplanar' if select(row) else 'baseline'][category][metric])
                    data['f1']=2*data['correct']/(2*data['correct']+data['missed']+data['extras'])
                    metrics[category+'_'+metric]=dict(data)
            metrics['accepted_views']=sum(bool(r['accepted']) and select(r) for r in applied)
            metrics['paired_vs_main']=dict(sum((Counter(r['paired']) for r in applied if r['accepted'] and select(r)),Counter()))
            rates[arm]=metrics
        output[group]=dict(views=len(applied),arms=rates)
    return output


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('review',type=Path)
    parser.add_argument('prior',type=Path)
    args=parser.parse_args()
    src=args.review
    output=dict(depth=report_depth(load(src/'depth.json.gz')['cases']),
                line=report_line(load(src/'line.json.gz')['cases'],load(args.prior),load(src/'line-guard.json')),
                packs=report_packs(load(src/'confirmation.json.gz')['cases']))
    (src/'summary.json').write_text(json.dumps(output,indent=2))


if __name__=='__main__':
    main()
