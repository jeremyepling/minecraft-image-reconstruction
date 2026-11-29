
"""On three development images only, locate the phase ceiling after fixing source-derived pitch and direction."""
from argparse import ArgumentParser
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from unittest.mock import patch

import cv2
import numpy as np
from PIL import Image

from benchmark.floating_axis_pitch_phase import (
    DEV,assemble_arm,audit_gain,footprint_chart,legacy_dir,load_reference,
    native,native_reference,native_mask,propose,read,save,score_export,seam_score,
    sky_support,source_sites,tile_score,transform_origin,trial_centers)
from benchmark.front100_grid_match_provenance import audit_cells
from engine.geometry import project,UNIT


def supported(chart,labels):
    if chart is None:
        return 0
    uv=np.asarray([(c['u'],c['v']) for c in chart['cells']])
    quads=project(np.asarray(chart['H']),uv[:,None]+UNIT)
    items=[dict(xyz=(i,0,0),quad=q.tolist(),chart=chart['id']) for i,q in enumerate(quads)]
    owners,faces,blocks=labels
    audit,_=audit_cells(items,owners,faces,blocks)
    return len({r['dominant_face'] for r in audit.values() if r['dominant_face'] and
                not faces[r['dominant_face']]['normal_world'][1] and r['face_iou']>=.5
                and r['dominant_pixels']>.5*r['pixels']})


def probe(job):
    runs,out,cohort,case,row=job
    name=case['id']
    dest=out/name
    dest.mkdir(parents=True,exist_ok=True)
    bank=runs/'floating-grid-headroom-round/grid-bank'/('guard-'+cohort)/'appearance/original'/name
    packet=read(bank/'charts.json')
    planes=read(legacy_dir(runs,cohort)/'original'/name/'source-handoff/surfaces.json')['planes']
    chart=next(c for c in packet['charts'] if c['id']==row['examined'][0])
    image=Image.open(case['variants']['original']['image']).convert('RGB')
    rgb=np.asarray(image)
    sky=sky_support(image)
    mask=native_mask(next(p for p in planes if p['id']==chart['id']),image.size)&~sky
    gray=cv2.cvtColor(rgb,cv2.COLOR_RGB2GRAY)
    # These three development stages selected zero shift, so the recorded combined H is the phase input.
    assert row['decisions']['repeat_combined_phase']['selected']=='0,0'
    base=np.asarray(row['paired'].get('repeat-combined',{}).get('H',chart['H']))
    geom=np.asarray(chart['H'])
    uv=np.asarray([(c['u'],c['v']) for c in chart['cells']])
    sites=source_sites(geom,uv,10)
    seam_sites=source_sites(geom,uv,48)
    options={}
    mats={}
    for u in range(-4,4):
        for v in range(-4,4):
            key=f'{u},{v}'
            h=transform_origin(base,(u/8,v/8))
            mats[key]=h
            edge=seam_score(h,np.floor(project(np.linalg.inv(h),seam_sites)).astype(int),rgb,mask)
            options[key]=dict(seam=edge,**tile_score(h,trial_centers(h,sites),rgb,mask))
    current=options['0,0']
    eligible=[]
    for key,c in options.items():
        gain=np.asarray(c['seam'])-current['seam']
        if (c['pairs']>=3 and c['hits']>=5 and c['adjacency']>=current['adjacency']+.035
                and c['strength']>=current['strength']+.025 and gain.mean()>=.02 and gain.min()>=-.04):
            eligible.append(key)
    source=max(eligible,key=lambda k:options[k]['adjacency']) if eligible else '0,0'
    # All source decisions precede evaluator inputs.
    ref=load_reference(case)
    labels=native_reference(case,ref)
    for key,h in mats.items():
        with patch('benchmark.expanded_wall_rulers.verify_sprite',return_value=None):
            candidate=footprint_chart(chart,h,mask,rgb,sky)
        options[key]['matches']=supported(candidate,labels)
    oracle=max(['0,0',*mats],key=lambda k:options[k]['matches'])
    selected={'fixed':'0,0','full_source':source,'reference_best_native':oracle}
    records={}
    cache={}
    for arm,key in selected.items():
        if key in cache:
            records[arm]=cache[key]
            continue
        fitted=footprint_chart(chart,mats[key],mask,rgb,sky)
        if np.allclose(mats[key],geom):
            fitted=chart
        rec=assemble_arm(dict(packet,charts=[fitted if c['id']==chart['id'] else c for c in packet['charts']]),
                         planes,rgb,{},2.5,dest/arm,save_trace=True,appearance_join=True)
        sc,aligned=score_export(case,dest/arm/'reconstruction.zip',rec,reference=ref)
        cache[key]=dict(key=key,native=native(fitted,labels),score=sc)
        records[arm]=cache[key]
    answer=dict(id=name,options=options,selected=selected,results=records)
    save(dest/'phase.json.gz',answer)
    return answer


def main():
    p=ArgumentParser(description=__doc__)
    for k in ('runs','development','out'):
        p.add_argument(k,type=Path)
    a=p.parse_args()
    runs,out=a.runs.resolve(),a.out.resolve()
    jobs=[]
    for row in read(a.development.resolve()/'rows.json.gz'):
        co=row['cohort']
        bank=runs/'floating-grid-headroom-round/grid-bank'/('guard-'+co)/'appearance'
        case=next(c for c in read(bank/'fixtures.json')['cases'] if c['id']==row['id'])
        jobs.append((runs,out,co,case,row))
    with ProcessPoolExecutor(3) as pool:
        rows=list(pool.map(probe,jobs))
    save(out/'phase-options.json.gz',rows)


if __name__=='__main__':
    main()

