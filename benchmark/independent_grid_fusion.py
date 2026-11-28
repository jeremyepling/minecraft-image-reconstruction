"""Combine frozen image-only proposal banks, compare verified-footprint policies through real assembly."""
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
from benchmark.front100_single_plane_fit import judge, refine, template_proposals
from benchmark.mask_blocks import decoded_pack
from engine.floating_sky import sky_support
from runtime.mode import image_only
from benchmark.texture_grid_support import coherent_with, empirical_cells


def confirmed_footprint(chart, policy, rgb=None):
    """Keep cells with direct sprite evidence, optionally extending within nearby observed support."""
    if policy=='all' or not chart['cells']:
        return chart
    cells=chart['cells']
    confirmed={(c['u'],c['v']) for c in cells if not c.get('fallback')}
    occupied={(c['u'],c['v']) for c in cells}
    if policy=='appearance':
        keep=empirical_cells(chart,rgb)
    elif policy=='nearby':
        keep=set(confirmed)
        for u,v in occupied-confirmed:
            coords={(u+i,v+j) for i in range(-2,3) for j in range(-2,3)}
            within=coords&occupied
            hits=len(within&confirmed)
            if hits>=max(2,.40*len(within)):
                keep.add((u,v))
    else:
        keep=confirmed
    return dict(chart,cells=[c for c in cells if (c['u'],c['v']) in keep])


def eligible(o):
    p=o['proof']
    return (o['score']>=.12 and p.get('verified',0)>=max(4,.30*p.get('tested',0)) and p.get('verified_span_fraction',0)>=.35)


def legacy_offer(rgb,mask):
    samples=np.column_stack(np.nonzero(mask)[::-1])[::4]+.5
    opts=[]
    for scale in (.25,.38):
        bank,_=template_proposals(rgb,mask,scale,repeat=True)
        for name,h in bank:
            score,proof=judge(h,samples,mask,rgb)
            opts.append(dict(name=f'repeat-{scale}-{name}',H=h.tolist(),score=score,proof=proof))
    for op in sorted(opts,key=lambda a:-a['score'])[:3]:
        if op['proof'].get('verified',0)<3:
            continue
        h=refine(np.array(op['H']),mask,rgb,samples)
        if h is not None:
            score,proof=judge(h,samples,mask,rgb)
            opts.append(dict(name=op['name']+'-refit',H=h.tolist(),score=score,proof=proof))
    return max((o for o in opts if eligible(o)),key=lambda a:a['score'],default=None)


