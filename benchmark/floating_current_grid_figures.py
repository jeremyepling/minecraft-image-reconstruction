"""Render labeled, registered wall evidence on identical native source crops."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
from benchmark.expanded_baseline import read
from benchmark.floating_current_grid_audit import REVIEW
from benchmark.floating_current_grid_factorial import selection

PALETTE = np.asarray([[0,0,0],[225,77,64],[236,171,43],[63,145,237],[43,192,124]],dtype=np.uint8)
LABELS = ('No chart cell','Offered, excluded from component','Selected, no matching written block',
          'Written at photographed block')
ARMS = (('source','Current Appearance Grid'),('membership','Correct membership only'),
        ('chart-bundle','Correct grid on source charts'),('exact-in-observed-masks','Reference walls inside source masks'))


def font(size,bold=False):
    for name in (('C:/Windows/Fonts/segoeuib.ttf' if bold else 'C:/Windows/Fonts/segoeui.ttf'),
                 ('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')):
        try:
            return ImageFont.truetype(name,size)
        except OSError:
            pass
    return ImageFont.load_default()


def render(record,entry):
    with Image.open(entry['variants']['original']['image']) as image:
        rgb=np.asarray(image.convert('RGB'))
    with np.load(Path(entry['frame'])/'labels.npz',allow_pickle=False) as labels:
        owners=labels['face_id']
    obj=read(Path(entry['frame'])/'labels.json')
    kinds={b['id']:b.get('geometry_kind','full_cube') for b in obj['blocks']}
    walls=[f['id'] for f in obj['faces'] if not f['normal_world'][1] and kinds[f['block']]=='full_cube']
    ys,xs=np.nonzero(np.isin(owners,walls))
    crop=(max(0,int(xs.min())-18),max(0,int(ys.min())-18),min(rgb.shape[1],int(xs.max())+19),min(rgb.shape[0],int(ys.max())+19))
    width,height=1180,1028
    sheet=Image.new('RGB',(width,height),'#141a20')
    d=ImageDraw.Draw(sheet)
    label=entry['id']
    d.text((24,15),label,fill='white',font=font(29,True))
    d.text((24,59),'First-hit wall faces on the same screenshot',fill='#c4cdd4',font=font(19))
    for i,label in enumerate(LABELS):
        x=24+(i%2)*570
        y=94+(i//2)*29
        d.rectangle((x,y+4,x+17,y+21),fill=tuple(PALETTE[i+1]))
        d.text((x+27,y),label,fill='white',font=font(17))
    for i,(arm,title) in enumerate(ARMS):
        rec=record['arms'][arm]
        sets=rec['face_sets']
        lut=np.zeros(int(owners.max())+1,np.uint8)
        for winding,ids in enumerate([walls,sets['offered'],sets['selected'],sets['registered']],1):
            lut[ids]=winding
        category=lut[owners]
        col=PALETTE[category]
        pixels=rgb.copy()
        valid=category>0
        pixels[valid]=np.round(.56*rgb[valid]+.44*col[valid]).astype(np.uint8)
        img=Image.fromarray(pixels).crop(crop)
        x=22+(i%2)*578
        y=163+(i//2)*426
        d.rectangle((x,y,x+560,y+406),fill='#202830')
        d.text((x+12,y+8),title,fill='white',font=font(19,True))
        fit=ImageOps.contain(img,(536,302),Image.Resampling.LANCZOS)
        sheet.paste(fit,(x+12+(536-fit.width)//2,y+43+(302-fit.height)//2))
        stage=rec['stages']
        score=rec['score']['geometry']['strict']
        d.text((x+12,y+353),f"{stage['offered']:,} offered faces   ·   {stage['registered_to_photographed_block']:,} written at owner",fill='#cfdae2',font=font(16))
        d.text((x+12,y+379),f"{score['correct']:,} correct   /   {score['missed']:,} missed   /   {score['extras']:,} extra blocks",fill='white',font=font(16))
    target=REVIEW/'labeled'/(entry['id']+'-wall-grid-ownership.jpg')
    target.parent.mkdir(parents=True,exist_ok=True)
    sheet.save(target,quality=90,optimize=True)


if __name__=='__main__':
    for transfer,names in ((False,('test-twinspire3-earth-low-left','validation-cloister3-earth-low-left',
                                     'validation-cloister1-earth-high-right')),
                           (True,('front-075-portico-full-afternoon','front-080-gabled-hall-full-afternoon',
                                  'front-081-crane-full-afternoon'))):
        data=read(REVIEW/('transfer.json.gz' if transfer else 'paired.json.gz'))
        rows={r['id']:r for r in data['rows']}
        _,entries=selection(transfer)
        for e in entries:
            if e['id'] in names:
                render(rows[e['id']],e)
