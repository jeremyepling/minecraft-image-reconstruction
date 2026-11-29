"""Corroborate an existing coplanar chart placement with source-only relative depth.

Scale comes from the current anchor's projected unit grid. The donor contributes
its source pixels only. Each arm accepts the proposed pack iff every proposed
donor is independently within half a block of the anchor along its normal.
"""
import argparse
import gzip
import json
from pathlib import Path

import cv2
import numpy as np

from benchmark.floating_appearance_join import witnesses
from benchmark.floating_close_wall_depth import field_dirs, read, sha
from engine.surface_model import SETTINGS, intrinsic


def field_at(uv, field, size):
    # Screenshot-native edge coordinates to OpenCV's field sample centers.
    xy = (uv*np.array(field.shape[::-1])/np.asarray(size)-.5).astype(np.float32)
    return cv2.remap(field,xy[:,0,None],xy[:,1,None],cv2.INTER_LINEAR,
                     borderMode=cv2.BORDER_REPLICATE).ravel()


def largest_patch(uv):
    # Chart coordinates refer to photographed high-confidence unit-face centers.
    # Keep one 4-connected island so remote fragments cannot set its depth scale.
    cells = {tuple(row) for row in uv}
    best = []
    while cells:
        seed = min(cells)
        cells.remove(seed)
        group, pending = [seed], [seed]
        while pending:
            x,y = pending.pop()
            for point in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                if point in cells:
                    cells.remove(point)
                    group.append(point)
                    pending.append(point)
        if len(group)>len(best):
            best=group
    patch = np.array(best)
    return patch


def source_points(chart, k, patch=False):
    uv = witnesses(chart,np.eye(2))
    if uv is None:
        raise ValueError('Missing required source grid witnesses '+chart['id'])
    if patch:
        uv = largest_patch(uv)
    hom = np.column_stack((uv, np.ones(len(uv))))
    xy = hom @ np.asarray(chart['H']).T
    xy = xy[:,:2] / xy[:,2:]
    lifted = np.linalg.solve(k,chart['H'])
    if np.median((hom@lifted.T)[:,2]) < 0:
        lifted *= -1
    unit = np.linalg.norm(lifted[:,:2],axis=0).mean()
    xyz = (hom@lifted.T)/unit
    normal = np.cross(lifted[:,0],lifted[:,1])
    normal /= np.linalg.norm(normal)
    if np.median(xyz@normal) > 0:
        normal *= -1
    return xy,xyz[:,2],normal


def estimate(anchor, donor, field, size):
    f = size[1]/(2*np.tan(np.deg2rad(SETTINGS['assumed_vertical_fov_degrees']/2)))
    k = intrinsic(size, f)
    a,z,normal = source_points(anchor,k)
    b,_,_ = source_points(donor,k)
    va,vb = field_at(a,field,size),field_at(b,field,size)
    if min(va.min(),vb.min()) <= 0:
        return dict(delta=None,reason='nonpositive relative disparity')
    # Mono relative depth supplies one positive scale. Never anchor the field
    # to a recorded pose or the donor's modeled range.
    scale = np.median(va*z)
    if scale<=0:
        return dict(delta=None,reason='invalid anchor scale')
    result = []
    spread = []
    for points, v in ((a,va),(b,vb)):
        rays = np.column_stack((points,np.ones(len(points)))) @ np.linalg.inv(k).T
        coords = (rays@normal) * (scale/v)
        result.append(float(np.median(coords)))
        spread.append(np.quantile(coords,[.25,.75]).tolist())
    return dict(delta=result[1]-result[0],scale=float(scale),plane_quartiles=spread,
                witnesses=[len(a),len(b)], reason='measured')


def affine_offsets(anchor, donor, field, size, patch=False):
    f = size[1]/(2*np.tan(np.deg2rad(SETTINGS['assumed_vertical_fov_degrees']/2)))
    k = intrinsic(size, f)
    a,z,normal = source_points(anchor,k,patch)
    b,_,_ = source_points(donor,k,patch)
    if min(len(a),len(b)) < 12:
        return dict(all=None,left=None,right=None)
    va,vb = field_at(a,field,size),field_at(b,field,size)
    rays = [np.column_stack((pts,np.ones(len(pts)))) @ np.linalg.inv(k).T @ normal
            for pts in (a,b)]
    # Two disjoint image regions give an internal repeatability check on the
    # affine fit. The original coplanar placement is the uncertain-case fallback.
    coord = a[:,np.ptp(a, axis=0).argmax()]
    median = np.median(coord)
    estimates = {}
    for key,keep in [('all',np.ones(len(a),bool)),('left',coord<median),('right',coord>=median)]:
        prediction = None
        if keep.sum()>=12 and np.ptp(va[keep]) > .01*np.median(va[keep]):
            slope, intercept = np.polyfit(va[keep],1./z[keep],1)
            ia,ib = slope*va+intercept, slope*vb+intercept
            if slope>0 and min(ia.min(),ib.min())>0:
                prediction = float(np.median(rays[1]/ib)-np.median(rays[0]/ia))
        estimates[key] = prediction
    return estimates


