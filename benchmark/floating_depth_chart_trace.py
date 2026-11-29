"""Attribute chart-offset disagreements to sampling, scale, plane and depth field."""
import argparse
import gzip
import json
from collections import Counter
from pathlib import Path

import cv2
import numpy as np

from benchmark.floating_close_wall_depth import field_dirs, read, sha
from benchmark.floating_depth_chart_confirmation import estimate, field_at, source_points


def observed(points, owner, z, faces):
    x,y = np.floor(points).astype(int).T
    rows = [faces.get(n) for n in owner[y,x]]
    keys = []
    for f in rows:
        if f is None:
            continue
        n = tuple(f['normal_world'])
        axis = next(k for k in range(3) if n[k])
        keys.append((n,float(f['corners_world'][0][axis])))
    if not keys:
        return None
    key, count = Counter(keys).most_common(1)[0]
    return dict(normal=key[0], coordinate=key[1], votes=count, total=len(rows)), z[y,x]


def deltas(ca, cb, case, models):
    frame = Path(case['frame'])
    for name,h in case['reference_sha256'].items():
        if sha(frame/name)!=h:
            raise ValueError(frame/name)
    labels=read(frame/'labels.json')
    camera=labels['camera']
    k=np.asarray(camera['K'])
    size=camera['image_size']
    faces={f['id']:f for f in labels['faces']}
    with np.load(frame/'labels.npz') as f:
        owners,z=f['face_id'],f['depth_z']
    points=[source_points(c,k)[0] for c in (ca,cb)]
    anchor, donor=[observed(p,owners,z,faces) for p in points]
    if anchor is None or donor is None:
        return dict(reason='no observed plane at source witnesses')
    a,za=anchor
    b,zb=donor
    n=np.asarray(camera['world_to_camera_rotation']) @ a['normal']
    ray_normal=[np.column_stack((p,np.ones(len(p)))) @ np.linalg.inv(k).T @ n for p in points]
    true_normal=[ray_normal[0]*za,ray_normal[1]*zb]
    observed_delta=np.nanmedian(true_normal[1])-np.nanmedian(true_normal[0])
    answer=dict(anchor=a, donor=b, reference_geometry_delta=float(observed_delta),
                true_depth_source_grid=estimate(ca,cb,1./z,size)['delta'], reference_pose={})
    for name,field in models.items():
        va,vb=[field_at(p,field,size) for p in points]
        valid=np.isfinite(za)&(va>0)
        if valid.sum()<12:
            continue
        scale=np.median(va[valid]*za[valid])
        a_inv,b_inv=np.polyfit(va[valid],1./za[valid],1)
        opts={'scale_only':(va/scale,vb/scale),'affine':(a_inv*va+b_inv,a_inv*vb+b_inv)}
        for mode,(ia,ib) in opts.items():
            if min(np.min(ia),np.min(ib))<=0:
                continue
            delta=np.median(ray_normal[1]/ib)-np.median(ray_normal[0]/ia)
            answer['reference_pose'][name+'_'+mode]=float(delta)
    return answer


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for arg in ('confirmation','runs','models','fresh','active','out'):
        parser.add_argument(arg,type=Path)
    args=parser.parse_args()
    with gzip.open(args.confirmation,'rt') as f:
        rows=[r for r in json.load(f)['cases'] if r['accepted']]
    dirs=[args.models/'depth-anything-3-mono-large'/k for k in ('front100-pilot-noon','front100-contraction-transfer-noon')]+[args.fresh,args.active]
    fields={r['id']:d/(r['id']+'.npz') for d in dirs for r in read(d/'manifest.json')['cases']}
    out=[]
    for r in rows:
        src=args.runs/'floating-grid-headroom-round/grid-bank'/('guard-'+r['group'])/'appearance'
        case=next(c for c in read(src/'fixtures.json')['cases'] if c['id']==r['id'])
        charts={c['id']:c for c in read(src/'original'/r['id']/'oriented-charts.json')['charts']}
        paths={'da3':fields[r['id']], 'v2':field_dirs(args.runs,r['id'],Path('.'))/'depth.npz'}
        data={}
        for name,path in paths.items():
            if sha(path)!=r['models'][name]['sha256']:
                raise ValueError(path)
            with np.load(path) as f:
                data[name]=f['value'].astype(np.float32)
        for cid in r['accepted']:
            anchor=r['models']['da3']['estimates'][cid]['anchor']
            diag=deltas(charts[anchor],charts[cid],case,data)
            out.append(dict(id=r['id'],group=r['group'],anchor_chart=anchor,donor_chart=cid,**diag))
    args.out.write_text(json.dumps(dict(confirmation_sha256=sha(args.confirmation),rows=out),indent=2,allow_nan=False))


if __name__=='__main__':
    main()
