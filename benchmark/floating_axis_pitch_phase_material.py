
"""Replay the frozen ruler with the existing expanded-grid material reader and source-overlap transport."""
from argparse import ArgumentParser
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_wall_source_resample import preserve_and_rank
from benchmark.floating_axis_pitch_phase import (
    aggregate,assemble_arm,audit_gain,digest,footprint_chart,legacy_dir,load_reference,
    native_mask,native_reference,read,save,score_export,sky_support)
from benchmark.floating_axis_pitch_phase_audit import material_delta
from engine.geometry import project,UNIT

APPEARANCE_METHODS={'local-texture-anchors','independent-texture-fold','empty-grid-native-atlas'}


def matched_sprites(original, fitted):
    """Transport only a single incumbent assignment across a mutually overlapping pair of source quads."""
    oldh=np.asarray(original['H'])
    h=np.asarray(fitted['H'])
    originals={(c['u'],c['v']):c for c in original['cells'] if not c.get('fallback')}
    candidates={}
    for cell in fitted['cells']:
        uv=np.array([cell['u'],cell['v']])
        q=project(h,UNIT+uv).astype('f')
        donor_uv=tuple(np.floor(project(np.linalg.inv(oldh),project(h,uv+.5))).astype(int))
        other=originals.get(donor_uv)
        if other is None:
            continue
        q0=project(oldh,UNIT+donor_uv).astype('f')
        reverse=np.floor(project(np.linalg.inv(h),project(oldh,np.asarray(donor_uv)+.5))).astype(int)
        if not np.array_equal(reverse,uv):
            continue
        shared,_=cv2.intersectConvexConvex(q,q0)
        iou=shared/max(1e-8,cv2.contourArea(q)+cv2.contourArea(q0)-shared)
        if iou>=.70:
            k=tuple(uv)
            candidates[k]=dict(cell,block_id=other['block_id'],confidence=other['confidence'],fallback=False)
    return candidates


