"""Replay an independent unit-grid metric lift on frozen visible-only Floating charts."""
import argparse
from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference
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
from engine.geometry import project
from engine.surface_model import intrinsic, SETTINGS


DEBUG = {'validation-cloister3-cool-high-right','front-060-terrace-full-afternoon',
         *('front-080-gabled-hall-full-' + light for light in ('morning','afternoon','noon'))}
TRANSFER_NOON = {5,16,31,33,47,51,75,81,91,96}
TRANSFER_PM = {32,88,66,94}
TRANSFER_LAYOUTS = {'validation-cloister1-earth-high-right','validation-cloister2-cool-low-left',
                    'test-twinspire1-earth-high-right','train-arcbridge3-earth-low-left'}
ARMS = ('permissive','consistent','uncertain-depth-toward-anchor')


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
    lifts = {c['id']:lift(c,k) for c in charts if c['method'] in GRID_METHODS}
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


def assess(case, target, pack, assembly, origins, charts, reference, before):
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
    return score,paired,attribution(gained,registered,audited,faces,blocks)['categories'],offsets


def run(case, src, integrated, row, out):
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
    packs = []
    for arm in ARMS:
        origins, blocks, assigned = dict(main['origins']),dict(baseline),set(main['assigned'])
        accepted = []
        for diag,target,cells in sorted(options,key=lambda x:-x[0]['witnesses']):
            if arm=='consistent' and (diag['spread']>.75 or diag['angle']>6):
                continue
            if arm=='uncertain-depth-toward-anchor':
                step = np.array(diag['ambiguous_adjustment'])
                if np.any(step):
                    target = (np.array(target)+step).tolist()
                    cells = {tuple((np.array(p)+step).tolist()):c for p,c in cells.items()}
                    donor = next(c for c in charts if c['id']==diag['donor'])
                    n = abs(donor['normal_axis'])-1
                    siblings = [other for other in charts if other['id'] in origins and
                                abs(other['normal_axis'])==n+1 and
                                SPLIT_SUFFIX.sub('',other['id'])==SPLIT_SUFFIX.sub('',donor['id'])]
                    if any(target[n]==origins[other['id']][n] for other in siblings):
                        continue
            if cells.keys() & blocks.keys():
                continue
            cid = diag['donor']
            origins[cid] = target
            accepted.append(cid)
            blocks.update({p:c['block_id'] for p,c in cells.items()})
            assigned.update(p for p,c in cells.items() if not c.get('fallback'))
        if not accepted:
            result['arms'][arm] = dict(score=row['candidate'],accepted=[])
            continue
        folder = out/name/arm
        folder.mkdir(parents=True,exist_ok=True)
        pack = folder/'reconstruction.zip'
        write_pack(pack,{p:m.removeprefix('minecraft:') for p,m in blocks.items()},JAVA_26_3_FORMAT)
        packs.append((arm, folder,pack,dict(assembly,assigned=assigned,size=len(blocks)),origins,accepted))
    if packs:
        reference = load_reference(case)
        before = {tuple(r[:3]):r[3] for r in read(integrated/name/'aligned.json.gz' if row['accepted']
                                                  else root/'aligned-placements.json.gz')}
        for arm,folder,pack,assembled,origins,accepted in packs:
            score,paired,native,offsets = assess(case,folder,pack,assembled,origins,charts,reference,before)
            result['arms'][arm] = dict(score=score,paired=paired,native=native,accepted=accepted,origins=origins,
                                       native_offset_votes=offsets)
    save(out/name/'receipt.json',result)
    print(name,[(a,v.get('paired')) for a,v in result['arms'].items()],flush=True)
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ('bank','integrated','out'):
        p.add_argument(key,type=Path)
    p.add_argument('round',choices=['debug','transfer'])
    args=p.parse_args()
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

