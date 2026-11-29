"""Archive paired zero-gap and signed-depth controls with receptor and decoded counts."""
from collections import Counter
from benchmark.expanded_baseline import read, save
from benchmark.floating_depth_chooser import NATIVE
from benchmark.floating_depth_transfer_results import REVIEW
from benchmark.floating_depth_split_transfer import OUT
from benchmark.typed_structures import overlap


def run():
    rows=[]
    for name in ('v1','afternoon','shapes','native','native-extra'):
        rows.extend(read(OUT/(name+'-offsets.json.gz')))
    groups={}
    for cohort in sorted({r['cohort'] for r in rows}):
        sub=[r for r in rows if r['cohort']==cohort]
        record=dict(views=len(sub),nonzero=sum(r['active'] for r in sub),
                    decoded_changed=sum(r.get('decoded_positions_or_ids_changed',False) for r in sub))
        for arm in ('zero','signed'):
            record[arm]={}
            for t in ('geometry','scores'):
                record[arm][t]={m:overlap(*(sum(r[arm][t][m][k] for r in sub)
                                           for k in ('correct','missed','extras'))) for m in ('strict','facade')}
        rec=Counter()
        for r in sub:
            e=r.get('paired',{})
            rec.update(native_gained=e.get('gained',{}).get(NATIVE,0),native_lost=e.get('lost',{}).get(NATIVE,0),
                       gained=sum(e.get('gained',{}).values()),lost=sum(e.get('lost',{}).values()),
                       extras_added=e.get('extra_added',0),extras_removed=e.get('extra_removed',0))
        groups[cohort]=dict(record,paired=dict(rec))
    save(REVIEW/'offsets.json.gz',dict(rows=rows,summary=groups))


if __name__=='__main__':
    run()
