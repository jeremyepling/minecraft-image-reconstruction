"""Factorial test of retaining the existing source compass and ownership after a harmonic refit."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
from pathlib import Path
from shutil import copyfile, copytree
from tempfile import TemporaryDirectory
from unittest.mock import patch

import cv2
import numpy as np
from PIL import Image

from benchmark import relative_face_assembly as solver
from benchmark.expanded_baseline import SOURCE, read, save, digest
from benchmark.floating_expanded_run import score_export
from benchmark.floating_selective_replay import assemble_arm, expanded
from engine.geometry import UNIT, project
from runtime.mode import image_only


ARMS = ('keep-compass', 'keep-owner', 'keep-both', 'area-owner', 'compass-area-owner')
SIZE_ARM = 'compass-area-owner-size'
ARTIFACTS = ('charts.json','assembly.json','oriented-charts.json','reconstruction.zip','aligned-placements.json.gz')


def measured_area(group, charts, shape, *, only_verified):
    mask = np.zeros(shape, np.uint8)
    for chart_id in group['origins']:
        c = charts.get(chart_id)
        if c is None:
            continue
        allowed = set(map(tuple,c['export_uv'])) if 'export_uv' in c else None
        uv = [(v['u'],v['v']) for v in c['cells'] if (not only_verified or not v.get('fallback')) and
              (allowed is None or (v['u'],v['v']) in allowed)]
        if not uv:
            continue
        polys = project(np.asarray(c['H']),np.array(uv)[:, None]+UNIT)
        for quad in polys:
            if np.isfinite(quad).all() and abs(quad).max()<1e6:
                cv2.fillConvexPoly(mask,np.rint(quad).astype(np.int32),1)
    return int(mask.sum())


def anchored_group(original_factory, original_ids, changed, visible_charts=None, shape=None, size_check=None):
    def factory(base):
        ordinary = original_factory(base)
        def assemble(charts, **kwargs):
            result = ordinary(charts, **kwargs)
            groups = result['groups']
            if not groups or set(groups[0]['origins']) & (original_ids | changed):
                return result
            # The new largest group contains neither an incumbent member nor a
            # newly corroborated chart. Retain the component containing the refitted owner.
            eligible = [g for g in groups if set(g['origins']) & original_ids & changed]
            if eligible:
                target = eligible[0]
                if visible_charts is not None and not (set(target['origins']) | set(groups[0]['origins'])) <= visible_charts.keys():
                    return result
                if visible_charts is not None and measured_area(target,visible_charts,shape,only_verified=True) < measured_area(
                        groups[0],visible_charts,shape,only_verified=False):
                    return result
                if size_check is not None and not size_check(set(target['origins']) & original_ids & changed):
                    return result
                result['groups'] = [target]+[g for g in groups if g is not target]
            return result
        return assemble
    return factory


def run(job):
    args, entry = job
    cid = entry['id']
    baseline = args.baseline/'original'/cid
    base = args.fitted/'harmonic/original'/cid
    changes = read(args.fitted/'predictions'/f'{cid}.json')['charts']
    affected = {key for key,v in changes.items() if v['selected'] is not None}
    with image_only():
        source_charts = read(baseline/'charts.json')['charts']
        walls = [c for c in source_charts if c['cells'] and c.get('normal_camera') is not None and abs(c['normal_camera'][1])<.67]
        anchor = max(walls,key=lambda c:(len(c['cells']),c.get('confidence',0),c['id']))['id'] if walls else None
        original_ids = set(read(baseline/'assembly.json')['selected'])
        packet = read(base/'charts.json')
        planes = read(baseline/'source-handoff/surfaces.json')['planes']
        rgb = np.asarray(Image.open(entry['variants']['original']['image']).convert('RGB')) if affected else None
    row = read(base/'case.json')
    for arm in args.arms:
        dst = args.out/arm/'original'/cid
        dst.parent.mkdir(parents=True,exist_ok=True)
        if not affected:
            dst.mkdir(exist_ok=True)
            for name in ARTIFACTS:
                copyfile(base/name,dst/name)
            save(dst/'case.json',dict(row,arm=arm,carried_forward=True))
            continue
        with image_only(), ExitStack() as stack, TemporaryDirectory(dir=dst.parent) as tmp:
            if arm in ('keep-compass','keep-both','compass-area-owner',SIZE_ARM):
                stack.enter_context(patch.object(solver,'oriented',lambda charts:solver._walls(charts,anchor_id=anchor)))
            size_log = {}
            if arm in ('keep-owner','keep-both','area-owner','compass-area-owner',SIZE_ARM):
                by_id = {c['id']:c for c in packet['charts']} if 'area-owner' in arm else None
                def check_sizes(ids):
                    from benchmark.floating_owner_size_guard import scale_evidence
                    for key in sorted(ids):
                        if key not in size_log:
                            size_log[key] = scale_evidence(by_id[key], rgb)
                    return all(size_log[key]['accepted'] for key in ids)
                stack.enter_context(patch.object(expanded,'with_visible_export',
                    anchored_group(expanded.with_visible_export, original_ids, affected, by_id, rgb.shape[:2],
                                   check_sizes if arm == SIZE_ARM else None)))
            temp=Path(tmp)/'export'
            assembly=assemble_arm(packet,planes,rgb,{},2.5,temp,save_trace=True)
            copyfile(base/'charts.json',temp/'charts.json')
            copytree(temp,dst,dirs_exist_ok=True)
            if arm == SIZE_ARM:
                save(dst/'size-evidence.json',size_log)
        score,aligned=score_export(entry,dst/'reconstruction.zip',assembly)
        save(dst/'aligned-placements.json.gz',[[*k,b] for k,b in sorted(aligned.items())])
        stages=dict(row['stages'],selected_charts=len(assembly['selected']),recorded_joins=len(assembly['joins']),
                    oriented_charts=len(read(dst/'oriented-charts.json')['charts']))
        save(dst/'case.json',dict(row,arm=arm,score=score,stages=stages,assembly_sha256=digest(dst/'assembly.json'),
             oriented_charts_sha256=digest(dst/'oriented-charts.json'),carried_forward=False))
        print(cid,arm,assembly['selected'],score['registration_status'],score['geometry']['strict'],flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--fixtures',type=Path,required=True)
    p.add_argument('--baseline',type=Path,default=SOURCE/'front100-expanded-split-border-20261128')
    p.add_argument('--fitted',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--arms',nargs='+',choices=(*ARMS,SIZE_ARM),default=ARMS)
    p.add_argument('--workers',type=int,default=4)
    p.add_argument('--frame',nargs='+')
    args=p.parse_args()
    cv2.setNumThreads(1)
    for arm in args.arms:
        (args.out/arm).mkdir(parents=True,exist_ok=True)
        copyfile(args.fixtures,args.out/arm/'fixtures.json')
    entries=read(args.fixtures)['cases']
    jobs=[(args,e) for e in entries if not args.frame or e['id'] in args.frame]
    with ProcessPoolExecutor(args.workers) as pool:
        list(pool.map(run,jobs))
