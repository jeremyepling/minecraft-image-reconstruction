"""Aggregate frozen exports and trace matched cells to their recorded source-face footprints."""
import argparse
from pathlib import Path

import cv2
import numpy as np

from benchmark.expanded_baseline import SOURCE, digest, read, save
from benchmark.front100_single_wall_report import footprint
from benchmark.typed_structures import pooled_scores
from engine.geometry import UNIT, project


def pool(rows):
    return {key:pooled_scores([r['score'][key] for r in rows]) for key in ('geometry','scores')}


def geometry_trace(entry, baseline, products):
    cid=entry['id']
    path=Path(entry['frame'])
    with np.load(path/'labels.npz') as data:
        owner=data['face_id']
    faces={f['id']:f for f in read(path/'labels.json')['faces']}
    predicted=read(products/'predictions'/f'{cid}.json')['charts']
    traces={}
    for key,data in predicted.items():
        selected=data['selected']
        if selected is None:
            continue
        trace=dict(selected=selected,source_check=data['scores'][selected])
        for arm,root in [('baseline',baseline),('refit',products/'harmonic')]:
            packet=read(root/'original'/cid/'charts.json')
            chart=next(c for c in packet['charts'] if c['id']==key)
            cells=chart['cells']
            values=[footprint(chart,c,owner,faces) for c in cells]
            trace[arm]=dict(cells=len(values),median=float(np.median(values)) if values else None,
                            face_iou_at_least_80=sum(v>=.8 for v in values))
        traces[key]=trace
    return traces


def overlay(entry, baseline, products, output):
    cid=entry['id']
    source=cv2.imread(entry['variants']['original']['image'])
    if source is None:
        raise ValueError(cid)
    log=read(products/'predictions'/f'{cid}.json')['charts']
    changed={k for k,v in log.items() if v['selected'] is not None}
    if not changed:
        return
    canvases=[]
    for root,title in ((baseline,'Expanded Split-Border'),(products/'harmonic','Native full-tile proposals')):
        canvas=source.copy()
        for c in read(root/'original'/cid/'charts.json')['charts']:
            if c['id'] not in changed:
                continue
            uv=np.array([(v['u'],v['v']) for v in c['cells']])
            if not len(uv):
                continue
            quads=project(np.asarray(c['H']),uv[:,None]+UNIT)
            for q in quads:
                if np.isfinite(q).all() and abs(q).max()<1e6:
                    cv2.polylines(canvas,[np.rint(q).astype('i')],True,(72,235,255),1,cv2.LINE_AA)
        cv2.putText(canvas,title,(22,38),cv2.FONT_HERSHEY_SIMPLEX,.9,(0,0,0),4,cv2.LINE_AA)
        cv2.putText(canvas,title,(22,38),cv2.FONT_HERSHEY_SIMPLEX,.9,(255,255,255),2,cv2.LINE_AA)
        canvases.append(cv2.resize(canvas,(864,540),interpolation=cv2.INTER_AREA))
    output.mkdir(exist_ok=True,parents=True)
    cv2.imwrite(str(output/(cid+'.jpg')),np.hstack(canvases),[cv2.IMWRITE_JPEG_QUALITY,90])


def write(args):
    fixtures=read(args.baseline/'fixtures.json')
    reference={e['id']:e for e in fixtures['cases']}
    arms={'baseline':args.baseline}
    for name in args.names:
        path=args.products/name
        if not path.is_dir():
            raise ValueError(path)
        arms[name]=path
    base={c:read(args.baseline/'original'/c/'case.json') for c in reference}
    out=dict(fixtures_sha256=digest(args.baseline/'fixtures.json'),arms={})
    for name,root in arms.items():
        data=[read(d) for d in sorted((root/'original').glob('*/case.json'))]
        verified=all(r['source_sha256']==reference[r['id']]['rgb_sha256'] and
                     r['score']['reference_sha256']==base[r['id']]['score']['reference_sha256'] for r in data)
        if not verified:
            raise ValueError('Score provenance differs')
        changes=[]
        for r in data:
            c=r['id']
            s=r['score']; b=base[c]['score']
            ca,ex,ids=(s['geometry']['strict']['correct']-b['geometry']['strict']['correct'],
                       s['geometry']['strict']['extras']-b['geometry']['strict']['extras'],
                       s['scores']['strict']['correct']-b['scores']['strict']['correct'])
            if ca or ex or ids:
                changes.append(dict(id=c,correct_delta=ca,extras_delta=ex,exact_id_delta=ids,
                                    selected=read(root/'original'/c/'assembly.json')['selected'],
                                    pack_sha256=s['pack_sha256'], geometry=s['geometry'],scores=s['scores']))
        out['arms'][name]=dict(tested=len(data),**pool(data),changed_counts=changes,
            splits={split:pool([r for r in data if r['split']==split]) for split in sorted({r['split'] for r in data})})
    if args.trace:
        trace_root=args.products/args.trace
        out['native_footprints']={cid:geometry_trace(entry,args.baseline,trace_root) for cid,entry in reference.items()
                                  if cid in args.trace_frames}
        if args.overlays:
            for cid in args.trace_frames:
                overlay(reference[cid],args.baseline,trace_root,args.overlays)
    if args.paired:
        changes=[]
        for cid,e in reference.items():
            src=args.baseline/'original'/cid
            dst=args.products/args.paired/'original'/cid
            a,b=(d/'aligned-placements.json.gz' for d in (src,dst))
            if digest(a)==digest(b):
                continue
            original, revised=({tuple(v[:3]):v[3] for v in read(f)} for f in (a,b))
            labels=read(Path(e['frame'])/'labels.json')
            truth={tuple(v['xyz_world']):v['block_id'] for v in labels['blocks']}
            sets=[]
            for cells in (original,revised):
                correct=cells.keys()&truth.keys()
                sets.append((correct, cells.keys()-truth.keys(), {p for p in correct if cells[p]==truth[p]}))
            delta={}
            for key,old,new in zip(('correct','extra','exact_id'),*sets):
                delta[key+'_gained']=len(new-old)
                delta[key+'_lost']=len(old-new)
            if any(delta.values()):
                changes.append(dict(id=cid,**delta))
        keys=('correct_gained','correct_lost','extra_gained','extra_lost','exact_id_gained','exact_id_lost')
        out['paired_aligned_changes']=dict(arm=args.paired,cases=changes,total={k:sum(v[k] for v in changes) for k in keys})
    save(args.out,out)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--baseline',type=Path,default=SOURCE/'front100-expanded-split-border-20261128')
    p.add_argument('--products',type=Path,required=True)
    p.add_argument('--names',nargs='+',required=True)
    p.add_argument('--trace')
    p.add_argument('--paired')
    p.add_argument('--trace-frames',nargs='+',default=[])
    p.add_argument('--overlays',type=Path)
    p.add_argument('--out',type=Path,required=True)
    write(p.parse_args())
