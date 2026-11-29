"""Mark actual source samples in two chart-offset checks."""
import argparse
import gzip
import json
from pathlib import Path

import numpy as np
from PIL import Image,ImageDraw,ImageFont

from benchmark.floating_close_wall_depth import read,sha
from benchmark.floating_depth_chart_confirmation import source_points


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('bank',type=Path)
    p.add_argument('review',type=Path)
    args=p.parse_args()
    trace=read(args.review/'chart-trace.json')
    with gzip.open(args.review/'confirmation.json.gz','rt') as file:
        confirmation={r['id']:r for r in json.load(file)['cases']}
    canvas=Image.new('RGB',(1080,860),'#182026')
    pen=ImageDraw.Draw(canvas)
    font=ImageFont.load_default(size=22)
    small=ImageFont.load_default(size=16)
    pen.text((24,18),'Does the photographed donor wall occupy the same plane?',font=font,fill='white')
    pen.text((24,53),'Blue dots mark anchor grid witnesses. Gold dots mark donor grid witnesses.',font=small,fill='#c9d3db')
    for idx,number in enumerate(('080','050')):
        row=next(r for r in trace['rows'] if r['id'].startswith('front-'+number) and r['group']=='afternoon-full')
        group=args.bank/'guard-afternoon-full/appearance'
        case=next(c for c in read(group/'fixtures.json')['cases'] if c['id']==row['id'])
        src=Path(case['variants']['original']['image'])
        if sha(src)!=case['rgb_sha256']:
            raise ValueError(src)
        charts={c['id']:c for c in read(group/'original'/row['id']/'oriented-charts.json')['charts']}
        with Image.open(src) as im:
            img=im.convert('RGB')
        color=ImageDraw.Draw(img)
        for chart,style in ((row['anchor_chart'],'#39afff'),(row['donor_chart'],'#ffd34e')):
            pts=source_points(charts[chart],np.eye(3))[0]
            for x,y in pts:
                color.ellipse((x-3,y-3,x+3,y+3),fill=style)
        # Crop to the visible chart witnesses, with context in each direction.
        pts=np.concatenate([source_points(charts[c],np.eye(3))[0] for c in (row['anchor_chart'],row['donor_chart'])])
        lo=np.maximum(0,np.floor(pts.min(0)-50).astype(int))
        hi=np.minimum(img.size,np.ceil(pts.max(0)+50).astype(int))
        extent=hi-lo
        extent[0]=max(extent[0],int(np.ceil(extent[1]*720/305)))
        extent[1]=max(extent[1],int(np.ceil(extent[0]*305/720)))
        extent=np.minimum(extent,img.size)
        start=np.clip((lo+hi-extent)//2,0,np.array(img.size)-extent)
        cropped=img.crop((*start,*(start+extent))).resize((720,305),Image.Resampling.LANCZOS)
        top=105+idx*365
        canvas.paste(cropped, (24,top+(310-cropped.height)//2))
        name='Gabled Hall 080' if idx==0 else 'Observatory 050'
        pred=confirmation[row['id']]['models']['da3']['estimates'][row['donor_chart']]['delta']
        text=[name+' · afternoon', 'Recorded wall planes',f"z = {row['anchor']['coordinate']:.0f} and z = {row['donor']['coordinate']:.0f}",
              f"DA3 estimated offset {pred:+.2f} blocks", 'Source-grid scale from the blue anchor']
        for line,offset in zip(text,(30,85,112,167,195)):
            pen.text((750,top+offset),line,font=font if offset==30 else small,fill='white' if offset in (30,112,167) else '#aabac6')
    canvas.save(args.review/'chart-witnesses.jpg',quality=91,optimize=True)


if __name__=='__main__':
    main()
