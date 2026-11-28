"""Produce matched decoded and candidate grid evidence for the independent-grid experiment."""
import argparse
import gzip
import hashlib
import json
from collections import Counter
from pathlib import Path


def read(path):
    raw=path.read_bytes()
    return json.loads(gzip.decompress(raw) if path.suffix=='.gz' else raw)


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def pool(rows,kind,focus):
    counts={key:sum(row[kind][focus][key] for row in rows) for key in ('correct','missed','extras')}
    num=2*counts['correct']
    counts['f1']=num/max(1,num+counts['missed']+counts['extras'])
    return counts


def totals(rows):
    return {kind:{focus:pool(rows,kind,focus) for focus in ('strict','facade')} for kind in ('geometry','scores')}


def load_case(root,name,source):
    folder=root/'original'/name
    record=read(folder/'case.json')
    if record['source_sha256']!=source or digest(folder/'reconstruction.zip')!=record['score']['pack_sha256']:
        raise ValueError(f'Input or export differs at {folder}')
    if digest(folder/'assembly.json')!=record['assembly_sha256']:
        raise ValueError(f'Assembly differs at {folder}')
    ass=read(folder/'assembly.json')
    return dict(score=record['score'],selected=ass['selected'],joins=len(ass['joins']),chart_sha=record['charts_sha256'],
                assembly_sha=record['assembly_sha256'])


def describe(scores,baseline):
    result=totals(scores)
    result['tested']=len(scores)
    result['empty']=sum(s['registration_status']=='empty' for s in scores)
    result['unresolved']=sum(s['registration_status']=='unresolved' for s in scores)
    result['ids']=sum(s['scores']['strict']['correct'] for s in scores)
    result['delta']={k:sum(s['geometry']['strict'][k]-b['geometry']['strict'][k] for s,b in zip(scores,baseline,strict=True)) for k in ('correct','missed','extras')}
    result['delta']['ids']=result['ids']-sum(b['scores']['strict']['correct'] for b in baseline)
    return result


def report(base,arms,output,expected):
    paths={'baseline':base,**{s.split('=',1)[0]:Path(s.split('=',1)[1]) for s in arms}}
    entries={e['id']:e for e in read(base/'fixtures.json')['cases']}
    common=set(entries)
    for p in paths.values():
        common&={f.parent.name for f in p.glob('original/*/case.json')}
    if len(common)!=expected:
        raise ValueError(f'Expected {expected} matched cases but found {len(common)}')
    cases={}
    scores={arm:[] for arm in paths}
    options=Counter()
    for cid in sorted(common):
        entry=entries[cid]
        cases[cid]=dict(source_sha256=entry['rgb_sha256'],family=entry['family'],split=entry['split'],arms={})
        for name,root in paths.items():
            row=load_case(root,cid,entry['rgb_sha256'])
            score=row['score']
            scores[name].append(score)
            cases[cid]['arms'][name]=dict(pack_sha256=score['pack_sha256'],chart_sha=row['chart_sha'],
                    assembly_sha=row['assembly_sha'],joins=row['joins'],selected=row['selected'],status=score['registration_status'],
                    strict=score['geometry']['strict'],facade=score['geometry']['facade'],strict_id=score['scores']['strict'],facade_id=score['scores']['facade'])
            log=root/'original'/cid/'option-overlap.json'
            if not log.exists():
                continue
            for pid,plane in read(log)['planes'].items():
                choices=plane['options']
                inc=next((o for o in choices if o['name']=='incumbent'),{})
                chosen=next((o for o in choices if o['name']==plane['selected']),inc)
                figures={}
                for measure in ('distinct50','distinct80'):
                    oracle=max([o['native'][measure] for o in choices]+[0])
                    old=inc.get('native',{}).get(measure,0)
                    got=chosen.get('native',{}).get(measure,0)
                    for label,value in [('incumbent',old),('chosen',got),('oracle',oracle)]:
                        options[f'{name}/{measure}/{label}']+=value
                    figures[measure]=dict(incumbent=old,chosen=got,oracle=oracle)
                cases[cid]['arms'][name].setdefault('native_grid_options',{})[pid]=dict(choices=len(choices),selected=plane['selected'],**figures)
    # Each view may choose one entire decoded pack. Optimize the same pooled geometry F1 as the scorecard.
    f1=0.
    for _ in range(40):
        winners=[]
        for i in range(len(common)):
            def merit(arm):
                v=scores[arm][i]['geometry']['strict']
                return (2*v['correct']-f1*(2*v['correct']+v['extras']+v['missed']),scores[arm][i]['scores']['strict']['correct'],-v['extras'])
            winners.append(max(paths,key=merit))
        reference=[scores[name][i] for i,name in enumerate(winners)]
        new=totals(reference)['geometry']['strict']['f1']
        if abs(f1-new)<1e-12:
            break
        f1=new
    choice_count=Counter(winners)
    summaries={name:describe(rows,scores['baseline']) for name,rows in scores.items()}
    summaries['reference-only-best-frozen-pack']=describe(reference,scores['baseline'])
    result=dict(fixtures_sha256=digest(base/'fixtures.json'),tested=expected,summary=summaries,
            native_grid_counts_summed_per_source_plane=dict(options),best_pack_choices=dict(choice_count),cases=cases)
    payload=json.dumps(result,separators=(',',':'),allow_nan=False).encode()
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_bytes(gzip.compress(payload,mtime=0) if output.suffix=='.gz' else payload)
    print(json.dumps({k:[v['tested'],v['delta'],v['geometry']['strict']['f1'],v['scores']['strict']['f1']] for k,v in summaries.items()},indent=1))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline',type=Path,required=True)
    parser.add_argument('--arm',nargs='+',required=True,help='label=directory')
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--expected',type=int,required=True)
    args=parser.parse_args()
    report(args.baseline,args.arm,args.out,args.expected)
