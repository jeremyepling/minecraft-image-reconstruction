"""Draw source-aligned masks and selected grid outlines for the two accepted controls."""
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from benchmark.expanded_baseline import read
from benchmark.floating_depth_split_transfer import OUT, cases
from benchmark.floating_depth_transfer_results import REVIEW
from engine.geometry import project, UNIT

COLORS=np.asarray([(250,114,70),(75,193,255),(187,118,242),(108,223,161),(245,202,92)])
FONT=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',20)
SMALL=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',16)


def image(entry):
    key=entry['id']
    root=OUT/key
    rgb=np.asarray(Image.open(entry['variants']['original']['image']).convert('RGB'))
    label=np.load(root/'local.npz')['labels']
    y,x=np.where(label>0)
    crop=(max(0,x.min()-32),max(0,y.min()-32),min(rgb.shape[1],x.max()+33),min(rgb.shape[0],y.max()+33))
    guard=read(root/'guard.json')
    cell=read(root/'source.json')['chart_id']
    arm=guard['choice']
    old=read(root/'baseline/score.json')
    new=read(root/arm/'score.json')
    result=Image.new('RGB',(1440,420),'#172127')
    draw=ImageDraw.Draw(result)
    draw.text((12,8),key.replace('-full-afternoon',' · afternoon').replace('front-','Front '),font=FONT,fill='white')
    titles=('Original screenshot','DA3 local planes','Selected parent grid','Selected refitted grid')
    for col,title in enumerate(titles):
        pic=rgb.copy()
        if col==1:
            for k in np.unique(label[label>0]):
                mask=label==k
                pic[mask]=(.53*pic[mask]+.47*COLORS[(k-1)%len(COLORS)]).astype('B')
                edges=cv2.morphologyEx(mask.astype('B'),cv2.MORPH_GRADIENT,np.ones((3,3),'B')).astype(bool)
                pic[edges]=243
        elif col>=2:
            directory=root/('baseline' if col==2 else arm)/'export'
            ids=read(directory/'assembly.json')['selected']
            charts=read(directory/'oriented-charts.json')['charts']
            for chart in charts:
                if chart['id'] not in ids or chart['id'].split('~p')[0]!=cell:
                    continue
                allowed=set(map(tuple,chart['export_uv'])) if 'export_uv' in chart else None
                h=np.asarray(chart['H'])
                polygons=[np.rint(project(h,UNIT+[c['u'],c['v']])).astype('i') for c in chart['cells']
                          if allowed is None or (c['u'],c['v']) in allowed]
                cv2.polylines(pic,polygons,True,(75,238,190),2,cv2.LINE_AA)
        tile=Image.fromarray(pic).crop(crop)
        tile.thumbnail((346,305))
        result.paste(tile,(col*360+(360-tile.width)//2,77+(305-tile.height)//2))
        draw.text((col*360+9,49),title,fill='#f2f5f6',font=SMALL)
    og,ng=old['geometry']['strict'],new['geometry']['strict']
    draw.text((12,386),f"Verified full-face witnesses {guard['incumbent_witnesses']} → {guard['trials'][arm]['witnesses']}   |   Correct {og['correct']} → {ng['correct']}   |   Extras {og['extras']} → {ng['extras']}",fill='#e9eeee',font=FONT)
    return result


if __name__=='__main__':
    frames=[e for _,e in cases(True) if e['id'].startswith(('front-036-','front-054-'))]
    result=Image.new('RGB',(1440,840),'#172127')
    for i,entry in enumerate(frames):
        result.paste(image(entry),(0,i*420))
    dest=REVIEW/'labeled'
    dest.mkdir(parents=True,exist_ok=True)
    result.save(dest/'observatory-036-water-tower-054-depth-and-selected-grids.jpg',quality=92)
