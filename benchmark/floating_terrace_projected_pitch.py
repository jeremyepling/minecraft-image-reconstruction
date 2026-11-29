import argparse
from pathlib import Path
from collections import Counter

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest,read,save
from benchmark.floating_atlas_projection_replay import rankings
from benchmark.floating_grid_atlas_checks import TEXELS
from benchmark.floating_package_rechecks import native_mask
from engine.geometry import UNIT,bilinear,project

parser=argparse.ArgumentParser(description='Compare projected atlas agreement on saved Terrace rulers.')
for name in ('runs', 'axis_runs', 'output'):
    parser.add_argument(name, type=Path)
args=parser.parse_args()
runs=args.runs
bank=runs/'floating-grid-headroom-round/grid-bank/guard-afternoon-full/appearance'
key='front-060-terrace-full-afternoon'
case=next(c for c in read(bank/'fixtures.json')['cases'] if c['id']==key)
src=Path(case['variants']['original']['image'])
assert digest(src)==case['rgb_sha256']
with Image.open(src) as im:
    rgb=np.asarray(im.convert('RGB'))
handoff=runs/'front100-lighting-material-round/afternoon-baseline/original'/key/'source-handoff'
part=next(p for p in read(handoff/'surfaces.json')['planes'] if p['id']=='mask-0')
mask=native_mask(part,rgb.shape[1::-1])
xy=np.column_stack(np.nonzero(mask)[::-1])[::3]+.5
current=next(c for c in read(bank/'original'/key/'charts.json')['charts'] if c['id']=='mask-0')
def ruler(folder):
    return np.asarray(next(c for c in read(folder/'oriented-charts.json')['charts'] if c['id']=='mask-0')['H'])
half=ruler(args.axis_runs/'axis-dev-v2'/key/'repeat-pitch')
phase=ruler(args.axis_runs/'axis-phase-ceiling-v1'/key/'reference_best_native')
assert not np.allclose(half,current['H']) and not np.allclose(half,phase)
cv2.setNumThreads(1)
rows={}
for tag,h,matches in [('current',np.asarray(current['H']),0),('half pitch',half,503),
                      ('half pitch with reference-selected phase',phase,668)]:
    eligible=0
    support={}
    for u,v in np.unique(np.floor(project(np.linalg.inv(h),xy)).astype(int),axis=0):
        transform=h@[[1,0,u],[0,1,v],[0,0,1]]
        quad=project(transform,UNIT)
        if not np.isfinite(quad).all() or np.linalg.norm(quad-np.roll(quad,1,axis=0),axis=1).min()<8:
            continue
        pixels=project(transform,TEXELS)
        x,y=np.floor(pixels).astype(int).transpose(2,0,1)
        present=(x>=0)&(x<mask.shape[1])&(y>=0)&(y<mask.shape[0])
        local=np.zeros((16,16),bool)
        local[present]=mask[y[present],x[present]]
        if local.mean()<.90:
            continue
        eligible+=1
        choices=rankings(bilinear(rgb,pixels),local,transform)
        color=choices['projected']
        exposure=choices['projected-exposure']
        if color['block_id']==exposure['block_id'] and (exposure['margin'] or 0.)>=.10:
            support[(int(u),int(v))]=color['block_id']
    pairs=sum(support.get((u+du,v+dv))==mat for (u,v),mat in support.items() for du,dv in ((1,0),(0,1)))
    rows[tag]=dict(eligible=eligible,agreed=len(support),same_id_adjacent_pairs=pairs,native_matches=matches,
                   material_counts=Counter(support.values()).most_common(6))
    print(tag,rows[tag],flush=True)
save(args.output,dict(source=case['rgb_sha256'],chart='mask-0',case=key,results=rows))
