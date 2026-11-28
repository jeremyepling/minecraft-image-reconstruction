"""Replay source-only texture-period options and evaluate their first-hit footprints after export."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from shutil import copyfile, copytree
from tempfile import TemporaryDirectory
from time import monotonic, sleep

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_wall_rulers import resample
from benchmark.floating_cloud_replay import check_handoff
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import border_filter, native_mask
from benchmark.floating_selective_replay import assemble_arm
from benchmark.front100_single_plane_fit import judge, supported_cells
from benchmark.independent_texture_grid import select_grid
from benchmark.mask_blocks import decoded_pack
from benchmark.full_block_lattice import atlas
from engine.floating_sky import sky_support
from engine.geometry import project, UNIT
from runtime.mode import image_only


def native_counts(quads, ids, areas, *, with_faces=False):
    """Exact native pixel-center polygon vs one visible first-hit face, including spill."""
    counts = {0.5:set(), 0.8:set()}
    sample_count = {0.5:0, 0.8:0}
    for quad in quads:
        if not np.isfinite(quad).all():
            continue
        x0,y0 = np.maximum(0,np.floor(quad.min(0)).astype(int))
        x1,y1 = np.minimum(ids.shape[::-1],np.ceil(quad.max(0)).astype(int))
        if x1<=x0 or y1<=y0:
            continue
        yy,xx = np.ogrid[y0:y1,x0:x1]
        dx,dy = np.roll(quad,-1,axis=0).T-quad.T
        z = dx[:,None,None]*(yy+.5-quad[:,1,None,None])-dy[:,None,None]*(xx+.5-quad[:,0,None,None])
        inside = np.all(z>=-1e-6,axis=0) | np.all(z<=1e-6,axis=0)
        hits, sizes = np.unique(ids[y0:y1,x0:x1][inside],return_counts=True)
        valid = hits>0
        if not valid.any():
            continue
        hits,sizes = hits[valid],sizes[valid]
        overlaps = sizes / (int(inside.sum())+areas[hits]-sizes)
        for cutoff in counts:
            accepted=hits[overlaps>=cutoff]
            counts[cutoff].update(accepted.tolist())
            sample_count[cutoff] += bool(len(accepted))
    if with_faces:
        return counts
    return dict(cells=len(quads), distinct50=len(counts[.5]), distinct80=len(counts[.8]),
                cells50=sample_count[.5],cells80=sample_count[.8])


def run(job):
    entry,root,output,nplanes,local=job
    cap=6000 if local else 1800
    cid=entry['id']
    folder=root/'original'/cid
    dst=output/'original'/cid
    dst.mkdir(parents=True,exist_ok=True)
    cv2.setNumThreads(1)
    deadline=monotonic()+300
    while not (folder/'case.json').exists() and monotonic()<deadline:
        sleep(2)
    base=read(folder/'case.json')
    packet=read(folder/'charts.json')
    assembly0=read(folder/'assembly.json')
    handoff=folder/'source-handoff'
    check_handoff(packet,handoff,entry['rgb_sha256'])
    source=Path(entry['variants']['original']['image'])
    if digest(source)!=entry['rgb_sha256'] or digest(folder/'charts.json')!=base['charts_sha256'] or digest(folder/'reconstruction.zip')!=base['score']['pack_sha256']:
        raise ValueError(f'Unverified inputs for {cid}')
    with image_only():
        rgb=np.array(Image.open(source).convert('RGB'))
        sky=sky_support(Image.fromarray(rgb))
        planes=read(handoff/'surfaces.json')['planes']
        eligible=sorted([p for p in planes if p['support_area']>=1000 and p.get('normal_camera') is not None and abs(p['normal_camera'][1])<.67],key=lambda p:-p['support_area'])[:nplanes]
        old={c['id']:c for c in packet['charts']}
        fitted, logs, supports={}, {}, {}
        for p in eligible:
            pid=p['id']
            # Explicit depth children already have private footprints. Only replace unsplit parents.
            if any(c.startswith(pid+'~p') for c in old):
                continue
            mask=native_mask(p,rgb.shape[1::-1]) & ~sky
            if mask.sum()<1000:
                continue
            chosen, opts, diag=select_grid(rgb,mask,local=local)
            points=np.column_stack(np.nonzero(mask)[::-1])+.5
            if pid in old:
                h0=old[pid]['H']
                s0,proof=judge(np.array(h0),points[::5],mask,rgb,max_cells=cap)
                opts.append(dict(name='incumbent',H=h0,score=s0,proof=proof))
                if chosen and chosen['score']<1.15*s0+.02:
                    chosen=None
            logs[pid]=dict(selected=chosen['name'] if chosen else None,options=opts,periods=diag)
            supports[pid]=mask
            if chosen is None:
                continue
            seed={k:v for k,v in old.get(pid,{}).items() if k not in ('axes','normal_axis','export_uv','export_cells')}
            seed.update(id=pid,method='local-texture-anchors' if local else 'independent-texture-fold',normal_camera=p['normal_camera'],
                        relative_inverse_depth=p['relative_inverse_depth'],cells=[])
            if p.get('quad') is not None:
                seed['surface_quad']=p['quad']
            chart=resample(seed,np.array(chosen['H']),mask,rgb,points)
            if chart['cells']:
                fitted[pid]=border_filter([chart],sky)[0][0]
        after_packet=dict(packet,charts=[fitted.get(c['id'],c) for c in packet['charts']]+[c for pid,c in fitted.items() if pid not in old])
        with TemporaryDirectory(dir=dst.parent) as scratch:
            built=Path(scratch)/'export'
            assembly=assemble_arm(after_packet,planes,rgb,{},2.5,built,save_trace=True)
            copytree(built,dst,dirs_exist_ok=True)
        save(dst/'charts.json',after_packet)
        save(dst/'prediction-options.json', dict(case=cid,hand_sha256=digest(handoff/'surfaces.json'),
             source_sha256=entry['rgb_sha256'], baseline_charts_sha256=base['charts_sha256'], atlas_sha256=atlas().provenance['atlas_sha256'], planes=logs))
    if not fitted and (read(dst/'assembly.json')!=assembly0 or decoded_pack(dst/'reconstruction.zip')!=decoded_pack(folder/'reconstruction.zip')):
        raise AssertionError(f'No-op disagreement on {cid}')
    score,aligned=score_export(entry,dst/'reconstruction.zip',assembly)
    save(dst/'aligned-placements.json.gz',[[*pos,block] for pos,block in sorted(aligned.items())])
    stages=dict(base['stages'],selected_charts=len(assembly['selected']),recorded_joins=len(assembly['joins']),
                oriented_charts=len(read(dst/'oriented-charts.json')['charts']))
    save(dst/'case.json',dict(base,score=score,arm='local-texture-anchors' if local else 'independent-texture-fold',stages=stages,
            charts_sha256=digest(dst/'charts.json'),assembly_sha256=digest(dst/'assembly.json'),
            oriented_charts_sha256=digest(dst/'oriented-charts.json')))
    print(cid,'assembled',list(fitted),score['geometry']['strict'],flush=True)
    # Frozen prediction and decoded export precede any access to the diagnostic maps.
    frame=Path(entry['frame'])
    for key,value in entry['reference_sha256'].items():
        if digest(frame/key)!=value:
            raise ValueError(f'Unverified reference on {cid}')
    with np.load(frame/'labels.npz') as reference:
        ids=reference['face_id']
    areas=np.bincount(ids.ravel())
    for pid, log in logs.items():
        mask=supports[pid]
        points=np.column_stack(np.nonzero(mask)[::-1])[::5]+.5
        for op in log['options']:
            h=np.array(op['H'])
            bins=supported_cells(h,points,mask,max_cells=cap)
            op['native']=native_counts(project(h,bins[:,None,:]+UNIT),ids,areas) if len(bins) else native_counts([],ids,areas)
    save(dst/'option-overlap.json',dict(id=cid,planes=logs,baseline_selected=assembly0['selected'],selected=assembly['selected'],
         before_joins=len(assembly0['joins']),after_joins=len(assembly['joins']),before=base['score'],after=score))
    print(cid,'audited',flush=True)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--baseline',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--case',nargs='+',required=True)
    p.add_argument('--local',action='store_true')
    p.add_argument('--planes',type=int,default=3)
    p.add_argument('--workers',type=int,default=2)
    args=p.parse_args()
    manifest=args.baseline/'fixtures.json'
    args.out.mkdir(parents=True,exist_ok=True)
    copyfile(manifest,args.out/'fixtures.json')
    entries={e['id']:e for e in read(manifest)['cases']}
    chosen=list(entries) if args.case==['all'] else args.case
    jobs=[(entries[c],args.baseline,args.out,args.planes,args.local) for c in chosen]
    if args.workers==1:
        for job in jobs:
            run(job)
    else:
        with ProcessPoolExecutor(args.workers) as pool:
            list(pool.map(run,jobs))

if __name__=='__main__':
    main()