def run(job):
    e,base,banks,out,policies,fallback,guard=job
    name=e['id']
    source=Path(e['variants']['original']['image'])
    inc=base/'original'/name
    initial=read(inc/'case.json')
    packet=read(inc/'charts.json')
    surface=inc/'source-handoff/surfaces.json'
    check_handoff(packet,inc/'source-handoff',e['rgb_sha256'])
    if digest(source)!=e['rgb_sha256'] or digest(inc/'charts.json')!=initial['charts_sha256']:
        raise ValueError(f'Unverified source on {name}')
    with image_only():
        rgb=np.array(Image.open(source).convert('RGB'))
        sky=sky_support(Image.fromarray(rgb))
        planes=read(surface)['planes']
        by_id={p['id']:p for p in planes}
        old={c['id']:c for c in packet['charts']}
        changes={}
        evidence={}
        empty=not decoded_pack(inc/'reconstruction.zip')
        for bank in banks:
            folder=bank/'original'/name
            deadline=monotonic()+420
            while not (folder/'case.json').is_file() and monotonic()<deadline:
                sleep(2)
            log=read(folder/'prediction-options.json')
            if (log['source_sha256']!=e['rgb_sha256'] or log['baseline_charts_sha256']!=initial['charts_sha256']
                    or log['hand_sha256']!=digest(surface)):
                raise ValueError(f'Unverified bank on {name}')
            frozen=read(folder/'charts.json')
            if digest(folder/'charts.json')!=read(folder/'case.json')['charts_sha256']:
                raise ValueError(f'Unverified charts on {name}')
            charts={c['id']:c for c in frozen['charts']}
            for pid,d in log['planes'].items():
                if d['selected'] is None:
                    continue
                op=next(o for o in d['options'] if o['name']==d['selected'])
                if guard and 'anchor_cells' in op:
                    prior=changes.get(pid)
                    footprints=[(c['u'],c['v']) for c in charts[pid]['cells']]
                    corroborated=(prior is not None and coherent_with(prior['H'],op['H'],footprints))
                    if not (op['anchor_cells']>=80 and op['anchor_tiles']>=8 or corroborated):
                        continue
                if op['score']<=evidence.get(pid,{}).get('score',0):
                    continue
                changes[pid]=charts[pid]
                evidence[pid]=dict(name=op['name'],source=bank.name,score=op['score'])
        if empty and not changes and fallback:
            for p in sorted((p for p in planes if p['support_area']>=750 and p.get('normal_camera') is not None and abs(p['normal_camera'][1])<.67),key=lambda p:-p['support_area'])[:4]:
                pid=p['id']
                mask=native_mask(p,rgb.shape[1::-1])&~sky
                if mask.sum()<750:
                    continue
                op=legacy_offer(rgb,mask)
                if op is None:
                    continue
                seed=dict(id=pid,method='empty-grid-native-atlas',normal_camera=p['normal_camera'],
                          relative_inverse_depth=p['relative_inverse_depth'],cells=[])
                if p.get('quad') is not None:
                    seed['surface_quad']=p['quad']
                pts=np.column_stack(np.nonzero(mask)[::-1])+.5
                chart=resample(seed,np.array(op['H']),mask,rgb,pts)
                chart=confirmed_footprint(chart,'verified')
                if chart['cells']:
                    changes[pid]=border_filter([chart],sky)[0][0]
                    evidence[pid]=dict(name=op['name'],source='legacy-empty-only',score=op['score'])
        for policy in policies:
            dst=out/policy/'original'/name
            dst.parent.mkdir(parents=True,exist_ok=True)
            fitted={k:confirmed_footprint(c,policy,rgb) for k,c in changes.items()}
            fitted={k:c for k,c in fitted.items() if c['cells']}
            new=dict(packet,charts=[fitted.get(c['id'],c) for c in packet['charts']]+[c for pid,c in fitted.items() if pid not in old])
            with TemporaryDirectory(dir=dst.parent) as scratch:
                built=Path(scratch)/'export'
                ass=assemble_arm(new,planes,rgb,{},2.5,built,save_trace=True)
                copytree(built,dst,dirs_exist_ok=True)
            save(dst/'charts.json',new)
            save(dst/'fusion.json',dict(source=e['rgb_sha256'],baseline_charts_sha256=initial['charts_sha256'],
                 changed={pid:dict(info,retained=len(fitted.get(pid,{}).get('cells',[])),offered=len(changes[pid]['cells'])) for pid,info in evidence.items()}))
    for policy in policies:
        dst=out/policy/'original'/name
        ass=read(dst/'assembly.json')
        if not changes and (ass!=read(inc/'assembly.json') or decoded_pack(dst/'reconstruction.zip')!=decoded_pack(inc/'reconstruction.zip')):
            raise AssertionError(f'No-op mismatch on {name}')
        score,aligned=score_export(e,dst/'reconstruction.zip',ass)
        save(dst/'aligned-placements.json.gz',[[*k,v] for k,v in sorted(aligned.items())])
        stages=dict(initial['stages'],selected_charts=len(ass['selected']),recorded_joins=len(ass['joins']),
            oriented_charts=len(read(dst/'oriented-charts.json')['charts']))
        save(dst/'case.json',dict(initial,score=score,stages=stages,arm=f'combined-{policy}',
            charts_sha256=digest(dst/'charts.json'),assembly_sha256=digest(dst/'assembly.json'),
            oriented_charts_sha256=digest(dst/'oriented-charts.json')))
        print(name,policy,score['geometry']['strict'],flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--baseline',type=Path,required=True)
    p.add_argument('--banks',type=Path,nargs='+',required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--policies',nargs='+',choices=('all','nearby','verified','appearance'),default=('all','nearby','verified'))
    p.add_argument('--guard-local',action='store_true')
    p.add_argument('--legacy-empty',action='store_true')
    p.add_argument('--case',nargs='+',required=True)
    p.add_argument('--workers',type=int,default=4)
    args=p.parse_args()
    for policy in args.policies:
        folder=args.out/policy
        folder.mkdir(parents=True,exist_ok=True)
        copyfile(args.baseline/'fixtures.json',folder/'fixtures.json')
    es=read(args.baseline/'fixtures.json')['cases']
    jobs=[(e,args.baseline,args.banks,args.out,args.policies,args.legacy_empty,args.guard_local) for e in es if args.case==['all'] or e['id'] in args.case]
    with ProcessPoolExecutor(args.workers) as pool:
        list(pool.map(run,jobs))
