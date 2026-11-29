"""Abstain when a ruler correction detaches its chart from a retained old component."""
from argparse import ArgumentParser
from pathlib import Path

from benchmark.floating_axis_pitch_phase import aggregate,digest,read,save


def evaluate(runs,folder):
    rows=read(folder/'rows.json.gz')
    vetoed=[]
    for row in rows:
        row['scores']['retain-joined']=row['scores']['repeat-combined']
        if 'repeat-combined' not in row['paired']:
            continue
        name=row['id']
        cid=row['examined'][0]
        cohort=row['cohort']
        bank=runs/'floating-grid-headroom-round/grid-bank'/('guard-'+cohort)/'appearance/original'/name
        baseline=read(bank/'assembly.json')
        candidates=[p for p in (folder/name).iterdir() if p.is_dir() and
                    digest(p/'reconstruction.zip')==row['scores']['repeat-combined']['pack_sha256']]
        trial=read(candidates[0]/'assembly.json')
        # A retained neighbor matters only if an old photographed connection used this chart.
        neighbors={other for edge in baseline['joins'] if cid in edge['chart_ids']
                   for other in edge['chart_ids'] if other!=cid}
        lost=cid in baseline['selected'] and cid not in trial['selected']
        old_neighbor_retained=bool(neighbors&set(baseline['selected'])&set(trial['selected']))
        if lost and old_neighbor_retained and not any(cid in j['chart_ids'] for j in trial['joins']):
            row['scores']['retain-joined']=row['scores']['baseline']
            vetoed.append(name)
    scores={}
    for group in sorted({r['cohort'] for r in rows}):
        selected=[r for r in rows if r['cohort']==group]
        scores[group]={k:aggregate(selected,k) for k in ['baseline','repeat-combined','retain-joined']}
    return dict(vetoed=vetoed,scores=scores,ids=[r['id'] for r in rows])


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument('runs',type=Path)
    p.add_argument('out',type=Path)
    p.add_argument('rounds',nargs='+',type=Path)
    a=p.parse_args()
    save(a.out,{k.name:evaluate(a.runs.resolve(),k.resolve()) for k in a.rounds})


if __name__=='__main__':
    main()

