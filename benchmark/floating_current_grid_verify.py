"""Check frozen complete-wall packets against independent recorded corner and mask geometry."""
import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from benchmark.expanded_baseline import read, save, digest
from benchmark.floating_current_grid_factorial import HEAD, OUT, SOURCE, FALLBACK, selection
from benchmark.floating_current_grid_transforms import complete_visible_packet, native_data
from benchmark.floating_current_grid_audit import REVIEW
from benchmark.floating_package_rechecks import native_mask
from engine.geometry import project, UNIT
from PIL import Image


def verify(args):
    entry,transfer=args
    cid=entry['id']
    root=OUT/cid
    owners,groups,_,_=native_data(entry)
    labels=read(Path(entry['frame'])/'labels.json')
    wall={f['id']:f for g in groups.values() for f in g}
    legacy=SOURCE/'front100-lighting-material-round/afternoon-baseline' if transfer else HEAD/'baseline/new-layouts'
    planes=read(legacy/'original'/cid/'source-handoff/surfaces.json')['planes']
    counts={p['id']:np.bincount(owners[native_mask(p,owners.shape[::-1])],minlength=int(owners.max())+1)
        for p in planes if p.get('support') and p.get('normal_camera') is not None and abs(p['normal_camera'][1])<.67}
    max_vote=np.max(list(counts.values()),axis=0) if counts else np.zeros(int(owners.max())+1)
    missing=read(root/'coverage-loss.json.gz')['reasons'].get('parent mask has no source grid',[])
    omissions=[]
    for pid,hits in counts.items():
        ids=[fid for fid in missing if 2*hits[fid]>=wall[fid]['visible_pixels']]
        if ids:
            omissions.append(dict(mask_id=pid, faces=len(ids), face_ids=ids, owner_pixels=int(hits[ids].sum())))
    camera=np.array(labels['camera']['world_to_pixel_homogeneous'])
    feedback={}
    # A projected quadrilateral identifies its recorded face, including partly visible units.
    # Quantized center is used only as an index; all four corners must agree afterwards.
    by_center=defaultdict(list)
    for f in wall.values():
        q=np.asarray(f['corners_px'])
        by_center[tuple(np.rint(q.mean(0)*20).astype(int))].append(f)
    for arm in ('exact-in-observed-masks','exact-all-visible-walls'):
        expected=set(wall) if arm.endswith('all-visible-walls') else {
            k for k,f in wall.items() if max_vote[k]*2>=f['visible_pixels']}
        packet=read(root/arm/'charts.json')
        seen=set()
        worst=0.
        for chart in packet['charts']:
            h=np.asarray(chart['H'])
            for cell in chart['cells']:
                q=project(h,UNIT+[cell['u'],cell['v']])
                key=tuple(np.rint(q.mean(0)*20).astype(int))
                matches=[]
                for f in by_center.get(key,[]):
                    corners=np.asarray(f['corners_px'])
                    world=np.asarray(f['corners_world'])
                    np.testing.assert_allclose(project(camera,world),corners,atol=1e-5)
                    error=np.linalg.norm(q[:,None]-corners[None,:],axis=2).min(1).max()
                    if error<1e-5:
                        matches.append((f,error))
                assert len(matches)==1, (cid,arm,key)
                f,error=matches[0]
                assert f['id'] not in seen
                seen.add(f['id'])
                worst=max(worst,float(error))
        assert seen==expected,(cid,arm,len(seen),len(expected))
        feedback[arm]=dict(expected_visible_faces=len(seen),max_corner_px=worst,
                            packet_sha256=digest(root/arm/'charts.json'))
        if cid=='test-twinspire1-earth-high-right':
            with Image.open(entry['variants']['original']['image']) as im:
                rgb=np.asarray(im.convert('RGB'))
            generated=complete_visible_packet(entry,read(root/'source/charts.json'),planes,rgb,arm=='exact-in-observed-masks')
            assert generated['charts']==packet['charts']
            feedback[arm]['regenerated_source_materials_and_geometry']=True
    return dict(id=cid,checks=feedback,chartless_masks=omissions)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers',type=int,default=5)
    opts=parser.parse_args()
    jobs=[(entry,transfer) for transfer in (False,True) for entry in selection(transfer)[1]]
    with ProcessPoolExecutor(opts.workers) as pool:
        rows=list(pool.map(verify,jobs))
    chartless=[dict(id=r['id'],masks=r.pop('chartless_masks')) for r in rows]
    save(REVIEW/'chartless-masks.json.gz',dict(note='A visible native face can have majority coverage in several masks.',cases=chartless))
    fallback=[]
    for r in read(FALLBACK)['ordinary_replays']:
        src=read(OUT/r['id']/'source/result.json')
        assert src['selected_anchor']==r['anchor']
        for key in ('geometry','scores','registration_status','translation','yaw_quarters'):
            assert src['score'][key]==r['score'][key]
        fallback.append(dict(id=r['id'], selected_anchor=src['selected_anchor'],
            measured_source_pack_sha256=src['measured_source_pack_sha256'], decoded_score=src['score']['geometry']))
    save(REVIEW/'input-verification.json.gz',dict(cases=rows,selected_wall_fallback=fallback))
    print(len(rows),'matched wall sets and three orientation controls',flush=True)
