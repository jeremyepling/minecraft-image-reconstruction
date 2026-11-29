
"""Pool exact receipts for the frozen and exploratory handoffs, including family-disjoint subsets."""
from argparse import ArgumentParser
from collections import Counter
from pathlib import Path

import numpy as np

from benchmark.floating_axis_pitch_phase import ARMS,DEV,aggregate,read,save

METHODS=('baseline',*ARMS,'same-verifier','same-rank','same-transport','rank','transport',
         'reference-best-position','reference-best-native')
COMBINED='repeat-combined'


def summary(rows):
    scores={arm:aggregate(rows,arm) for arm in METHODS}
    eligible=[r for r in rows if r['examined']]
    pairs={}
    for key in ('direction','pitch','repeat-pitch','phase',COMBINED,'rank','transport'):
        values=[r['paired'][key] for r in rows if key in r['paired']]
        pairs[key]={k:sum(v[k] for v in values) for k in ('gained','lost','extra_added','extra_removed')}
        pairs[key]['gained_support']=dict(sum((Counter(v['gained_support']) for v in values),Counter()))
    local={}
    for arm in ('baseline','direction','pitch','repeat-pitch','phase',COMBINED):
        entries=[r['native'].get(arm,r['native']['baseline']) for r in eligible]
        local[arm]=dict(examined=len(entries),cells=sum(r['cells'] for r in entries),
                        matches=sum(r['matches'] for r in entries),
                        medians={key:np.median([r[key] for r in entries if r[key]],axis=0).tolist()
                                 for key in ('angle_error_deg_uv','center_phase_error_blocks_uv','pitch_ratio_uv')})
    return dict(ids=[r['id'] for r in rows],scores=scores,paired=pairs,native=local,
                fired={key:sum(key in r['paired'] for r in rows) for key in ARMS})


def main():
    p=ArgumentParser(description=__doc__)
    for k in ('runs','development','transfer','morning','audit','material','out'):
        p.add_argument(k,type=Path)
    a=p.parse_args()
    groups={}
    for group,path in [('development',a.development),('transfer',a.transfer),('morning',a.morning)]:
        groups[group]=read(path/'rows.json.gz')
    material={r['id']:r for r in read(a.material/'material-rows.json.gz')}
    audit={r['id']:r for r in read(a.audit/'audit.json.gz')}
    rows=sum(groups.values(),[])
    metadata={}
    for cohort in {r['cohort'] for r in rows}:
        bank=a.runs/'floating-grid-headroom-round/grid-bank'/('guard-'+cohort)/'appearance'
        metadata.update({c['id']:c['family'] for c in read(bank/'fixtures.json')['cases']})
    for r in rows:
        name=r['id']
        options=['baseline',*ARMS]
        if name in material:
            extra=material[name]
            r['scores']['same-verifier']=audit[name]['resample_score']
            for key in ('rank','transport','same-rank','same-transport'):
                r['scores'][key]=extra['scores'][key]
                r['paired'][key]=extra['paired'][key]
        else:
            for key in ('rank','transport','same-rank','same-transport','same-verifier'):
                r['scores'][key]=r['scores']['baseline']
        best=max(options,key=lambda a:r['scores'][a]['geometry']['strict']['f1'])
        r['scores']['reference-best-position']=r['scores'][best]
        native_choice=max(options,key=lambda a:r['native'][a]['matches']) if r['native'] else 'baseline'
        r['scores']['reference-best-native']=r['scores'][native_choice]
    collated={}
    dev_families={metadata[r['id']] for r in groups['development']}
    regressions=groups['development']+groups['morning']+[r for r in groups['transfer'] if r['id']=='front-080-gabled-hall-full-noon']
    cohorts={'development':groups['development'],'prior-five':regressions}
    for co in ['noon','new-layouts']:
        cohort=[r for r in groups['transfer'] if r['cohort']==co]
        cohorts[co]=cohort
        cohorts[co+'-other-families']=[r for r in cohort if metadata[r['id']] not in dev_families]
    for name,items in cohorts.items():
        collated[name]=summary(items)
    save(a.out,collated)


if __name__=='__main__':
    main()