def do_case(job):
    runs,out,cohort,case,row=job
    name=case['id']
    dest=out/name
    dest.mkdir(parents=True,exist_ok=True)
    if (dest/'row.json.gz').is_file():
        return read(dest/'row.json.gz')
    bank=runs/'floating-grid-headroom-round/grid-bank'/('guard-'+cohort)/'appearance/original'/name
    packet=read(bank/'charts.json')
    cid=row['examined'][0]
    orig=next(c for c in packet['charts'] if c['id']==cid)
    src=Path(case['variants']['original']['image'])
    assert digest(src)==row['sha256']
    image=Image.open(src).convert('RGB')
    rgb=np.asarray(image)
    sky=sky_support(image)
    surface_file=legacy_dir(runs,cohort)/'original'/name/'source-handoff/surfaces.json'
    assert digest(surface_file)==row['surfaces_sha256']
    planes=read(surface_file)['planes']
    mask=native_mask(next(p for p in planes if p['id']==cid),image.size)&~sky
    ref=load_reference(case)
    labels=native_reference(case,ref)
    anchored=runs/'floating-appearance-grid-promotion/anchored-replay-integrity'/cohort/name
    aligned_file=anchored/'aligned.json.gz' if (anchored/'reconstruction.zip').exists() else bank/'aligned-placements.json.gz'
    before={tuple(r[:3]):r[3] for r in read(aligned_file)}
    baseline=row['scores']['baseline']
    report=dict(id=name,cohort=cohort,method=orig['method'],ruler=row['paired']['repeat-combined']['H'],
                scores={'baseline':baseline,'verifier':row['scores']['repeat-combined']},source={},material={},paired={})
    for use_new in (False,True):
        h=np.asarray(report['ruler'] if use_new else orig['H'])
        fitted=footprint_chart(orig,h,mask,rgb,sky)
        assert fitted
        # Appearance Grid natively uses verify_sprite. Inherited expanded charts use rank_tile.
        ranked=(preserve_and_rank(dict(orig,cells=[]),fitted,rgb,mask)
                if orig['method'] not in APPEARANCE_METHODS else fitted)
        mapped=matched_sprites(orig,ranked)
        transported=dict(ranked,cells=[mapped.get((c['u'],c['v']),c) for c in ranked['cells']])
        for label,updated in [('rank',ranked),('transport',transported)]:
            key=label if use_new else 'same-'+label
            report['source'][key]=dict(cells=len(updated['cells']),transported=len(mapped) if label=='transport' else 0)
            assembled=assemble_arm(dict(packet,charts=[updated if c['id']==cid else c for c in packet['charts']]),
                                   planes,rgb,{},2.5,dest/key,appearance_join=True,save_trace=True)
            score,aligned=score_export(case,dest/key/'reconstruction.zip',assembled,reference=ref)
            report['scores'][key]=score
            report['material'][key]=material_delta(before,aligned,ref.truth)
            gained=aligned.keys()&ref.truth.keys()-before.keys()
            removed=before.keys()-aligned.keys()
            added=aligned.keys()-before.keys()
            report['paired'][key]=dict(gained=len(gained),lost=len(removed&ref.truth.keys()),
                       extra_added=len(added-ref.truth.keys()),extra_removed=len(removed-ref.truth.keys()),
                       gained_support=audit_gain(dest/key,assembled,aligned,score,gained,labels) if gained else {})
            # A reference audit tracks donor pixels on gained *same-position IDs*, not just the geometry receipt.
            if label=='transport' and use_new:
                from benchmark.floating_axis_pitch_phase_audit import pack_trace
                from benchmark.front100_grid_match_provenance import audit_cells,attribution
                from benchmark.relative_face_scoring import _yaw
                assigned=pack_trace(dest/key,assembled)
                yaw=score['yaw_quarters']; shift=score['translation']
                exact_gain={p for p in aligned.keys()&ref.truth.keys() if aligned[p]==ref.truth[p] and before.get(p)!=ref.truth[p]}
                actual={tuple(a+b for a,b in zip(_yaw(c['xyz'],yaw),shift)):c for c in assigned} if yaw is not None else {}
                owners,faces,blocks=labels
                updated_positions=[p for p in exact_gain if actual[p]['chart']==cid and tuple(actual[p]['uv']) in mapped]
                receiver,dnr=[],[]
                for p in updated_positions:
                    c=actual[p]
                    source_uv=np.array(c['uv'])
                    old_uv=np.floor(project(np.linalg.inv(orig['H']),project(h,source_uv+.5))).astype(int)
                    receiver.append(c)
                    dnr.append(dict(c,quad=project(np.asarray(orig['H']),UNIT+old_uv).tolist()))
                audit1,_=audit_cells(receiver,owners,faces,blocks)
                audit2,_=audit_cells(dnr,owners,faces,blocks)
                report['transported_id_gains']=dict(all_gained=len(exact_gain),from_transport=len(updated_positions),
                    receiver=attribution(updated_positions,actual,audit1,faces,blocks)['categories'],
                    donor=attribution(updated_positions,actual,audit2,faces,blocks)['categories'])
    save(dest/'row.json.gz',report)
    return report


def main():
    parser=ArgumentParser(description=__doc__)
    for k in ('runs','development','transfer','out'):
        parser.add_argument(k,type=Path)
    args=parser.parse_args()
    runs,out=args.runs.resolve(),args.out.resolve()
    jobs=[]
    for folder in [args.development.resolve(),args.transfer.resolve()]:
        for row in read(folder/'rows.json.gz'):
            if 'repeat-combined' not in row['paired']:
                continue
            co=row['cohort']
            bank=runs/'floating-grid-headroom-round/grid-bank'/('guard-'+co)/'appearance'
            case=next(c for c in read(bank/'fixtures.json')['cases'] if c['id']==row['id'])
            jobs.append((runs,out,co,case,row))
    with ProcessPoolExecutor(4) as pool:
        rows=list(pool.map(do_case,jobs))
    save(out/'material-rows.json.gz',rows)


if __name__=='__main__':
    main()

