"""Create compact receipts and native-source visual evidence for the plane proposal round."""
from functools import lru_cache
from pathlib import Path
import argparse
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from benchmark.expanded_baseline import WORKTREES,SOURCE,read,save,digest
from benchmark.floating_plane_split_proposals import OUT,BANK,cases,DEBUG
from benchmark.mask_blocks import decoded_pack
from benchmark.typed_structures import overlap

REVIEW=Path(__file__).resolve().parent/'reviews/floating-plane-proposals'
ARMS=['baseline','da3','local','sam2','da3-refit','local-refit','sam2-refit','local-signed','sam2-signed',
      'da3-signed','local-refit-lift','sam2-refit-lift','exact','exact-zero','exact-depth','source-choice']
PACKAGES={'noon':'noon','new-layouts':'layouts','additional-views':'additional-views','afternoon-full':'afternoon'}

@lru_cache(maxsize=8)
def archive(cohort):
    base=SOURCE/'floating-grid-depth-next-round/atlas'
    fixed='fixed-'+PACKAGES[cohort]
    combined='combined-'+cohort
    rows={}
    for key in (fixed,combined):
        path=base/key/'results.json.gz'
        if path.exists():
            rows.update({r['id']:(key,r['trials']['projected-consensus']) for r in read(path)['cases']})
    return rows

def verify_noop(group,entry):
    name=entry['id']
    key,r=archive(group)[name]
    projected=SOURCE/'floating-grid-depth-next-round/atlas'/key/'projected-consensus'/name/'reconstruction.zip'
    guard=WORKTREES/'floating-independent-depth-full-guard/runs/idguard-final'/group/name
    receipt=read(guard/'receipt.json')
    if r['changed']:
        expected=projected
    elif receipt['arms']['coplanar-anchor-budget']['accepted']:
        expected=guard/'coplanar-anchor-budget/reconstruction.zip'
    elif receipt['current_attach']:
        expected=SOURCE/'floating-appearance-grid-promotion/anchored-replay-integrity'/group/name/'reconstruction.zip'
    else:
        expected=BANK/('guard-'+group)/'appearance/original'/name/'reconstruction.zip'
    assert digest(expected)==r['score']['pack_sha256']
    actual=OUT/name/'baseline/export/reconstruction.zip'
    assert decoded_pack(actual)==decoded_pack(expected),(entry['id'],'decode mismatch')
    return dict(published_pack_sha256=digest(expected),fresh_pack_sha256=digest(actual),decoded_identical=True)

def entry_record(group,entry,arms):
    folder=OUT/entry['id']
    payload=dict(id=entry['id'],group=group,source=read(folder/'source.json'),scores={},
                 verified=verify_noop(group,entry))
    for k in ('local.json','sam2.json','placement-provenance.json','mask-metrics.json','source-choice.json',
              'source-choice-local.json'):
        if (folder/k).exists():
            payload[k.removesuffix('.json')]=read(folder/k)
    for arm in arms:
        selected=arm
        if arm.startswith('source-choice'):
            selected=read(folder/(arm+'.json'))['choice']
        row=read(folder/selected/'score.json')
        record={k:row.get(k) for k in ('modified','choice','source_sha256','input_chart_sha256','option_sha256',
                 'pack_sha256','accepted','selected','joins','registration','geometry','scores')}
        record['selected_arm']=selected
        record['option_sha256']=digest(folder/selected/'option.json.gz')
        lift=folder/selected/'lift-trace.json'
        if lift.is_file():
            record['lift_trace']=read(lift)
        if arm.endswith('-signed') and record['accepted'] is None:
            record['accepted']=read(folder/selected/'option.json.gz')['cell_assignments']
        payload['scores'][arm]=record
    return payload

def summaries(rows):
    scores={}
    for arm in rows[0]['scores']:
        result={}
        for typ in ('geometry','scores'):
            result[typ]={}
            for mode in ('strict','facade'):
                counts=[sum(r['scores'][arm][typ][mode][k] for r in rows) for k in ('correct','missed','extras')]
                result[typ][mode]=overlap(*counts)
        scores[arm]=result
    return scores

def sheet(entry):
    out=OUT/entry['id']
    rgb=np.array(Image.open(entry['variants']['original']['image']).convert('RGB'))
    truth=np.load(out/'exact.npz')['labels']
    mask=np.load(out/'da3.npz')['labels']>0
    y,x=np.where(mask)
    box=(max(0,x.min()-24),max(0,y.min()-24),min(rgb.shape[1],x.max()+25),min(rgb.shape[0],y.max()+25))
    rng=np.random.default_rng(42)
    colors=rng.uniform(40,250,(int(truth.max())+1,3))
    colors[0]=[18,20,24]
    canvas=Image.new('RGB',(1280,860),'#15202a')
    draw=ImageDraw.Draw(canvas)
    font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',20)
    snames=[('Source screenshot',None),('Native first-hit plane ownership','exact'),
            ('DA3 local plane fits','local'),('SAM 2.1 tiny point prompts','sam2')]
    for i,(title,method) in enumerate(snames):
        pix=rgb.copy()
        if method:
            lab=np.load(out/(method+'.npz'))['labels']
            for k in np.unique(lab[lab>0]):
                reg=lab==k
                owner=np.bincount(truth[reg].astype(int)).argmax()
                pix[reg]=np.uint8(.51*pix[reg]+.49*colors[owner])
                edges=cv2.morphologyEx(reg.astype('B'),cv2.MORPH_GRADIENT,np.ones((3,3),'B')).astype(bool)
                pix[edges]=[250,245,235]
        tile=Image.fromarray(pix).crop(box)
        tile.thumbnail((624,380))
        x0=(i%2)*640+8
        y0=(i//2)*430+6
        draw.text((x0,y0),title,font=font,fill='white')
        canvas.paste(tile,(x0+(624-tile.width)//2,y0+34+(380-tile.height)//2))
    canvas.save(REVIEW/'terrace-060-plane-masks.jpg',quality=91)

if __name__=='__main__':
    opt=argparse.ArgumentParser()
    opt.add_argument('--full-noon',action='store_true')
    args=opt.parse_args()
    REVIEW.mkdir(parents=True,exist_ok=True)
    if args.full_noon:
        jobs=[('noon',e) for e in read(BANK/'guard-noon/appearance/fixtures.json')['cases']]
        rows=[entry_record(g,e,['baseline','local-refit','source-choice-local']) for g,e in jobs]
        save(REVIEW/'noon.json.gz',rows)
        save(REVIEW/'noon-summary.json',summaries(rows))
    else:
        jobs=cases()
        rows=[entry_record(g,e,ARMS+(['exact-refit'] if e['id'] in DEBUG else [])) for g,e in jobs]
        common=[dict(r,scores={a:r['scores'][a] for a in ARMS}) for r in rows]
        save(REVIEW/'pilot.json.gz',rows)
        save(REVIEW/'pilot-summary.json',{name:summaries(sub) for name,sub in [
             ('pilot',common),('debug',[r for r in common if r['id'] in DEBUG]),
             ('transfer',[r for r in common if r['id'] not in DEBUG])]})
        sheet(next(e for _,e in jobs if e['id'].startswith('front-060')))
