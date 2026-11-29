"""Audit native projected wall faces and registered coordinates for the frozen factorial replay."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import cv2
import numpy as np
from benchmark.expanded_baseline import ROOT, read, save, digest
from benchmark.expanded_scores import load_reference, pooled_typed
from benchmark.floating_current_grid_factorial import HEAD, OUT, ARMS, TRANSFER_ARMS, selection
from benchmark.floating_current_grid_transforms import native_data, indices, native_face_id, missing_face_reasons
from benchmark.expanded_baseline import SOURCE
from benchmark.mobile_surface_evidence import parent, export_support
from benchmark.relative_face_scoring import _yaw
from benchmark.typed_structures import pooled_scores

REVIEW = Path(__file__).resolve().parent/'reviews/floating-current-grid-factorial'


def aligned(path):
    return {tuple(x[:3]):x[3] for x in read(path/'aligned.json.gz')}


def native_audit(frame, arms):
    cv2.setNumThreads(1)
    root = OUT/frame['id']
    owners, groups, _,_ = native_data(frame)
    faces = {f['id']:f for g in groups.values() for f in g}
    truth = load_reference(frame).truth
    cache = {}

    def support(h, uv):
        key = (*h.ravel(),*uv)
        if key in cache:
            return cache[key]
        fid = native_face_id(h,uv,owners,faces)
        cache[key] = fid
        return fid

    def charts(charts):
        by_chart = {}
        for c in charts:
            h=np.asarray(c['H'])
            if c.get('normal_camera') is None or abs(c['normal_camera'][1])>=.67 or h.shape!=(3,3):
                continue
            by_chart[c['id']] = {fid for uv in indices(c) if (fid:=support(h,uv))}
        return by_chart

    true_xyz = {fid:tuple(f['xyz_world']) for fid,f in faces.items()}
    src = aligned(root/'source')
    base_extras = set(src)-truth.keys()
    base_good = src.keys() & truth.keys()
    base_exact = {p for p in base_good if src[p]==truth[p]}
    baseline_score=read(root/'source/result.json')['score']
    results={}
    for arm in arms:
        p = root/arm
        record = read(p/'result.json')
        score = record['score']
        got = aligned(p)
        extras = set(got)-truth.keys()
        good = got.keys() & truth.keys()
        exact = {xyz for xyz in good if got[xyz]==truth[xyz]}
        source_charts=read(p/'charts.json')['charts']
        oriented=read(p/'oriented-charts.json')['charts']
        by_id={c['id']:c for c in oriented}
        asm=read(p/'assembly.json')
        pv={parent(c['id']):dict(exports={},decisions=[]) for c in oriented}
        export_support(pv,oriented,arm,dict(asm,folder=p))
        placed=[item for surface in pv.values() for item in surface['exports'][arm]['cells']]
        offered=charts(source_charts)
        accepted=charts(oriented)
        offered_union=set().union(*offered.values())
        oriented_union=set().union(*accepted.values())
        selected_union=set().union(*(v for k,v in accepted.items() if k in asm['selected']))
        exported_union, credited, verified_xyz=set(),set(),set()
        for item in placed:
            c=by_id[item['chart']]
            if abs(c['normal_axis'])==2:
                continue
            fid=support(np.array(c['H']),item['uv'])
            if not fid:
                continue
            exported_union.add(fid)
            if score['registration_status']=='resolved':
                world=tuple(a+b for a,b in zip(_yaw(item['xyz'],score['yaw_quarters']),score['translation']))
                if world==true_xyz[fid]:
                    credited.add(fid)
                    verified_xyz.add(world)
        assert len(good)==score['geometry']['strict']['correct']
        assert len(exact)==score['scores']['strict']['correct']
        # Unregistered exports have no comparable XYZ. Charge their decoded slots
        # to the corresponding added/removed column independently.
        ua = score['exported'] if score['registration_status']=='unresolved' else 0
        ub = baseline_score['exported'] if baseline_score['registration_status']=='unresolved' else 0
        pair = dict(correct_gained=len(good-base_good),correct_lost=len(base_good-good),
                    extras_added=len(extras-base_extras)+ua, extras_removed=len(base_extras-extras)+ub,
                    exact_gained=len(exact-base_exact),exact_lost=len(base_exact-exact),
                    unregistered_exports=ua)
        assert pair['extras_added']-pair['extras_removed']==score['geometry']['strict']['extras']-baseline_score['geometry']['strict']['extras']
        stages = dict(wall_faces=len(faces), wall_blocks=len(set(true_xyz.values())), charts=len(offered),
                      oriented_charts=len(accepted), selected_wall_charts=len(set(asm['selected']) & accepted.keys()),
                      offered=len(offered_union), oriented=len(oriented_union), selected=len(selected_union),
                      writer=len(exported_union), registered_to_photographed_block=len(credited),
                      registered_blocks_with_photographed_wall=len(verified_xyz), accepted_joins=len(asm['joins']),
                      lost_orientation=len(offered_union-oriented_union), lost_component=len(oriented_union-selected_union),
                      lost_writer=len(selected_union-exported_union), lost_registration=len(exported_union-credited))
        results[arm]=dict(score={k:score[k] for k in ('geometry','scores','registration_status','exported')},
                          charts_sha256=digest(p/'charts.json'),pack_sha256=score['pack_sha256'],
                          source_input_chart_sha256=record['packet_sha256'],
                          measured_source_pack_sha256=record['measured_source_pack_sha256'],
                          assembly_sha256=digest(p/'assembly.json'),
                          paired=pair, stages=stages, selected=asm['selected'], oriented=list(accepted),
                          rejected_wall_charts=sorted(accepted.keys()-set(asm['selected'])),
                          registered_native_xyz=sorted(verified_xyz),
                          face_sets=dict(offered=sorted(offered_union),oriented=sorted(oriented_union),
                                         selected=sorted(selected_union),writer=sorted(exported_union),
                                         registered=sorted(credited)),
                          by_chart={k:sorted(v) for k,v in offered.items()})
    for a in results.values():
        base=set(map(tuple,results['source']['registered_native_xyz']))
        cur=set(map(tuple,a['registered_native_xyz']))
        a['paired'].update(native_registered_gained=len(cur-base),native_registered_lost=len(base-cur))
    if 'exact-in-observed-masks' in results and 'chart-bundle' in results:
        legacy=SOURCE/'front100-lighting-material-round/afternoon-baseline' if frame['id'].startswith('front-') else HEAD/'baseline/new-layouts'
        planes=read(legacy/'original'/frame['id']/'source-handoff/surfaces.json')['planes']
        changes=read(root/'transform-receipt.json.gz')
        local=set(results['chart-bundle']['face_sets']['offered'])
        recorded=set(results['exact-in-observed-masks']['face_sets']['offered'])
        reasons=missing_face_reasons(owners,faces,planes,changes,recorded-local)
        save(root/'coverage-loss.json.gz',dict(reasons=dict(reasons),local_only=sorted(local-recorded)))
    save(root/'native-audit.json.gz',results)
    print(frame['id'], len(cache),flush=True)
    return frame['id']


def summarize(entries,arms,transfer):
    rows = []
    for e in entries:
        data=read(OUT/e['id']/'native-audit.json.gz')
        receipt=read(OUT/e['id']/'transform-receipt.json.gz')
        rows.append(dict(id=e['id'],split=e['split'],family=e['family'],source_sha256=e['rgb_sha256'],
                         reference_sha256=e['reference_sha256'], chart_changes=receipt, arms=data,
                         coverage_loss=read(OUT/e['id']/'coverage-loss.json.gz')))
    agg={}
    for arm in arms:
        values=[r['arms'][arm] for r in rows]
        sums = {section:{key:sum(v[section][key] for v in values) for key in values[0][section]}
                for section in ('paired','stages')}
        agg[arm]=dict(geometry=pooled_scores([v['score']['geometry'] for v in values]),
                      scores=pooled_typed([v['score']['scores'] for v in values]),**sums)
    bank,_=selection(transfer)
    from benchmark.full_block_lattice import atlas
    scorer_files=('benchmark/floating_expanded_run.py','benchmark/expanded_scores.py',
                  'benchmark/relative_face_scoring.py','benchmark/front100_grid_match_provenance.py')
    save(REVIEW/('transfer.json.gz' if transfer else 'paired.json.gz'),dict(
        revision='58bab0de15501dca5bf8eec0593650d401143590',method_revision='d39193754bcb62aa05bc4efe0e47c7e6a14d487c',
        fixture_sha256=digest(bank/'fixtures.json'),atlas=atlas().provenance,
        scorer_sha256={file:digest(ROOT/file) for file in scorer_files},
                                     arms=arms,rows=rows,aggregate=agg))
    for k,a in agg.items():
        print(k,a['geometry']['strict'],a['stages']['offered'],a['stages']['registered_to_photographed_block'],flush=True)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--workers',type=int,default=6)
    p.add_argument('--arms',nargs='+',choices=ARMS)
    p.add_argument('--transfer',action='store_true')
    args=p.parse_args()
    if args.arms is None:
        args.arms=TRANSFER_ARMS if args.transfer else ARMS
    if 'source' not in args.arms:
        p.error('The native audit needs source in --arms for paired scores')
    _,entries=selection(args.transfer)
    with ProcessPoolExecutor(args.workers) as pool:
        jobs=[pool.submit(native_audit,e,args.arms) for e in entries]
        for future in as_completed(jobs):
            future.result()
    summarize(entries,args.arms,args.transfer)


if __name__=='__main__':
    main()
