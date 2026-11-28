"""Measure source grid availability separately from source selection, before relative assembly."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path

import numpy as np
from PIL import Image
from benchmark.expanded_baseline import digest, read, save
from benchmark.floating_package_rechecks import native_mask
from benchmark.front100_single_plane_fit import supported_cells
from benchmark.independent_grid_replay import native_counts
from engine.floating_sky import sky_support
from engine.geometry import project, UNIT


def encoded(ids):
    return sum(1<<int(i) for i in ids)


def run(job):
    entry,base,banks,fused,out=job
    cid=entry['id']
    folder=base/'original'/cid
    frame=Path(entry['frame'])
    for k,v in entry['reference_sha256'].items():
        if digest(frame/k)!=v:
            raise ValueError(f'Unverified reference for {cid}')
    source=Path(entry['variants']['original']['image'])
    if digest(source)!=entry['rgb_sha256']:
        raise ValueError(f'Unverified source for {cid}')
    rgb=Image.open(source).convert('RGB')
    sky=sky_support(rgb)
    labels=read(frame/'labels.json')
    with np.load(frame/'labels.npz') as record:
        ids=record['face_id']
    areas=np.bincount(ids.ravel())
    wall=np.zeros(len(areas),bool)
    for f in labels['faces']:
        if f['normal_world'][1]==0:
            wall[f['id']]=True
    bank={}
    for root in banks:
        receipt=read(root/'original'/cid/'prediction-options.json')
        if receipt['source_sha256']!=entry['rgb_sha256']:
            raise ValueError(f'Cross-image prediction on {cid}')
        for pid,d in receipt['planes'].items():
            options=bank.setdefault(pid,{})
            for op in d['options']:
                options[op['name']]=op['H']
    controls=read(fused/'original'/cid/'fusion.json')['changed']
    charts={c['id']:c for c in read(fused/'original'/cid/'charts.json')['charts']}
    planes={p['id']:p for p in read(folder/'source-handoff/surfaces.json')['planes']}
    eligible_union=0
    per_plane={}
    covered={q:[] for q in (.5,.8)}
    incumbents={q:0 for q in covered}
    selected={q:0 for q in covered}
    for pid in sorted(bank.keys()|controls.keys()):
        mask=native_mask(planes[pid],rgb.size)&~sky
        counts=np.bincount(ids[mask],minlength=len(areas))
        eligible=set(np.flatnonzero(wall&(counts>=.5*areas)&(areas>0)).tolist())
        eligible_union|=encoded(eligible)
        points=np.column_stack(np.nonzero(mask)[::-1])[::5]+.5
        options=bank.get(pid,{})
        active=controls.get(pid,{}).get('name','incumbent')
        if pid in controls and pid in charts:
            options[active]=charts[pid]['H']
        options['abstain']=None
        grids={q:[] for q in covered}
        hits={}
        for name,h in options.items():
            bins=supported_cells(np.array(h),points,mask,max_cells=6000) if h is not None else []
            sets=(native_counts(project(np.array(h),bins[:,None,:]+UNIT),ids,areas,with_faces=True)
                  if len(bins) else {q:set() for q in covered})
            hits[name]={}
            for q,s in sets.items():
                use=encoded(s&eligible)
                grids[q].append(use)
                hits[name][str(q)]=use.bit_count()
                if name=='incumbent':
                    incumbents[q]|=use
                if name==active:
                    selected[q]|=use
        for q in covered:
            sets=sorted(set(grids[q]),key=int.bit_count,reverse=True)
            maximal=[]
            for s in sets:
                if all(s&v!=s for v in maximal):
                    maximal.append(s)
            covered[q].append(maximal)
        per_plane[pid]=dict(eligible_faces=len(eligible),selected=active,options=hits)
    output={}
    for q,choices in covered.items():
        union=0
        for group in choices:
            for bitset in group:
                union|=bitset
        best=0
        for sample in product(*choices):
            joined=0
            for item in sample:
                joined|=item
            best=max(best,joined.bit_count())
        output[str(q)]=dict(incumbent=incumbents[q].bit_count(),chosen=selected[q].bit_count(),
                  oracle_one_per_plane=best,any_option_union=union.bit_count(),
                  reachable_but_unselected=best-selected[q].bit_count(),
                  no_compatible_option=eligible_union.bit_count()-best,
                  missing_from_union=eligible_union.bit_count()-union.bit_count())
    save(out/(cid+'.json'),dict(id=cid,source_sha256=entry['rgb_sha256'],visible_wall_faces=int(wall.sum()),
         eligible_mask_wall_faces=eligible_union.bit_count(),coverage=output,planes=per_plane))
    print(cid,output['0.8'],flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--baseline',required=True,type=Path)
    p.add_argument('--banks',required=True,type=Path,nargs='+')
    p.add_argument('--fused',required=True,type=Path)
    p.add_argument('--out',required=True,type=Path)
    p.add_argument('--cases',nargs='+',required=True)
    p.add_argument('--workers',type=int,default=3)
    a=p.parse_args()
    jobs=[(e,a.baseline,a.banks,a.fused,a.out) for e in read(a.baseline/'fixtures.json')['cases'] if a.cases==['all'] or e['id'] in a.cases]
    with ProcessPoolExecutor(a.workers) as pool:
        list(pool.map(run,jobs))
