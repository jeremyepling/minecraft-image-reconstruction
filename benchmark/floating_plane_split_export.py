"""Replay visible receiver partitions through the current chart assembler and pack scorer."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from contextlib import nullcontext
from pathlib import Path
from unittest.mock import patch
import numpy as np
import cv2
from PIL import Image
from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference
from benchmark.floating_expanded_run import score_export
from benchmark.floating_selective_replay import assemble_arm, v1
from benchmark.floating_plane_split_proposals import OUT, cases, source_inputs, da3
from benchmark.relative_face_assembly import axis_vector
from engine.geometry import project

def assign(chart,labels):
    h=np.asarray(chart['H'])
    uv=np.asarray([[c['u'],c['v']] for c in chart['cells']])
    samples=np.stack(np.meshgrid([.2,.5,.8],[.2,.5,.8]),axis=-1).reshape(9,2)
    pix=np.floor(project(h,uv[:,None]+samples)).astype(int)
    valid=((pix>=0)&(pix<np.array(labels.shape[::-1]))).all(-1)
    xy=pix.clip(0,np.array(labels.shape[::-1])-1)
    sampled=np.where(valid,labels[xy[...,1],xy[...,0]],0)
    group=np.asarray([np.bincount(row).argmax() for row in sampled])
    return group

def split(packet,chart,labels,group):
    charts=[]
    members={}
    kept={}
    for label in np.unique(group):
        if label==0:
            continue
        cells=[c for c,g in zip(chart['cells'],group) if g==label]
        cid=chart['id']+'~p'+str(label)
        child=dict(chart,id=cid,cells=cells)
        if 'export_uv' in chart:
            allowed={tuple(uv) for uv in chart['export_uv']}
            child['export_uv']=[[c['u'],c['v']] for c in cells if (c['u'],c['v']) in allowed]
        charts.append(child)
        members[cid]=chart['id']
        kept[cid]=int(label)
    copy=[c for c in packet['charts'] if c['id']!=chart['id']]
    return dict(packet,charts=copy+charts),members,kept

def connect(kept,planes,mode):
    solver=v1.horizontal.solver
    ordinary=solver.propose_joins
    def add(charts,*args,**kwargs):
        edges,vetoes=ordinary(charts,*args,**kwargs)
        siblings=[(i,c) for i,c in enumerate(charts) if c['id'] in kept]
        if not siblings:
            return edges,vetoes
        i,a=max(siblings,key=lambda item:len(item[1]['cells']))
        k=planes[str(kept[a['id']])]
        for j,b in siblings:
            other=planes[str(kept[b['id']])]
            if i==j or k[:2]!=other[:2] or a['axes']!=b['axes'] or a['normal_axis']!=b['normal_axis']:
                continue
            gap=(other[2]-k[2])*k[1] if mode!='zero' else 0
            shift=(int(gap)*axis_vector(a['normal_axis'])).tolist()
            edges.append(dict(i=i,j=j,kind={'depth':'reference depth','zero':'fixed zero depth','source depth':'DA3 depth'}[mode],
                              edges=0,error=0.,image_edges=[],shift=shift))
        return edges,vetoes
    return patch.object(solver,'propose_joins',add)

def run(job):
    group,entry,arm=job
    cv2.setNumThreads(1)
    out=OUT/entry['id']
    target=out/arm
    if (target/'score.json').exists():
        return read(target/'score.json')
    target.mkdir(exist_ok=True)
    image,path,surf,packet,planes=source_inputs(group,entry)
    proof=read(out/'source.json')
    assert proof['charts_sha256']==digest(path)
    rgb=np.array(Image.open(image).convert('RGB'))
    marks={}
    keys={}
    accepted=None
    modified=False
    source_levels=None
    if arm!='baseline' and proof['chart_id']:
        name=arm.split('-')[0]
        with np.load(out/(name+'.npz')) as fields:
            labels=fields['labels']
        chart=next(c for c in packet['charts'] if c['id']==proof['chart_id'])
        if np.unique(labels[labels>0]).size>1:
            ids=assign(chart,labels)
            packet,marks,keys=split(packet,chart,labels,ids)
            counts={str(g):int(n) for g,n in zip(*np.unique(ids,return_counts=True))}
            accepted=dict(parent=chart['id'],groups=counts)
            if arm.endswith('-refit'):
                from benchmark.floating_plane_grid_refit import refit
                packet,accepted['refit']=refit(packet,planes,rgb,labels,chart,keys)
            modified=True
            if arm.endswith('-signed'):
                from benchmark.floating_plane_source_offsets import source_offsets
                levels,accepted['offsets']=source_offsets(labels,chart,{int(k):n for k,n in counts.items() if k!='0'},da3(entry)[0])
                if levels is None:
                    _,_,_,packet,_=source_inputs(group,entry)
                    marks,keys,modified={},{},False
                else:
                    source_levels={str(k):(0,1,v) for k,v in levels.items()}
    save(target/'option.json.gz',dict(source_sha256=entry['rgb_sha256'],charts=packet['charts'],members=marks,
                                      cell_assignments=accepted))
    if not modified and arm!='baseline' and (out/'baseline/score.json').is_file():
        base=read(out/'baseline/score.json')
        row=dict(base,arm=arm,modified=False,choice='baseline')
        save(target/'score.json',row)
        return row
    override=nullcontext()
    lift_trace={}
    if arm.endswith('-lift') and keys:
        from benchmark.floating_plane_refit_joins import check
        prior=read(out/(arm.split('-')[0]+'-refit')/'option.json.gz')
        assert prior['source_sha256']==entry['rgb_sha256'] and prior['members']==marks
        packet=dict(packet,charts=prior['charts'])
        save(target/'option.json.gz',prior)
        override=check(labels,keys,da3(entry)[0],lift_trace)
    if arm in ('exact-depth','exact-zero') and keys:
        ref=read(out/'reference.json')
        override=connect(keys,ref['planes'],arm.split('-')[1])
    if source_levels is not None:
        override=connect(keys,source_levels,'source depth')
    with override:
        record=assemble_arm(packet,planes,rgb,marks,2.5,target/'export',save_trace=True,
                            appearance_join=True,coplanar_placement=True,projected_material=True)
    pack=target/'export/reconstruction.zip'
    reference=load_reference(entry)
    score,aligned=score_export(entry,pack,record,reference=reference)
    save(target/'aligned.json.gz',[[*k,v] for k,v in sorted(aligned.items())])
    if arm.endswith('-lift'):
        save(target/'lift-trace.json',lift_trace)
    row=dict(id=entry['id'],group=group,arm=arm,modified=modified,source_sha256=entry['rgb_sha256'],
             input_chart_sha256=digest(path),option_sha256=digest(target/'option.json.gz'),accepted=accepted,
             selected=record['selected'],joins=[[j['kind'],j['chart_ids'],j['shift']] for j in record['joins']],
             pack_sha256=digest(pack),registration=score['registration_status'],geometry=score['geometry'],
             scores=score['scores'])
    save(target/'score.json',row)
    print(entry['id'],arm,score['geometry']['strict'],flush=True)
    return row

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('arms',nargs='+')
    parser.add_argument('--workers',type=int,default=4)
    parser.add_argument('--ids',nargs='*')
    opt=parser.parse_args()
    picked=[(group,e) for group,e in cases() if not opt.ids or e['id'] in opt.ids]
    with ProcessPoolExecutor(opt.workers) as pool:
        futures=[pool.submit(run,(g,e,arm)) for g,e in picked for arm in opt.arms]
        for f in as_completed(futures):
            f.result()
