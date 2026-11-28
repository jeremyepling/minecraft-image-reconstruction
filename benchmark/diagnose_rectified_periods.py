"""Scorer-only diagnostic of true block periods in a screenshot-fitted rectifier."""
import argparse
from pathlib import Path
from collections import Counter

import cv2
import numpy as np
from PIL import Image
from benchmark.expanded_baseline import read
from benchmark.floating_package_rechecks import native_mask
from benchmark.front100_single_plane_fit import source_rectification
from engine.geometry import project

def diagnose(entry,baseline):
    rgb=np.array(Image.open(entry['variants']['original']['image']).convert('RGB'))
    frame=Path(entry['frame'])
    labels=read(frame/'labels.json')
    masks=read(baseline/'original'/entry['id']/'source-handoff/surfaces.json')['planes']
    ids=np.load(frame/'labels.npz')['face_id']
    for p in sorted(masks,key=lambda a:-a['support_area'])[:2]:
        mask=native_mask(p,rgb.shape[1::-1])
        rect=source_rectification(rgb,mask,scale=.67)
        if rect is None:
            continue
        h,patch,valid=rect
        faces=Counter(ids[mask]); top=Counter()
        periods={}
        directions={}
        for fid,n in faces.items():
            if not fid:
                continue
            face=labels['faces'][fid-1]
            group=face['direction'],tuple(face['normal_world']),np.dot(face['corners_world'][0],face['normal_world'])
            corners=project(np.linalg.inv(h),np.array(face['corners_px']))
            tangent=np.roll(corners,-1,0)-corners
            k=np.argmax(abs(tangent[:2,0]))
            x_axis,y_axis=tangent[k],tangent[1-k]
            periods.setdefault(group,[]).append((np.linalg.norm(x_axis),np.linalg.norm(y_axis)))
            x_axis*=np.sign(x_axis[0]);y_axis*=np.sign(y_axis[1])
            directions.setdefault(group,[]).append([*x_axis,*y_axis])
            top[group]+=n
        print(entry['id'],p['id'],[(g[0],len(periods[g]),int(n),np.round(np.median(directions[g],0),1).tolist(),np.round(np.percentile(periods[g],[5,95],axis=0),1).tolist()) for g,n in top.most_common(4)],flush=True)
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--baseline',type=Path,required=True)
    parser.add_argument('--case',nargs='+',required=True)
    a=parser.parse_args()
    for e in read(a.baseline/'fixtures.json')['cases']:
        if e['id'] in a.case:
            diagnose(e,a.baseline)
