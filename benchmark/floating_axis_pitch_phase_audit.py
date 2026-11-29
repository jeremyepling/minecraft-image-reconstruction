
"""Audit frozen chart edits against a same-ruler resampler and photographed-coordinate assignments."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

from benchmark.floating_axis_pitch_phase import (
    ARMS, DEV, aggregate, assemble_arm, digest, footprint_chart, legacy_dir,
    load_reference, native_mask, native_reference, read, save, score_export, sky_support)
from benchmark.front100_grid_match_provenance import audit_cells
from benchmark.mobile_surface_evidence import export_support, parent
from benchmark.relative_face_scoring import _yaw
from engine.geometry import UNIT,project


def pack_trace(folder,record):
    charts=read(folder/'oriented-charts.json')['charts']
    surfs={parent(c['id']):dict(exports={},decisions=[]) for c in charts}
    export_support(surfs,charts,'audit',dict(record,folder=folder))
    return [cell for surf in surfs.values() for cell in surf['exports']['audit']['cells']]


def offset_audit(folder,score,refdata):
    assembly=read(folder/'assembly.json')
    cells=pack_trace(folder,assembly)
    owners,faces,blocks=refdata
    audit,_=audit_cells(cells,owners,faces,blocks)
    grouped=defaultdict(list)
    for ps,v in audit.items():
        if v['face_iou']>=.5 and v['dominant_pixels']>.5*v['pixels']:
            grouped[v['chart']].append((ps,v['dominant_block'],v['dominant_plane']))
    by_chart={}
    yaw=score['yaw_quarters']
    if yaw is None:
        return dict(unresolved=True)
    shift=tuple(score['translation'])
    for cid,rows in grouped.items():
        offsets=Counter()
        plane_offsets=defaultdict(Counter)
        for ps,target,plane in rows:
            implied=tuple(a-b for a,b in zip(target,_yaw(ps,yaw)))
            offsets[implied]+=1
            plane_offsets[plane][implied]+=1
        by_chart[cid]=dict(native_export_cells=len(rows),aligned_to_owner=offsets[shift],
                modal_shifts=[dict(shift=k,count=n) for k,n in offsets.most_common(5)],
                planes=[dict(direction=key[0],depth=key[1],cells=sum(c.values()),
                        best_shift=c.most_common(1)[0][0],best_count=c.most_common(1)[0][1])
                        for key,c in sorted(plane_offsets.items(),key=lambda v:-sum(v[1].values()))[:8]])
    return dict(yaw=yaw,official_shift=shift,selected=assembly['selected'],charts=by_chart)


def material_delta(old,new,truth):
    # Only registered positions shared across packs can gain or lose their material independently.
    both=old.keys()&new.keys()&truth.keys()
    before={p for p in old.keys()&truth.keys() if old[p]==truth[p]}
    after={p for p in new.keys()&truth.keys() if new[p]==truth[p]}
    return dict(shared_positions=len(both),equal=len(before&after),
        exact_lost_on_shared=len((before-after)&both),exact_gained_on_shared=len((after-before)&both),
        exact_lost_off_shared=len(before-after-both),exact_gained_off_shared=len(after-before-both))


def local_overlay(path,rgb,original,new_chart,refdata,base_native,candidate_native):
    image=Image.fromarray(rgb)
    owner,faces,_=refdata
    def quads(chart):
        return project(np.asarray(chart['H']),np.asarray([(c['u'],c['v']) for c in chart['cells']])[:,None]+UNIT)
    old=quads(original)
    new=quads(new_chart)
    pts=np.vstack((old.reshape(-1,2),new.reshape(-1,2)))
    lower=np.maximum(0,np.floor(pts.min(0)-6).astype(int))
    upper=np.minimum(image.size,np.ceil(pts.max(0)+6).astype(int))
    # The crop includes part of the ruler near its center, at useful pixel scale.
    middle=np.median(old.reshape(-1,2),axis=0)
    lo=np.maximum(lower,np.minimum(middle-[180,130],upper-[360,260])).astype(int)
    hi=np.minimum(upper,lo+[360,260])
    frame=(*lo,*hi)
    # Only show recorded corners where the first hit belongs to that wall face.
    ox,oy=lo
    crop_owners=owner[oy:hi[1],ox:hi[0]]
    truth=rgb[oy:hi[1],ox:hi[0]].copy()
    for fid in np.unique(crop_owners):
        if not fid or faces[fid]['normal_world'][1]:
            continue
        line=np.zeros(crop_owners.shape,'B')
        q=np.rint(np.asarray(faces[fid]['corners_px'])-lo).astype('i')
        cv2.polylines(line,[q],True,1)
        visible=cv2.dilate((crop_owners==fid).astype('B'),np.ones((3,3),'B'))
        truth[(line>0)&(visible>0)]=(117,255,107)
    panels=[]
    for label,group,color in [
            (f'Incumbent | {base_native} chart matches',old,(255,177,61)),
            (f'Source rule | {candidate_native} chart matches',new,(32,230,246)),
            ('Recorded first-hit wall face edges',[],(117,255,107))]:
        photo=image.copy()
        draw=ImageDraw.Draw(photo)
        for q in group:
            draw.line([tuple(x) for x in [*q,q[0]]],fill=color,width=1)
        crop=photo.crop(frame) if len(group) else Image.fromarray(truth)
        crop=crop.resize((420,round(420*crop.height/crop.width)),Image.Resampling.LANCZOS)
        panel=Image.new('RGB',(crop.width,crop.height+30),(25,30,33))
        panel.paste(crop,(0,30))
        ImageDraw.Draw(panel).text((9,8),label,fill=color)
        panels.append(panel)
    board=Image.new('RGB',(sum(p.width for p in panels),panels[0].height))
    for k,panel in enumerate(panels):
        board.paste(panel,(k*panel.width,0))
    board.save(path)


def case_audit(job):
    runs,out,cohort,case,row,runfolder=job
    name=case['id']
    current=runs/'floating-grid-headroom-round/grid-bank'/('guard-'+cohort)/'appearance/original'/name
    anchored=runs/'floating-appearance-grid-promotion/anchored-replay-integrity'/cohort/name
    base_folder=anchored if (anchored/'reconstruction.zip').exists() else current
    assert digest(base_folder/'reconstruction.zip')==row['scores']['baseline']['pack_sha256']
    case_out=out/name
    case_out.mkdir(parents=True)
    source=Path(case['variants']['original']['image'])
    assert digest(source)==row['sha256']
    image=Image.open(source).convert('RGB')
    rgb=np.asarray(image)
    sky=sky_support(image)
    packet=read(current/'charts.json')
    chart=next(c for c in packet['charts'] if c['id']==row['examined'][0])
    source_handoff=legacy_dir(runs,cohort)/'original'/name/'source-handoff/surfaces.json'
    planes=read(source_handoff)['planes']
    mask=native_mask(next(p for p in planes if p['id']==chart['id']),image.size)&~sky
    ref=load_reference(case)
    labels=native_reference(case,ref)
    baseline=row['scores']['baseline']
    base_aligned_file=anchored/'aligned.json.gz' if base_folder==anchored else current/'aligned-placements.json.gz'
    before={tuple(r[:3]):r[3] for r in read(base_aligned_file)}
    control=footprint_chart(chart,np.asarray(chart['H']),mask,rgb,sky)
    fitted=dict(packet,charts=[control if c['id']==chart['id'] else c for c in packet['charts']])
    dest=case_out/'same-ruler'
    result=assemble_arm(fitted,planes,rgb,{},2.5,dest,appearance_join=True,save_trace=True)
    score,same=score_export(case,dest/'reconstruction.zip',result,reference=ref)
    best='repeat-combined'
    candidate_score=row['scores'][best]
    matching=[d for d in (runfolder/name).iterdir() if d.is_dir() and (d/'reconstruction.zip').is_file()
              and digest(d/'reconstruction.zip')==candidate_score['pack_sha256']]
    if not matching:
        raise ValueError(name+' missing archived candidate pack')
    candidate=matching[0]
    record=read(candidate/'assembly.json')
    replay,after=score_export(case,candidate/'reconstruction.zip',record,reference=ref)
    assert replay==candidate_score
    material=material_delta(before,after,ref.truth)
    assert (material['exact_gained_on_shared']+material['exact_gained_off_shared']-
            material['exact_lost_on_shared']-material['exact_lost_off_shared']
            ==replay['scores']['strict']['correct']-baseline['scores']['strict']['correct'])
    source_ledger=offset_audit(candidate,candidate_score,labels)
    original_assembly=read(current/'assembly.json')
    def incident(rec):
        return sorted((tuple(sorted(j['chart_ids'])),j.get('kind',j.get('type')))
                      for j in rec['joins'] if chart['id'] in j['chart_ids'])
    joins=dict(original=incident(original_assembly),candidate=incident(record),
               original_selected=original_assembly['selected'],candidate_selected=record['selected'])
    receipt=dict(id=name,cohort=cohort,resample_score=score,joins=joins,
             resampler_material=material_delta(before,same,ref.truth), candidate_material=material,
             chart=chart['id'],candidate_registration=source_ledger)
    if name in (DEV[0],DEV[1],'front-009-gatehouse-full-noon'):
        new_chart=next((c for c in read(candidate/'oriented-charts.json')['charts'] if c['id']==chart['id']),None)
        # Oriented charts can reflect u or v. Their cell quads are still the same source crops.
        if new_chart:
            local_overlay(case_out/'overlay.png',rgb,chart,new_chart,labels,
                          row['native']['baseline']['matches'],row['native'][best]['matches'])
    return receipt


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('runs',type=Path)
    parser.add_argument('development',type=Path)
    parser.add_argument('transfer',type=Path)
    parser.add_argument('out',type=Path)
    args=parser.parse_args()
    args.runs=args.runs.resolve()
    args.out=args.out.resolve()
    args.development=args.development.resolve()
    args.transfer=args.transfer.resolve()
    jobs=[]
    for folder in [args.development,args.transfer]:
        for row in read(folder/'rows.json.gz'):
            if 'repeat-combined' not in row['paired']:
                continue
            cohort=row['cohort']
            bank=args.runs/'floating-grid-headroom-round/grid-bank'/('guard-'+cohort)/'appearance'
            case=next(c for c in read(bank/'fixtures.json')['cases'] if c['id']==row['id'])
            jobs.append((args.runs,args.out,cohort,case,row,folder))
    with ProcessPoolExecutor(4) as pool:
        rows=list(pool.map(case_audit,jobs))
    save(args.out/'audit.json.gz',rows)


if __name__=='__main__':
    main()


