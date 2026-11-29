"""Add matched, source-only split exports to the frozen wall-grid option bank."""

import argparse
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference
from benchmark.floating_appearance_join_replay import native_reference
from benchmark.floating_candidate_bank import (chart_features, native_lookup, native_votes, source_root, vector)
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import native_mask
from benchmark.mask_blocks import decoded_pack


SOURCE_ARMS = ('da3', 'local', 'sam2')


def fixtures(runs):
    root = runs / 'floating-grid-headroom-round/grid-bank'
    return {row['id']: row for cohort in ('noon','new-layouts','additional-views','afternoon-full')
            for row in read(root/f'guard-{cohort}'/'appearance/fixtures.json')['cases']}


def package(folder):
    score, pack = read(folder/'score.json'), folder/'export/reconstruction.zip'
    if score['pack_sha256'] != digest(pack):
        raise ValueError(f'Changed split package: {pack}')
    charts = read(folder/'export/oriented-charts.json')['charts']
    assembly = read(folder/'export/assembly.json')
    return score, pack, charts, assembly


def summarize(parts, gray, mask):
    groups = [chart_features(part,gray,mask) for part in parts]
    sizes = [part['count'] for part in groups]
    total = sum(sizes)
    if not total:
        return dict(verified=0.,confidence=0.,edge=0.,pairs=0.,count=0)
    return dict(count=total,**{name:float(np.average([part[name] for part in groups],weights=sizes))
                               for name in ('verified','confidence','edge','pairs')})


def add_options(row, case, runs, directory):
    base_dir = directory/'baseline'
    if not (base_dir/'score.json').is_file():
        return
    source = Path(case['variants']['original']['image'])
    proposal = read(directory/'source.json')
    base_receipt, base_pack, base_charts, base_ass = package(base_dir)
    if digest(source) != row['source'] or base_receipt['source_sha256'] != row['source']:
        raise ValueError(f'Changed split source: {source}')
    options = [(arm,folder) for arm in SOURCE_ARMS if
               (folder:=directory/arm/'score.json').is_file() and read(folder).get('modified')]
    for suffix in ('refit','grid'):
        for arm in SOURCE_ARMS:
            folder=directory/f'{arm}-{suffix}'/'score.json'
            if folder.is_file() and read(folder).get('modified'):
                options.append((f'{arm}-{suffix}',folder))
    if not options:
        return
    reference = load_reference(case)
    current, before = score_export(case,base_pack,base_ass,reference=reference)
    if any(value != row['baseline'][name] for name,value in current.items() if name!='pack_sha256'):
        raise ValueError(f'Split baseline has changed: {directory.name}')
    raw = read(base_dir/'option.json.gz')['charts']
    cid = proposal.get('chart_id',proposal.get('chart'))
    if not isinstance(cid,str):
        raise ValueError(f'Split receiver ID missing: {directory.name}')
    original = next(c for c in raw if c['id']==cid)
    planes = read(source_root(runs,row['cohort'])/'original'/case['id']/'source-handoff/surfaces.json')['planes']
    with Image.open(source) as image:
        size=image.size
        gray=np.asarray(image.convert('L'),dtype=np.float32)
    gray = cv2.magnitude(cv2.Sobel(gray,-1,1,0)/4.,cv2.Sobel(gray,-1,0,1)/4.)
    mask = native_mask(next(p for p in planes if p['id']==cid),size)
    base_features = summarize([original],gray,mask)
    observed = native_reference(case,reference)
    current_blocks=decoded_pack(base_pack)
    original_cells = native_lookup(base_charts,base_ass['selected_origins'],current_blocks.keys())
    for arm,folder in options:
        manifest, pack, charts, assembly = package(folder.parent)
        if manifest['source_sha256']!=row['source'] or manifest['input_chart_sha256']!=base_receipt['input_chart_sha256']:
            raise ValueError(f'Changed option source: {folder}')
        blocks=decoded_pack(pack)
        if blocks==current_blocks:
            continue
        variants=read(folder.parent/'option.json.gz')['charts']
        parts = [p for p in variants if p['id']==cid or p['id'].startswith(cid+'~p')]
        source_features = summarize(parts,gray,mask)
        features = vector(base_features,source_features,(base_ass['selected_origins'],current_blocks,base_ass),assembly,cid)
        features['kept_chart']=int(any(p['id'] in assembly['selected_origins'] for p in parts))
        scored, after = score_export(case,pack,assembly,reference=reference)
        gained, lost = (after.keys()-before.keys())&reference.truth.keys(), (before.keys()-after.keys())&reference.truth.keys()
        cells=native_lookup(charts,assembly['selected_origins'],blocks.keys())
        paired=dict(gained=len(gained),lost=len(lost),
                    gain_native=native_votes(cells,scored,gained,reference,observed),
                    loss_native=native_votes(original_cells,current,lost,reference,observed))
        row['options'].append(dict(name='surface '+arm,features=features,score=scored,paired=paired,decoded_changed=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('bank','runs','splits','out'):
        parser.add_argument(name,type=Path)
    args=parser.parse_args()
    rows=read(args.bank)
    cases=fixtures(args.runs)
    cv2.setNumThreads(1)
    for row in rows['rows']:
        old=len(row['options'])
        add_options(row,cases[row['id']],args.runs,args.splits/row['id'])
        if len(row['options'])!=old:
            print(row['id'],len(row['options'])-old,flush=True)
    save(args.out,rows)


if __name__=='__main__':
    main()
