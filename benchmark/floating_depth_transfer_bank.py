"""Freeze source-only features, then add native attribution and decoded independent scores."""
from concurrent.futures import ProcessPoolExecutor
import argparse

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import read, save
from benchmark.floating_depth_chooser import vector, native_lookup, summarize
from benchmark.floating_package_rechecks import native_mask
from benchmark.floating_depth_split_transfer import ARMS, OUT, cases
from benchmark.floating_plane_split_proposals import source_inputs
from benchmark.floating_plane_source_choice import witnesses
from benchmark.mask_blocks import decoded_pack


def retained(old, new, old_cells, after, parent):
    """Check exported neighbor IDs and positions under a shared integer origin change."""
    others = set(old['selected_origins']) - {parent}
    if others - new['selected_origins'].keys():
        return False
    translations = {tuple(np.array(new['selected_origins'][key])-old['selected_origins'][key])
                    for key in others}
    if len(translations)>1:
        return False
    if not translations:
        return True
    dx,dy,dz = translations.pop()
    return all(after.get((x+dx,y+dy,z+dz))==cell['block'] for (x,y,z),cell in old_cells.items()
               if cell['chart'] in others)


def frame(job):
    cohort, entry = job
    key = entry['id']
    root = OUT/key
    cache = root/'decision-bank.json.gz'
    if cache.is_file():
        return read(cache)
    verified = read(root/'verified.json')
    assert verified['decoded_identical']
    source = read(root/'source.json')
    parent = source['chart_id']
    selected = read(root/'guard.json')
    score = read(root/'baseline/score.json')
    original = read(root/'baseline/export/assembly.json')
    baseline = dict(score,exported=original['size'])
    stage = dict(receiver=bool(parent),partition=bool(read(root/'local/score.json').get('modified')),
                 refits=len(selected['trials']['local-refit']['refits']), signed=bool(read(root/'local-signed/score.json').get('modified')),
                 selected_refit=bool(set(selected['trials']['local-refit']['refits']) & set(selected['trials']['local-refit']['selected'])),
                 guard=selected['choice']!='baseline',status=score['registration'], selected=len(original['selected']))
    family=entry['family']
    if cohort in ('native','native-extra'):
        family=key.removeprefix(cohort+'-').split('-')[1].replace('_','-')
    row = dict(id=key,cohort=cohort,family=family,layout=entry['layout'],split=entry['split'],
               source=source,reference_sha256=entry['reference_sha256'],dataset_sha256=entry['dataset_manifest_sha256'],
               verification=verified, stage=stage, original_witnesses=selected['incumbent_witnesses'], guard=selected['choice'],
               options=[], baseline=baseline, arms={a:read(root/a/'score.json') for a in ARMS[1:]})
    if not stage['partition']:
        save(cache,row)
        return row
    if cohort in ('shapes','native','native-extra'):
        from benchmark.floating_depth_split_shapes import inputs
    else:
        inputs=source_inputs
    image,_,_,packet,planes=inputs(cohort,entry)
    with Image.open(image) as rgb:
        gray=np.asarray(rgb.convert('L'),dtype=np.float32)
        size=rgb.size
    gray=cv2.magnitude(cv2.Sobel(gray,-1,1,0)/4.,cv2.Sobel(gray,-1,0,1)/4.)
    mask=native_mask(next(p for p in planes if p['id']==parent),size)
    old=next(c for c in packet['charts'] if c['id']==parent)
    orig_features=summarize([old],gray,mask)
    basepack=decoded_pack(root/'baseline/export/reconstruction.zip')
    oldcharts=read(root/'baseline/export/oriented-charts.json')['charts']
    cells=native_lookup(oldcharts,original['selected_origins'],basepack.keys())
    for xyz,c in cells.items():
        c['block']=basepack[xyz]
    paired=read(root/'placement-provenance.json')
    for arm in ARMS[1:]:
        if not row['arms'][arm]['modified']:
            continue
        path=root/arm
        ass=read(path/'export/assembly.json')
        blocks=decoded_pack(path/'export/reconstruction.zip')
        if blocks==basepack and ass['orientation']==original['orientation']:
            continue
        parts=[c for c in read(path/'option.json.gz')['charts'] if c['id'].startswith(parent+'~p')]
        features=vector(orig_features,summarize(parts,gray,mask),(original['selected_origins'],basepack,original),ass,parent)
        features['kept_chart']=int(any(c['id'] in ass['selected_origins'] for c in parts))
        preserved=retained(original,ass,cells,blocks,parent)
        # The parent chart is the changed handoff; keep every other accepted wall fixed.
        features['anchor_cell_fraction']=float(preserved)
        z=paired[arm]
        uv=read(path/'export/oriented-charts.json')['charts']
        row['options'].append(dict(name=arm,features=features,neighbors_preserved=preserved,
            witnesses=witnesses(ass,uv,parent),score=dict(row['arms'][arm],exported=ass['size']),
            paired=dict(gained=sum(z['gained'].values()),lost=sum(z['lost'].values()),gain_native=z['gained'],
                        loss_native=z['lost'],added=z['extra_added'],removed=z['extra_removed'])))
    save(cache,row)
    return row


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--set',choices=('v1','afternoon','shapes','native','native-extra'),required=True)
    p.add_argument('--workers',type=int,default=4)
    cfg=p.parse_args()
    jobs=cases(cfg.set=='afternoon',cfg.set=='shapes',cfg.set if cfg.set.startswith('native') else None)
    with ProcessPoolExecutor(cfg.workers) as pool:
        rows=list(pool.map(frame,jobs,chunksize=1))
    save(OUT/(cfg.set+'-bank.json.gz'),rows)
