"""Show the actual final source grid before and after the source-only recovery on two controls."""
import argparse
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from benchmark.expanded_baseline import read
from benchmark.independent_grid_replay import native_counts
from engine.geometry import project, UNIT


def font(size):
    try:
        return ImageFont.truetype('DejaVuSans.ttf',size)
    except OSError:
        return ImageFont.load_default(size=size)


def draw_grid(source,folder,ids,counts):
    image=np.array(source.copy())
    pack=read(folder/'charts.json')
    selected=read(folder/'assembly.json')['selected']
    total=high=mid=0
    for c in pack['charts']:
        if c['id'] not in selected:
            continue
        allowed=set(map(tuple,c['export_uv'])) if 'export_uv' in c else None
        uv=np.array([[v['u'],v['v']] for v in c['cells'] if allowed is None or (v['u'],v['v']) in allowed])
        if not len(uv):
            continue
        for q in project(np.array(c['H']),uv[:,None,:]+UNIT):
            score=native_counts([q],ids,counts)
            best=score['cells80']>0
            ok=score['cells50']>0
            high+=best
            mid+=ok
            total+=1
            color=(56,231,126) if best else (249,197,67) if ok else (222,76,106)
            cv2.polylines(image,[np.rint(q).astype('int32')],True,color,1,cv2.LINE_AA)
    return Image.fromarray(image), (total,mid,high)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--baseline',type=Path,required=True)
    p.add_argument('--candidate',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    es=[e for e in read(a.baseline/'fixtures.json')['cases'] if e['id'] in ('front-054-water-tower-full-afternoon','front-081-crane-full-afternoon')]
    canvas=Image.new('RGB',(2000,1160),'#111923')
    draw=ImageDraw.Draw(canvas)
    draw.text((28,18),'Independent block grids on afternoon captures',font=font(34),fill='white')
    draw.text((28,65),'Cell overlap with the visible first-hit face: green >= 0.80, yellow >= 0.50, red < 0.50.',font=font(22),fill='#cfdbe6')
    for ri,e in enumerate(es):
        src=Image.open(e['variants']['original']['image']).convert('RGB')
        frame=Path(e['frame'])
        with np.load(frame/'labels.npz') as f:
            ids=f['face_id']
        counts=np.bincount(ids.ravel())
        yy,xx=np.nonzero(ids)
        x0,x1=max(0,int(xx.min()-5)),min(src.width,int(xx.max()+6))
        y0,y1=max(0,int(yy.min()-5)),min(src.height,int(yy.max()+6))
        y=117+520*ri
        for i,(label,root) in enumerate([('Baseline',a.baseline),('Guarded appearance',a.candidate)]):
            folder=root/'original'/e['id']
            painted,stats=draw_grid(src,folder,ids,counts)
            cropped=painted.crop((x0,y0,x1,y1))
            cropped.thumbnail((968,423),Image.Resampling.LANCZOS)
            x=20+i*996
            draw.text((x,y),f"{e['layout'].replace('front-','').replace('-',' ')}   |   {label}",font=font(25),fill='white')
            canvas.paste(cropped,(x+(968-cropped.width)//2,y+40))
            score=read(folder/'case.json')['score']['geometry']['strict']
            draw.text((x,y+474),f"{stats[2]} / {stats[0]} selected-chart cells at 0.80 IoU  |  {score['correct']} correct, {score['extras']} extras",font=font(19),fill='#d7e3ec')
    a.out.parent.mkdir(parents=True,exist_ok=True)
    canvas.save(a.out,optimize=True)
