"""Audit the frozen results and illustrate the two reviewed wall charts at native scale."""
from argparse import ArgumentParser
from pathlib import Path
from collections import Counter

import cv2
import numpy as np
from PIL import Image, ImageDraw

from benchmark.expanded_baseline import digest, read, save
from benchmark.floating_boundary_atlas_rulers import DEV
from benchmark.floating_expanded_run import score_export
from benchmark.front100_grid_match_provenance import owner_counts, audit_cells, attribution
from benchmark.full_block_lattice import verify_sprite
from benchmark.mobile_surface_evidence import export_support, parent
from benchmark.relative_face_scoring import _yaw
from engine.geometry import project, UNIT


def check_case(case, bank, destination, stage, out):
    name=case['id']
    source=Path(case['variants']['original']['image'])
    packet=read(bank/'charts.json')
    assembly=read(bank/'assembly.json')
    current, aligned=score_export(case,bank/'reconstruction.zip',assembly)
    result=read(destination/'result.json')
    assert current['geometry']==result['scores']['baseline']['geometry']
    assert digest(source)==result['sha256']==packet['source_sha256']
    target=destination/stage
    updated=read(target/'assembly.json')
    score, revised=score_export(case,target/'reconstruction.zip',updated)
    assert score==result['scores']['combined']
    image=Image.open(source).convert('RGB')
    rgb=np.asarray(image)
    frame=Path(case['frame'])
    labels=read(frame/'labels.json')
    with np.load(frame/'labels.npz',allow_pickle=False) as f:
        owners=f['face_id']
    faces={f['id']:f for f in labels['faces']}
    blocks={b['id']:b for b in labels['blocks']}
    truth={tuple(b['xyz_world']) for b in blocks.values()}
    cid=result['selected']['combined'][0]
    old=next(c for c in packet['charts'] if c['id']==cid)
    after=next(c for c in read(target/'oriented-charts.json')['charts'] if c['id']==cid)
    def panel_quads(c):
        return project(np.asarray(c['H']),np.array([[x['u'],x['v']] for x in c['cells']])[:,None]+UNIT)
    before_quads=panel_quads(old)
    after_quads=panel_quads(after)
    uv=before_quads.reshape(-1,2)
    lower=np.maximum(0,np.floor(uv.min(0)-8).astype(int))
    upper=np.minimum(image.size,np.ceil(uv.max(0)+8).astype(int))
    footprint=np.zeros(owners.shape,'B')
    cv2.fillPoly(footprint,[np.rint(q).astype('i') for q in before_quads],1)
    visible=Counter(owners[footprint>0].tolist())
    eligible=[]
    for fid,n in sorted(visible.items()):
        f=faces.get(fid)
        if f is None or f['normal_world'][1] or n<16:
            continue
        q=np.asarray(f['corners_px'])
        counts=owner_counts(q,owners)
        if counts.get(fid,0)<.9*sum(counts.values()) or n<.65*counts.get(fid,0):
            continue
        eligible.append(f)
    selected=[eligible[i] for i in np.linspace(0,len(eligible)-1,min(100,len(eligible))).astype(int)]
    controls={}
    for arm,factor,offset in [('native',1.,[0.,0.]),('offset_u',1.,[.25,0.]),('offset_v',1.,[0.,.25]),
                              ('double_pitch',2.,[0.,0.]),('half_pitch',.5,[0.,0.])]:
        stats=Counter(tested=len(selected),verified=0,exact_id=0)
        for f in selected:
            h=cv2.getPerspectiveTransform(UNIT.astype('f'),np.asarray(f['corners_px'],'f'))
            q=project(h,(UNIT-.5)*factor+.5+offset)
            hit=verify_sprite(rgb,q[[3,2,1,0]])
            if hit:
                stats['verified']+=1
                stats['exact_id']+=int(hit[0].removeprefix('minecraft:')==blocks[f['block']]['block_id'].removeprefix('minecraft:'))
        controls[arm]=dict(stats)
    panels=[]
    for label,color,quads in [('Current grid',(255,162,47),before_quads),
                              ('Source-only candidate',(0,230,235),after_quads),
                              ('Recorded visible face corners',(130,255,110),[f['corners_px'] for f in eligible])]:
        panel=image.copy()
        draw=ImageDraw.Draw(panel)
        for q in quads:
            draw.line([tuple(p) for p in [*q,q[0]]],fill=color,width=1)
        crop=panel.crop((*lower,*upper))
        scale=min(1.65,600/crop.width,550/crop.height)
        crop=crop.resize((int(crop.width*scale),int(crop.height*scale)),Image.Resampling.LANCZOS)
        tile=Image.new('RGB',(crop.width,crop.height+30),(20,23,27))
        tile.paste(crop,(0,30)); ImageDraw.Draw(tile).text((8,8),label+' | '+cid,fill=color)
        panels.append(tile)
    board=Image.new('RGB',(sum(x.width for x in panels),panels[0].height))
    x=0
    for panel in panels:
        board.paste(panel,(x,0)); x+=panel.width
    board.save(out/(name+'.png'))
    paired={}
    for key,folder,assembly,sc,aligned_cells,other in [('before',bank,assembly,current,aligned,revised),
                                                        ('after',target,updated,score,revised,aligned)]:
        charts=read(folder/'oriented-charts.json')['charts']
        surfaces={parent(c['id']):dict(exports={},decisions=[]) for c in charts}
        export_support(surfaces,charts,'audit',dict(assembly,folder=folder))
        cells=[c for surf in surfaces.values() for c in surf['exports']['audit']['cells']]
        audited,_=audit_cells(cells,owners,faces,blocks)
        registered={tuple(a+b for a,b in zip(_yaw(c['xyz'],sc['yaw_quarters']),sc['translation'])):c for c in cells}
        assert set(registered)==set(aligned_cells)
        difference=set(aligned_cells)-set(other)
        paired[key]=dict(correct=len(difference&truth),extras=len(difference-truth),
                         native=attribution(difference&truth,registered,audited,faces,blocks)['categories'])
    return dict(id=name,chart=cid,source_sha256=digest(source),controls=controls,paired=paired)


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('runs',type=Path)
    parser.add_argument('round1',type=Path)
    parser.add_argument('out',type=Path)
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    rows=[]
    for name,cohort,stage in zip(DEV[:2],['additional-views','afternoon-full'],['boundary','harmonic']):
        bank=args.runs.resolve()/'floating-grid-headroom-round/grid-bank'/('guard-'+cohort)/'appearance'
        case=next(c for c in read(bank/'fixtures.json')['cases'] if c['id']==name)
        rows.append(check_case(case,bank/'original'/name,args.round1.resolve()/name,stage,args.out))
    save(args.out/'crop-and-export-audit.json',rows)


if __name__=='__main__':
    main()
