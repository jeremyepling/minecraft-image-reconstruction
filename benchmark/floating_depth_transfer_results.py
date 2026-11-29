"""Score the predeclared chooser learning curve on the original family-separated splits."""
from collections import Counter
from hashlib import sha256
from pathlib import Path

from benchmark.expanded_baseline import read, save, digest
from benchmark.floating_depth_split_transfer import OUT, ARMS
from benchmark.floating_depth_chooser import best, train, predict, utility, eligible_features, NATIVE
from benchmark.typed_structures import overlap

REVIEW = Path(__file__).resolve().parent/'reviews/floating-depth-split-transfer'
REVIEWED = {'twinspire1','cloister1','cloister2','cloister3','arcbridge3'}
CURVE = (10,25,50,100)
PENALTIES = (.5,1.,2.)


def pool(rows, name):
    scores=[]
    outcomes=Counter()
    families=set()
    changed=[]
    for row in rows:
        arm=row['picks'][name]
        options={o['name']:o for o in row['options']}
        score=row['baseline'] if arm=='baseline' else row['arms'][arm]
        scores.append(score)
        if arm in options:
            option=options[arm]
            families.add(row['family'])
            changed.append(row['id'])
            paired=option['paired']
            outcomes.update(gained=paired['gained'],lost=paired['lost'],native_gained=paired['gain_native'].get(NATIVE,0),
                            native_lost=paired['loss_native'].get(NATIVE,0),extra_added=paired['added'],extra_removed=paired['removed'])
    totals={}
    for typ in ('geometry','scores'):
        totals[typ]={}
        for mode in ('strict','facade'):
            totals[typ][mode]=overlap(*(sum(s[typ][mode][k] for s in scores) for k in ('correct','missed','extras')))
    return dict(**totals,paired=dict(outcomes),changed_views=changed,changed_families=sorted(families))


def choose(row, options, rank, margin=0.):
    result=best(dict(row,options=options),rank,minimum=margin)
    return result['name'] if result else 'baseline'


def run():
    rows=[r for b in ('v1','afternoon','shapes','native','native-extra') for r in read(OUT/(b+'-bank.json.gz'))]
    assert len(rows)==len({r['id'] for r in rows})==207
    assert len({r['layout'] for r in rows})==145
    for row in rows:
        assert row['verification']['decoded_identical']
        assert row['source']['source_sha256']==row['baseline']['source_sha256']
        for option in row['options']:
            paired=option['paired']
            original=row['baseline']['geometry']['strict']
            scored=option['score']['geometry']['strict']
            assert scored['correct']-original['correct']==paired['gained']-paired['lost']
            assert scored['extras']-original['extras']==paired['added']-paired['removed']
            assert option['score']['input_chart_sha256']==row['source']['charts_sha256']
    eligible=[r for r in rows if r['split']=='train' and r['options']]
    families={r['family'] for r in eligible}
    assert not families & {r['family'] for r in rows if r['split']!='train'}
    layouts=sorted({r['layout'] for r in eligible},key=lambda l:sha256(l.encode()).digest())
    models={}
    for limit in CURVE:
        selected=layouts[:limit]
        training=[r for r in eligible if r['layout'] in selected]
        options=[o for r in training for o in r['options']]
        models[limit]=dict(layouts=selected,options=len(options),eligible_options=sum(eligible_features(o) for o in options),
                           model=train(training))
    for row in rows:
        options=row['options']
        keep=[o for o in options if o['neighbors_preserved']]
        row['picks']=dict(baseline='baseline',guard=row['guard'],**{a:a for a in ARMS[1:]})
        row['picks']['preserving_guard']=next((o['name'] for o in keep if o['name']==row['guard']),'baseline')
        for n,model in models.items():
            row['picks']['chooser_'+str(n)]=choose(row,keep,lambda o:predict(model['model'],o),.03)
        for cost in PENALTIES:
            row['picks']['oracle_'+str(cost)]=choose(row,options,lambda o:utility(row,o,cost))
        row['picks']['preserving_oracle']=choose(row,keep,lambda o:utility(row,o,1.))
    split_groups={'v1-one-per-layout':[r for r in rows if r['cohort']=='new-layouts'],
                  'v1-extra-angles':[r for r in rows if r['cohort']=='additional-views'],
                  'v1-unreviewed-layouts':[r for r in rows if r['cohort'] in ('additional-views','new-layouts')
                                           and r['layout'] not in REVIEWED],
                  'v1-original-validation-test':[r for r in rows if r['cohort'] in ('additional-views','new-layouts')
                                                  and r['split']!='train'],
                  'afternoon-all':[r for r in rows if r['cohort']=='afternoon-full'],
                  'afternoon-original-validation-test':[r for r in rows if r['cohort']=='afternoon-full' and r['split']!='train'],
                  'external-shapes':[r for r in rows if r['cohort']=='shapes'],
                  'native-sealed':[r for r in rows if r['cohort']=='native'],
                  'native-unscreened-by-camera':[r for r in rows if r['cohort']=='native-extra']}
    groups={}
    for key,subset in split_groups.items():
        st=Counter()
        for r in subset:
            st.update({k:int(v) for k,v in r['stage'].items() if k!='status'})
            st['export_'+r['stage']['status']]+=1
            st['disagreements']+=bool(r['options'])
            st['preserving_disagreements']+=any(o['neighbors_preserved'] for o in r['options'])
        groups[key]=dict(views=len(subset),layouts=len({r['layout'] for r in subset}),families=sorted({r['family'] for r in subset}),
                         disagreeing_layouts=len({r['layout'] for r in subset if r['options']}),stage=dict(st),
                         arms={a:pool(subset,a) for a in subset[0]['picks']})
    REVIEW.mkdir(parents=True,exist_ok=True)
    save(REVIEW/'rows.json.gz',rows)
    save(REVIEW/'models.json.gz',models)
    field_sets=('da3','afternoon-da3','shapes-da3','native-da3','native-extra-da3')
    save(REVIEW/'fields.json.gz',{s:read(OUT/s/'manifest.json') for s in field_sets})
    save(REVIEW/'summary.json',groups)
    save(REVIEW/'provenance.json',dict(
        baseline='d39193754bcb62aa05bc4efe0e47c7e6a14d487c',proposal='123e1e2',
        scorer={name:digest(Path(__file__).parent/name) for name in ('floating_expanded_run.py','relative_face_scoring.py',
            'expanded_scores.py','front100_grid_match_provenance.py','mask_blocks.py')},
        fields={s:digest(OUT/s/'manifest.json') for s in ('da3','afternoon-da3','shapes-da3','native-da3','native-extra-da3')},
        source_bank={s:digest(OUT/(s+'-bank.json.gz')) for s in ('v1','afternoon','shapes','native','native-extra')},
        reviewed_layouts=sorted(REVIEWED),train_layouts=layouts,train_families=sorted(families)))


if __name__=='__main__':
    run()