def scores(record):
    return {family:{metric:{k:record[family][metric][k] for k in ('correct','missed','extras')}
                    for metric in ('strict','facade')} for family in ('geometry','scores')}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ('runs','recorded_guard','models','fresh','active','out'):
        p.add_argument(arg,type=Path)
    args=p.parse_args()
    bank=args.runs/'floating-grid-headroom-round/grid-bank'
    integrated=args.runs/'floating-appearance-grid-promotion/anchored-replay-integrity'
    dirs=[args.models/'depth-anything-3-mono-large'/k for k in
          ('front100-pilot-noon','front100-contraction-transfer-noon')]+[args.fresh,args.active]
    fields={r['id']:(d,r) for d in dirs for r in read(d/'manifest.json')['cases']}
    rows=[]
    for group in ('noon','morning-full','afternoon-full','new-layouts','additional-views'):
        source=bank/('guard-'+group)/'appearance'
        fixture=source/'fixtures.json'
        baseline_dir=integrated/group
        with gzip.open(baseline_dir/'rows.json.gz','rt') as f:
            baseline={r['id']:r for r in json.load(f)}
        for case in read(fixture)['cases']:
            key=case['id']
            instance=source/'original'/key
            folder=args.recorded_guard/group/key
            receipt=read(folder/'receipt.json')
            arm=receipt['arms']['coplanar-only']
            basepack=(baseline_dir/key if baseline[key]['accepted'] else instance)/'reconstruction.zip'
            if sha(basepack)!=receipt['baseline']['pack_sha256']:
                raise ValueError(basepack)
            selected=arm['accepted']
            arms=dict(baseline=scores(receipt['baseline']),coplanar=scores(arm['score']))
            record=dict(id=key,group=group,source_sha256=case['rgb_sha256'],receipt_sha256=sha(folder/'receipt.json'),
                        baseline_pack_sha256=sha(basepack), accepted=selected,geometry_only=arms,
                        models={}, gate={},coplanar_pack_sha256=arm['score']['pack_sha256'],
                        paired=arm.get('paired',{}),native=arm.get('native',{}))
            if selected:
                pack=folder/'coplanar-only/reconstruction.zip'
                if sha(pack)!=arm['score']['pack_sha256']:
                    raise ValueError(pack)
                charts_path=instance/'oriented-charts.json'
                if sha(charts_path)!=receipt['charts']:
                    raise ValueError(charts_path)
                charts={c['id']:c for c in read(charts_path)['charts']}
                decisions={d['donor']:d for d in receipt['decisions']}
                source_img=Path(case['variants']['original']['image'])
                if sha(source_img)!=case['rgb_sha256'] or receipt['source']!=case['rgb_sha256']:
                    raise ValueError(source_img)
                size=cv2.imread(str(source_img),cv2.IMREAD_GRAYSCALE).shape[::-1]
                cache,meta=fields[key]
                to_read={'da3':(cache/(key+'.npz'),meta['sha256'])}
                v2=field_dirs(args.runs,key,Path('.'))
                v2_meta=read(v2/'receipt.json')
                if meta['source_sha256']!=case['rgb_sha256'] or v2_meta['source_sha256']!=case['rgb_sha256']:
                    raise ValueError('Field provenance '+key)
                to_read['v2']=(v2/'depth.npz',v2_meta['fields_sha256']['depth'])
                for name,(path,check) in to_read.items():
                    if sha(path)!=check:
                        raise ValueError(path)
                    with np.load(path) as data:
                        field=data['value'].astype(np.float32)
                    estimates={}
                    for donor in selected:
                        anchor=decisions[donor]['anchor']
                        est=estimate(charts[anchor],charts[donor],field,size)
                        estimates[donor]=dict(anchor=anchor,affine=affine_offsets(charts[anchor],charts[donor],field,size),
                                              patch_affine=affine_offsets(charts[anchor],charts[donor],field,size,patch=True),**est)
                    record['models'][name]=dict(sha256=check,estimates=estimates)
                    record['gate'][name]=all(e['delta'] is not None and abs(e['delta'])<.5 for e in estimates.values())
                    record['gate'][name+'_affine']=all(e['affine']['all'] is not None and abs(e['affine']['all'])<.5 for e in estimates.values())
                    record['gate'][name+'_patch_affine']=all(e['patch_affine']['all'] is not None and abs(e['patch_affine']['all'])<.5 for e in estimates.values())
                veto = []
                for donor in selected:
                    values = [record['models'][m]['estimates'][donor]['affine'][part]
                              for m in ('v2','da3') for part in ('left','right')]
                    if all(v is not None for v in values):
                        rounded = np.rint(values).astype(int)
                        if rounded[0] != 0 and (rounded==rounded[0]).all():
                            veto.append(donor)
                record['gate']['two_model_split_veto'] = not veto
                print(key,selected,record['gate'],flush=True)
            rows.append(record)
    assert len(rows)==392
    with gzip.open(args.out,'wt') as f:
        json.dump(dict(baseline='2dfdc52',coplanar_replay='b3e3c9b',cases=rows),f,separators=(',',':'))


if __name__=='__main__':
    main()
