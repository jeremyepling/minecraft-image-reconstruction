"""Replay an independent unit-grid metric lift on frozen visible-only Floating charts."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
import json
from pathlib import Path

import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference, pooled_typed
from benchmark.floating_appearance_join import GRID_METHODS, SPLIT_SUFFIX, attach, witnesses
from benchmark.floating_appearance_join_replay import native_reference
from benchmark.floating_expanded_run import score_export
from benchmark.front100_grid_match_provenance import audit_cells, attribution
from benchmark.mask_blocks import decoded_pack
from benchmark.mobile_surface_evidence import export_support, parent
from benchmark.relative_face_assembly import axis_vector
from benchmark.relative_face_scoring import _yaw
from benchmark.typed_structures import pooled_scores
from engine.export import JAVA_26_3_FORMAT, write_pack
from engine.surface_model import intrinsic, SETTINGS


DEBUG = {'validation-cloister3-cool-high-right','front-060-terrace-full-afternoon',
         *('front-080-gabled-hall-full-' + light for light in ('morning','afternoon','noon'))}
TRANSFER_NOON = {5,16,31,33,47,51,75,81,91,96}
TRANSFER_PM = {32,88,66,94}
TRANSFER_LAYOUTS = {'validation-cloister1-earth-high-right','validation-cloister2-cool-low-left',
                    'test-twinspire1-earth-high-right','train-arcbridge3-earth-low-left'}
ARMS = ('permissive','consistent','uncertain-depth-toward-anchor','combined')
COPLANAR_ARMS = ('coplanar-only', 'coplanar-anchor-size', 'coplanar-anchor-budget')
GUARD_ARMS = ('combined', *COPLANAR_ARMS)
GUARDS = {'noon': 100, 'morning-full': 100, 'afternoon-full': 100,
          'new-layouts': 23, 'additional-views': 69}


def lift(chart, k):
    uv = witnesses(chart, np.eye(2))
    if uv is None:
        return None
    basis = np.stack([axis_vector(code) for code in chart['axes']])
    center = np.median(uv, axis=0)
    m = np.linalg.solve(k, chart['H'])
    if (m @ [*center, 1])[2] < 0:
        m *= -1
    lengths = np.linalg.norm(m[:, :2], axis=0)
    if min(lengths) < 1.e-8:
        return None
    dirs = m[:, :2] / lengths
    left, _, right = np.linalg.svd(dirs, full_matrices=False)
    tangents = left @ right
    rotation = np.column_stack((tangents,np.cross(*tangents.T))) @ np.vstack((basis,np.cross(*basis)))
    point = m @ [*center, 1]
    return dict(basis=basis, center=center, camera=point / lengths.mean(), lengths=lengths,
                trials=np.stack([point / s for s in lengths]), rotation=rotation, witnesses=len(uv))


def proposals(charts, main, joins, size):
    f = size[1] / (2 * np.tan(np.deg2rad(SETTINGS['assumed_vertical_fov_degrees']/2)))
    k = intrinsic(size, f)
    lifts = {c['id']:lift(c,k) for c in charts if c.get('method') in GRID_METHODS}
    anchors = [c for c in charts if c['id'] in main['origins'] and lifts.get(c['id'])]
    if not anchors:
        return [], []
    anchor = max(anchors,key=lambda c:(lifts[c['id']]['witnesses'],c['id']))
    a = lifts[anchor['id']]
    origin = np.asarray(main['origins'][anchor['id']])
    joined = {i for j in joins for i in j['chart_ids']}
    options, decisions = [], []
    for c in charts:
        cid = c['id']
        if cid in main['origins']:
            continue
        d = lifts.get(cid)
        row = dict(donor=cid,anchor=anchor['id'])
        decisions.append(row)
        if cid in joined or d is None:
            row['reason'] = 'already joined elsewhere' if cid in joined else 'insufficient full-face grid evidence'
            continue
        center_delta = d['camera'] - a['camera']
        tangential = a['center'] @ a['basis'] - d['center'] @ d['basis']
        shift = a['rotation'].T @ center_delta + tangential
        trials = (d['trials'][:,None] - a['trials'][None,:]) @ a['rotation'] + tangential
        integer = np.rint(shift).astype(int)
        spread = np.max(np.abs(trials - integer))
        angle = np.rad2deg(np.arccos(np.clip((np.trace(a['rotation'].T @ d['rotation'])-1)/2,-1,1)))
        target = integer + origin
        row.update(shift=integer.tolist(),continuous=shift.tolist(),spread=float(spread),angle=float(angle),
                   anchor_depth=float(a['camera'][2]),donor_depth=float(d['camera'][2]),witnesses=d['witnesses'])
        all_charts = {chart['id']:chart for chart in charts}
        if any(SPLIT_SUFFIX.sub('',cid)==SPLIT_SUFFIX.sub('',other)
               and abs(c['normal_axis'])==abs(all_charts[other]['normal_axis'])
               and target[abs(c['normal_axis'])-1]==other_origin[abs(c['normal_axis'])-1]
               for other,other_origin in main['origins'].items()):
            row['reason'] = 'would collapse explicit split'
            continue
        u,v = d['basis']
        base = target + np.minimum(0,u) + np.minimum(0,v) - np.maximum(0,axis_vector(c['normal_axis']))
        allowed = set(map(tuple,c['export_uv'])) if 'export_uv' in c else None
        cells = {tuple((base+p['u']*u+p['v']*v).tolist()):p for p in c['cells']
                 if allowed is None or (p['u'],p['v']) in allowed}
        if not cells or cells.keys() & main['blocks'].keys():
            row['reason'] = 'collision or empty export'
            continue
        row['reason'] = 'estimated independently'
        normal_axis = abs(c['normal_axis'])-1
        low, high = np.min(trials[:,:,normal_axis]), np.max(trials[:,:,normal_axis])
        alternatives = np.rint([low,high]).astype(int)
        step = np.zeros(3,dtype=int)
        if (anchor['normal_axis']==c['normal_axis'] and parent(cid)!=parent(anchor['id'])
                and alternatives[1]-alternatives[0]==1):
            step[normal_axis] = min(alternatives,key=abs)-integer[normal_axis]
        row['normal_trial_range'] = [float(low),float(high)]
        row['ambiguous_adjustment'] = step.tolist()
        options.append((row, target.tolist(), cells))
    return options, decisions


def assess(case, target, pack, assembly, origins, charts, reference, before, baseline=None):
    score, aligned = score_export(case,pack,assembly,reference=reference)
    gained = (aligned.keys()-before.keys()) & reference.truth.keys()
    lost = (before.keys()-aligned.keys()) & reference.truth.keys()
    paired = dict(gained=len(gained),lost=len(lost),extras_added=len(aligned.keys()-before.keys()-reference.truth.keys()),
                  extras_removed=len(before.keys()-aligned.keys()-reference.truth.keys()))
    surfaces = {parent(c['id']):dict(exports={},decisions=[]) for c in charts}
    export_support(surfaces,charts,'arm',dict(assembly,selected_origins=origins,folder=target))
    cells = [c for s in surfaces.values() for c in s['exports']['arm']['cells']]
    owners, faces, blocks = native_reference(case,reference)
    def world(pos):
        return tuple(np.array(_yaw(pos,score['yaw_quarters']))+score['translation'])
    registered = {world(c['xyz']):c for c in cells}
    audited, groups = audit_cells(cells,owners,faces,blocks)
    offsets = {}
    for cid, rows in groups.items():
        votes = Counter(tuple(_yaw(tuple(int(x) for x in np.asarray(c['dominant_block'])-world(c['xyz'])),
                                  (-score['yaw_quarters'])%4)) for c in rows
                        if c['dominant_block'] and c['dominant_pixels']>.5*c['pixels'] and c['face_iou']>=.5)
        offsets[cid] = [[list(k),n] for k,n in votes.most_common(3)]
    native = attribution(gained, registered, audited, faces, blocks)['categories']
    details = {}
    if baseline is not None:
        details = paired_evidence(score, baseline, before, aligned, reference, registered, audited, faces, blocks)
    return score, paired, native, offsets, details


def paired_evidence(score, baseline, before, aligned, reference, registered, audited, faces, blocks):
    def support(position):
        cell = audited[registered[position]['xyz']]
        owners = Counter()
        for face, count in cell['observed_faces'].items():
            if face:
                owners[tuple(blocks[faces[face]['block']]['xyz_world'])] += count
        major = cell['dominant_block']
        current_chart_before = (tuple(a + b for a, b in zip(
            _yaw(cell['xyz'], baseline['yaw_quarters']), baseline['translation'], strict=True))
            if baseline['registration_status'] == 'resolved' else None)
        return dict(position=position, baseline_position_for_same_local_cell=current_chart_before,
                    chart=cell['chart'], uv=cell['uv'], quad=cell['quad'], material=cell['block'],
                    fallback=cell['fallback'], pixels=cell['pixels'], background=cell['background'],
                    dominant_block=major, dominant_plane=cell['dominant_plane'],
                    dominant_pixels=cell['dominant_pixels'], face_iou=cell['face_iou'], area=cell['area'],
                    ranked_owners=owners.most_common(3))

    added, removed = aligned.keys() - before.keys(), before.keys() - aligned.keys()
    gained = added & reference.truth.keys()
    gained_by_chart = Counter(registered[position]['chart'] for position in gained)
    exact_id = {pos for pos, material in aligned.items() if reference.truth.get(pos) == material}
    exact_before = {pos for pos, material in before.items() if reference.truth.get(pos) == material}
    return dict(gains_by_chart=gained_by_chart, extras=[support(p) for p in sorted(added - reference.truth.keys())],
                gained=sorted(gained), lost=sorted(removed & reference.truth.keys()),
                removed_extras=sorted(removed - reference.truth.keys()),
                exact_id_gained=len(exact_id - exact_before), exact_id_lost=len(exact_before - exact_id),
                registration_changed=any(score[field] != baseline[field] for field in ('yaw_quarters', 'translation')))


def decoded_fingerprint(blocks):
    """Hash the local XYZ and material of every decoded block, independent of ZIP metadata."""
    payload = [[*position, block] for position, block in sorted(blocks.items())]
    return sha256(json.dumps(payload, separators=(',', ':')).encode()).hexdigest()


def run(case, src, integrated, row, out, arms=ARMS, guard=False, sample=False):
    name = case['id']
    root = src/'original'/name
    record = read(root/'case.json')
    for f, key in [('oriented-charts.json','oriented_charts_sha256'),('assembly.json','assembly_sha256')]:
        assert digest(root/f)==record[key]
    image = Path(case['variants']['original']['image'])
    assert digest(image)==case['rgb_sha256']==record['source_sha256']
    charts = read(root/'oriented-charts.json')['charts']
    assembly = read(root/'assembly.json')
    archive = root/'reconstruction.zip'
    assert digest(archive)==record['score']['pack_sha256']
    main = dict(origins=dict(assembly['selected_origins']),blocks=decoded_pack(archive),
                assigned=set(map(tuple,assembly['assigned'])))
    with Image.open(image) as im:
        joins = list(assembly['joins'])
        checks = attach(charts, main, joins, im.size, {})
        options, decisions = proposals(charts, main, joins, im.size)
    current = integrated/name/'reconstruction.zip' if row['accepted'] else archive
    assert digest(current)==row['candidate']['pack_sha256']
    baseline = decoded_pack(current)
    assert baseline=={p:'minecraft:'+m.removeprefix('minecraft:') for p,m in main['blocks'].items()}
    result = dict(id=name, baseline=row['candidate'], source=case['rgb_sha256'], charts=record['oriented_charts_sha256'],
                  assembly=record['assembly_sha256'],checks=checks, decisions=decisions,arms={})
    charts_by_id = {chart['id']: chart for chart in charts}
    if guard:
        assert digest(root/'charts.json') == row['charts_sha256'] == record['charts_sha256']
        assert row['source_sha256'] == case['rgb_sha256'] == row['candidate']['source_sha256']
        assert row['candidate']['reference_sha256'] == case['reference_sha256']
        assert all(digest(Path(case['frame']) / file) == expected
                   for file, expected in case['reference_sha256'].items()), name
        assert case['dataset_manifest_sha256'] == record['dataset_manifest_sha256'], name
        assert checks == row['checks']
        assert len(baseline) == row['candidate']['exported']
        result.update(dataset=record['dataset'], split=record['split'], family=record['family'],
                      lighting=record['lighting'], manifest=case['dataset_manifest_sha256'],
                      reference_sha256=case['reference_sha256'], current_origins=main['origins'],
                      current_attach=bool(row['accepted']), baseline_decoded_sha256=decoded_fingerprint(baseline))
    packs = []
    for arm in arms:
        origins, blocks, assigned = dict(main['origins']),dict(baseline),set(main['assigned'])
        accepted = {}
        rejected = {}
        for diag,target,cells in sorted(options,key=lambda x:-x[0]['witnesses']):
            if arm in ('consistent', *GUARD_ARMS) and (diag['spread']>.75 or diag['angle']>6):
                continue
            if arm in ('uncertain-depth-toward-anchor', *GUARD_ARMS):
                step = np.array(diag['ambiguous_adjustment'])
                if np.any(step):
                    target = (np.array(target)+step).tolist()
                    cells = {tuple((np.array(p)+step).tolist()):c for p,c in cells.items()}
                    donor = charts_by_id[diag['donor']]
                    n = abs(donor['normal_axis'])-1
                    siblings = [other for other in charts if other['id'] in origins and
                                abs(other['normal_axis'])==n+1 and
                                SPLIT_SUFFIX.sub('',other['id'])==SPLIT_SUFFIX.sub('',donor['id'])]
                    if any(target[n]==origins[other['id']][n] for other in siblings):
                        continue
            if arm in COPLANAR_ARMS:
                donor = charts_by_id[diag['donor']]
                anchor = charts_by_id[diag['anchor']]
                normal = abs(donor['normal_axis']) - 1
                shift = target[normal] - origins[anchor['id']][normal]
                if anchor['normal_axis'] != donor['normal_axis'] or shift != 0:
                    rejected[donor['id']] = dict(reason='different facing or nonzero normal shift',
                                                 same_facing=anchor['normal_axis'] == donor['normal_axis'],
                                                 final_normal_shift=shift)
                    continue
                if arm == 'coplanar-anchor-size' and len(cells) > len(baseline):
                    rejected[donor['id']] = dict(reason='larger than incumbent group',
                                                 donor_blocks=len(cells), incumbent_blocks=len(baseline))
                    continue
            if cells.keys() & blocks.keys():
                continue
            cid = diag['donor']
            origins[cid] = target
            accepted[cid] = len(cells)
            blocks.update({p:c['block_id'] for p,c in cells.items()})
            assigned.update(p for p,c in cells.items() if not c.get('fallback'))
        if arm == 'coplanar-anchor-budget' and sum(accepted.values()) > len(baseline):
            donation_count = sum(accepted.values())
            rejected.update({cid: dict(reason='total donation exceeds incumbent group', donor_blocks=count,
                                       total_donor_blocks=donation_count, incumbent_blocks=len(baseline))
                             for cid, count in accepted.items()})
            accepted = {}
        result['arms'][arm] = dict(score=row['candidate'], accepted=[])
        if guard:
            result['arms'][arm]['decoded_sha256'] = result['baseline_decoded_sha256']
        if rejected:
            result['arms'][arm]['guard_rejections'] = rejected
        if not accepted:
            continue
        folder = out/name/arm
        folder.mkdir(parents=True,exist_ok=True)
        pack = folder/'reconstruction.zip'
        write_pack(pack,{p:m.removeprefix('minecraft:') for p,m in blocks.items()},JAVA_26_3_FORMAT)
        packs.append((arm, folder,pack,dict(assembly,assigned=assigned,size=len(blocks)),origins,accepted))
    if packs or sample:
        reference = load_reference(case)
        before = {tuple(r[:3]):r[3] for r in read(integrated/name/'aligned.json.gz' if row['accepted']
                                                  else root/'aligned-placements.json.gz')}
        if guard:
            rescored, realigned = score_export(case, current, dict(assembly, assigned=main['assigned'],
                                                                  size=len(baseline)), reference=reference)
            assert rescored == row['candidate'], name
            assert realigned == before, name
            result['baseline_rescored'] = True
        for arm,folder,pack,assembled,origins,accepted in packs:
            score,paired,native,offsets,details = assess(case,folder,pack,assembled,origins,charts,reference,before,
                                                         row['candidate'] if guard else None)
            result['arms'][arm].update(score=score, paired=paired, native=native, accepted=list(accepted),
                                       origins=origins, native_offset_votes=offsets, **details)
            if guard:
                result['arms'][arm]['donated_blocks'] = accepted
                result['arms'][arm]['decoded_sha256'] = decoded_fingerprint(decoded_pack(pack))
    save(out/name/'receipt.json',result)
    if packs or not guard:
        print(name,[(a,v.get('paired')) for a,v in result['arms'].items()],flush=True)
    return result


def full_guard(args):
    groups = {}
    all_rows = []
    with ProcessPoolExecutor(args.workers) as pool:
        for label, count in GUARDS.items():
            src = args.bank / ('guard-' + label) / 'appearance'
            integrated = args.integrated / label
            cases = read(src / 'fixtures.json')['cases']
            scores = read(integrated / 'rows.json.gz')
            incumbent = {row['id']: row for row in scores}
            assert len(cases) == len(scores) == len(incumbent) == count
            assert {case['id'] for case in cases} == incumbent.keys()
            tasks = [pool.submit(run, case, src, integrated, incumbent[case['id']], args.out / label,
                                 GUARD_ARMS, True, i in (0, count // 2, count - 1))
                     for i, case in enumerate(cases)]
            rows = [task.result() for task in tasks]
            groups[label] = summarize_guard(rows)
            for field in ('geometry', 'scores'):
                assert groups[label]['baseline'][field] == read(integrated / 'summary.json')['candidate'][field]
            all_rows.extend(rows)
            save(args.out / 'partial.json', groups)
            print(label, groups[label], flush=True)
    groups['all'] = summarize_guard(all_rows)
    save(args.out / 'guard.json', groups)


def summarize_guard(rows):
    output = dict(cases=len(rows), baseline_rescored=sum(bool(row.get('baseline_rescored')) for row in rows),
                  current_attach=sum(row['current_attach'] for row in rows))
    for arm in ('baseline', *GUARD_ARMS):
        scores = [r['baseline'] if arm == 'baseline' else r['arms'][arm]['score'] for r in rows]
        output[arm] = dict(geometry=pooled_scores([s['geometry'] for s in scores]),
                           scores=pooled_typed([s['scores'] for s in scores]),
                           registration=Counter(s['registration_status'] for s in scores))
        if arm == 'baseline':
            continue
        selected = [row['arms'][arm] for row in rows if row['arms'][arm]['accepted']]
        paired = Counter()
        native = Counter()
        for candidate in selected:
            paired.update(candidate['paired'])
            native.update(candidate['native'])
        output[arm].update(changed=len(selected), paired=paired, native=native)
    return output


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ('bank','integrated','out'):
        p.add_argument(key,type=Path)
    p.add_argument('round',choices=['debug','transfer','guard'])
    p.add_argument('--workers', type=int, default=4)
    args=p.parse_args()
    if args.round == 'guard':
        full_guard(args)
        return
    rows=[]
    for label in ('noon','morning-full','afternoon-full','new-layouts','additional-views'):
        src=args.bank/('guard-'+label)/'appearance'
        integrated=args.integrated/label
        incumbent={r['id']:r for r in read(integrated/'rows.json.gz')}
        for c in read(src/'fixtures.json')['cases']:
            name=c['id']
            if args.round=='debug':
                keep=name in DEBUG
            else:
                idx=int(name.split('-')[1]) if name.startswith('front-') else 0
                keep=((label=='noon' and idx in TRANSFER_NOON) or (label=='afternoon-full' and idx in TRANSFER_PM)
                      or name in TRANSFER_LAYOUTS)
            if keep:
                rows.append(run(c,src,integrated,incumbent[name],args.out))
    assert len(rows)==(5 if args.round=='debug' else 18)
    scores={}
    for arm in ('baseline',*ARMS):
        sl=[r['baseline'] if arm=='baseline' else r['arms'][arm]['score'] for r in rows]
        scores[arm]={f:pooled_scores([s[f] for s in sl]) for f in ('geometry','scores')}
    save(args.out/(args.round+'.json'),dict(ids=[r['id'] for r in rows],scores=scores))


if __name__=='__main__':
    main()

