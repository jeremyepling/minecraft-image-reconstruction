"""Replay bounded wall-grid choices through the current Floating assembler and material writer."""

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference
from benchmark.expanded_wall_rulers import resample
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import border_filter, native_mask
from benchmark.floating_selective_replay import assemble_arm
from benchmark.mask_blocks import decoded_pack
from engine.floating_sky import sky_support
from engine.geometry import UNIT, project
from runtime.mode import image_only


REVISION = 'c23fd2c42fcbedbeb189f809c78a09cc7f130bab'
COHORTS = dict(noon='noon', **{'new-layouts': 'layouts', 'afternoon-full': 'afternoon',
                             'additional-views': 'additional-views', 'morning-full': 'morning'})
DEVELOPMENT = {'front-060-terrace-full-afternoon', 'front-080-gabled-hall-full-afternoon',
               'validation-cloister3-cool-high-right'}
FEATURES = ('atlas_coverage_delta', 'confident_cells_delta', 'density_log_ratio', 'join_delta',
            'orientation_resolved', 'kept_chart', 'atlas_change_fraction', 'edge_delta',
            'anchor_cell_fraction', 'same_sprite_pairs_delta')


def source_root(runs, cohort):
    if cohort == 'noon':
        return runs / 'front100-expanded-split-border-20261128'
    if cohort in ('afternoon-full','morning-full'):
        return runs / 'front100-lighting-material-round' / f'{cohort.removesuffix("-full")}-baseline'
    return runs / 'floating-grid-headroom-round/baseline' / cohort


def current_pack(case, cohort, runs, guard, chart_root, score):
    key = case['id']
    archived = guard / cohort / key
    row = read(archived / 'receipt.json')
    selected = row['arms']['coplanar-anchor-budget']
    anchored = runs / 'floating-appearance-grid-promotion/anchored-replay-integrity' / cohort / key
    if selected['accepted']:
        base = archived / 'coplanar-anchor-budget/reconstruction.zip'
        atlas_tag = 'combined-' + cohort
    else:
        base = (anchored if row['current_attach'] else chart_root) / 'reconstruction.zip'
        atlas_tag = 'fixed-' + COHORTS[cohort]
    path = (runs / 'floating-grid-depth-next-round/atlas' / atlas_tag
            / 'projected-consensus' / key / 'reconstruction.zip')
    pack = path if score['changed'] else base
    if digest(pack) != score['score']['pack_sha256']:
        raise ValueError(f'Saved current pack has changed: {pack}')
    return pack, selected.get('origins', row['current_origins']), read(chart_root/'assembly.json')


def proposed_matrices(chart, old_charts, receipt):
    h = np.asarray(chart['H'])
    options = {}
    anchor = np.median([(c['u']+.5,c['v']+.5) for c in chart['cells']], axis=0)
    for name, scale in (('half pitch', .5), ('double pitch', 2.)):
        if scale == .5 and len(chart['cells']) > 1600:
            continue
        u, v = anchor * (1. - scale)
        options[name] = h @ [[scale, 0, u], [0, scale, v], [0, 0, 1]]
    old = next((p for p in old_charts if p['id'] == chart['id']), None)
    if old is not None:
        options['previous grid'] = np.asarray(old['H'])
    for name, details in receipt.get('paired', {}).items():
        if name not in ('direction', 'repeat-combined', 'phase', 'forced-phase'):
            continue
        options[name] = np.asarray(details['H'])
    unique = [h]
    for name, matrix in options.items():
        if not any(np.allclose(matrix, other, rtol=1e-8, atol=1e-8) for other in unique):
            unique.append(matrix)
            yield name, matrix


def replace_chart(chart, matrix, mask, rgb, sky):
    original = np.asarray(chart['H'])
    uv = {(c['u'], c['v']) for c in chart['cells']}
    points = np.column_stack(np.nonzero(mask)[::-1]) + .5
    source_bins = np.floor(project(np.linalg.inv(original), points)).astype(int)
    retained = np.fromiter((tuple(p) in uv for p in source_bins), dtype=bool, count=len(points))
    if not retained.any():
        return None
    new_bins = project(np.linalg.inv(matrix), points[retained][::4])
    if not np.isfinite(new_bins).all() or (abs(new_bins) > 10_000).any():
        return None
    candidate = resample(chart, matrix, mask, rgb, points[retained])
    if not candidate['cells']:
        return None
    candidate.pop('export_uv', None)
    candidate.pop('export_cells', None)
    baseline_allowed = set(map(tuple, chart.get('export_uv', uv)))
    new_uv = np.array([(c['u'], c['v']) for c in candidate['cells']])
    old_uv = np.floor(project(np.linalg.solve(original, matrix), new_uv+.5)).astype(int)
    for cell, old in zip(candidate['cells'], old_uv, strict=True):
        # Keep a verified ID if the changed crop still depicts the same native face.
        key = tuple(old)
        if key in uv:
            cell['_old_uv'] = key
    candidate = border_filter([candidate], sky)[0][0]
    eligible = set(map(tuple, candidate.get('export_uv', new_uv)))
    candidate['export_uv'] = [p.tolist() for p, q in zip(new_uv, old_uv, strict=True)
                              if tuple(q) in baseline_allowed and tuple(p) in eligible]
    return candidate


def retain_materials(earlier, candidate):
    h, next_h = np.asarray(earlier['H']), np.asarray(candidate['H'])
    earlier_cells = {(c['u'], c['v']): c for c in earlier['cells']}
    for cell in candidate['cells']:
        ref = earlier_cells.get(cell.pop('_old_uv', None))
        if ref is None:
            continue
        a = project(h, UNIT + [ref['u'], ref['v']]).astype(np.float32)
        b = project(next_h, UNIT + [cell['u'], cell['v']]).astype(np.float32)
        area_a, area_b = cv2.contourArea(a), cv2.contourArea(b)
        intersect, _ = cv2.intersectConvexConvex(a, b)
        if intersect >= .70*max(1e-8, area_a + area_b - intersect):
            cell.update(block_id=ref['block_id'], confidence=ref.get('confidence', 0.),
                        fallback=ref.get('fallback', False))


def chart_features(chart, gray, mask):
    cells = chart['cells']
    allowed = set(map(tuple, chart['export_uv'])) if 'export_uv' in chart else None
    used = [c for c in cells if allowed is None or (c['u'], c['v']) in allowed]
    verified = {(c['u'], c['v']): c['block_id'] for c in used if not c.get('fallback')}
    near = sum(verified.get((u+du,v+dv)) == material for (u,v),material in verified.items()
               for du,dv in ((1,0),(0,1)))
    edge = 0.
    if used:
        sample = used[::max(1, len(used)//192)]
        bins = np.asarray([(c['u'],c['v']) for c in sample])
        offsets = np.array([[.5,0.], [0.,.5], [.5,.25], [.25,.5]])
        points = np.floor(project(np.asarray(chart['H']), bins[:,None,:]+offsets)).astype(int)
        x = np.clip(points[...,0], 0, mask.shape[1]-1)
        y = np.clip(points[...,1], 0, mask.shape[0]-1)
        visible = mask[y,x].all(axis=1)
        values = gray[y,x][visible]
        if len(values):
            edge = float((values[:,:2].mean() - values[:,2:].mean()) / 255.)
    return dict(verified=len(verified)/max(1,len(used)), confidence=np.mean(
        [float(c.get('confidence',0)) for c in used]) if used else 0.,
        count=len(used), edge=edge, pairs=near/max(1,len(used)))


def vector(base, trial, current, assembly, cid):
    chart_origins, blocks, old = current
    return dict(atlas_coverage_delta=trial['verified']-base['verified'],
                confident_cells_delta=trial['confidence']-base['confidence'],
                density_log_ratio=float(np.log((1+trial['count'])/(1+base['count']))),
                join_delta=len(assembly['joins'])-len(old['joins']),
                orientation_resolved=int(bool(assembly['orientation'])),
                kept_chart=int(cid in assembly['selected_origins']),
                atlas_change_fraction=assembly['projected_material']['changed']/max(1,assembly['size']),
                edge_delta=trial['edge']-base['edge'],
                anchor_cell_fraction=sum(cid_ in chart_origins for cid_ in assembly['selected_origins']) /
                max(1,len(chart_origins)),
                same_sprite_pairs_delta=trial['pairs']-base['pairs'])


def native_lookup(charts, origins, coords):
    from benchmark.relative_face_assembly import axis_vector
    by_id = {c['id']:c for c in charts}
    visible = {}
    for cid in sorted(origins, key=lambda key: -by_id[key].get('confidence',0.)):
        chart = by_id[cid]
        u,v = (axis_vector(a) for a in chart['axes'])
        n = axis_vector(chart['normal_axis'])
        at = np.asarray(origins[cid])+np.minimum(0,u)+np.minimum(0,v)-np.maximum(0,n)
        allowed = set(map(tuple,chart['export_uv'])) if 'export_uv' in chart else None
        for cell in chart['cells']:
            uv = cell['u'],cell['v']
            if allowed is not None and uv not in allowed:
                continue
            xyz = tuple((at+uv[0]*u+uv[1]*v).tolist())
            if xyz in coords and xyz not in visible:
                visible[xyz] = dict(xyz=xyz, chart=cid, uv=uv,
                                    quad=project(np.asarray(chart['H']),UNIT+uv))
    if visible.keys() != coords:
        raise ValueError('Source chart projection does not cover the decoded placement pack')
    return visible


def native_votes(cells, score, points, reference, recorded):
    from benchmark.front100_grid_match_provenance import attribution, audit_cells
    from benchmark.relative_face_scoring import _yaw
    if not points:
        return {}
    registered = {tuple(int(a+b) for a,b in zip(_yaw(p,score['yaw_quarters']),score['translation'])): c
                  for p,c in cells.items()}
    audited, _ = audit_cells([registered[p] for p in points], *recorded)
    return attribution(points, registered, audited, recorded[1], recorded[2])['categories']


def run(job):
    runs, guard, cohort, case, archive, score, out = job
    cv2.setNumThreads(1)
    key = case['id']
    saved_row = out/'cases'/f'{key}.json.gz'
    if saved_row.is_file():
        previous = read(saved_row)
        if previous['source'] == case['rgb_sha256']:
            return previous
    source = Path(case['variants']['original']['image'])
    packet_dir = runs/'floating-grid-headroom-round/grid-bank'/f'guard-{cohort}'/'appearance/original'/key
    packet_file = packet_dir/'charts.json'
    packet = read(packet_file)
    earlier = source_root(runs,cohort)/'original'/key
    plane_file = earlier/'source-handoff/surfaces.json'
    if digest(source) != case['rgb_sha256'] or digest(plane_file) != packet['surfaces_sha256']:
        raise ValueError(f'Unexpected source handoff: {key}')
    if archive and digest(packet_file) != archive['charts_sha256']:
        raise ValueError(f'Changed chart bank: {key}')
    case_out = out/key
    planes = read(plane_file)['planes']
    pack, origins, old_assembly = current_pack(case,cohort,runs,guard,packet_dir,score)
    base_pack = decoded_pack(pack)
    baseline = score['score']
    row = dict(id=key, family=case['family'], cohort=cohort, source=case['rgb_sha256'],
               reference_sha256=case['reference_sha256'], baseline=baseline, options=[])
    parts = {p['id']: p for p in planes}
    priority = [c for c in packet['charts'] if len(c['cells']) >= 12 and c['id'] in parts]
    if not priority:
        return row
    wall = max(priority,key=lambda c:len(c['cells']))
    with Image.open(source) as opened:
        image = opened.convert('RGB')
    rgb = np.asarray(image)
    mask = native_mask(parts[wall['id']],image.size) & ~sky_support(image)
    if mask.sum() < 1000:
        return row
    sky = sky_support(image)
    gray = cv2.magnitude(cv2.Sobel(rgb.mean(2).astype(np.float32),-1,1,0)/4.,
                         cv2.Sobel(rgb.mean(2).astype(np.float32),-1,0,1)/4.)
    base_features = chart_features(wall,gray,mask)
    proposed = []
    with image_only():
        for name, matrix in proposed_matrices(wall,read(earlier/'charts.json')['charts'],archive):
            directory = case_out/name.replace(' ','-')
            candidate = None
            cached = (directory/'assembly.json').is_file() and (directory/'reconstruction.zip').is_file()
            if cached:
                report = read(directory/'assembly.json')
                oriented = read(directory/'oriented-charts.json')['charts']
                candidate = next((c for c in oriented if c['id']==wall['id']),None)
            if candidate is None:
                candidate = replace_chart(wall,matrix,mask,rgb,sky)
                if candidate is None:
                    continue
                retain_materials(wall,candidate)
            if not cached:
                directory.parent.mkdir(parents=True,exist_ok=True)
                modified = dict(packet, charts=[candidate if c['id']==wall['id'] else c for c in packet['charts']])
                report = assemble_arm(modified,planes,rgb,{},2.5,directory,save_trace=True,appearance_join=True,
                                      coplanar_placement=True,projected_material=True)
            features = vector(base_features,chart_features(candidate,gray,mask),(origins,base_pack,old_assembly),
                              report,wall['id'])
            proposed.append((name,directory,report,features))
    if not proposed:
        return row
    from benchmark.floating_appearance_join_replay import native_reference
    from benchmark.relative_face_scoring import _yaw
    reference = load_reference(case)
    recorded = native_reference(case,reference)
    if baseline['registration_status'] == 'resolved':
        before = {tuple(int(a+b) for a,b in zip(_yaw(p,baseline['yaw_quarters']),baseline['translation']))
                  for p in base_pack}
    else:
        before = set()
    old_cells = native_lookup(read(packet_dir/'oriented-charts.json')['charts'],origins,base_pack.keys())
    for name,directory,report,features in proposed:
        variant, aligned = score_export(case,directory/'reconstruction.zip',report,reference=reference)
        after = aligned.keys()
        gained, lost = (after-before)&reference.truth.keys(), (before-after)&reference.truth.keys()
        target = decoded_pack(directory/'reconstruction.zip')
        cells = native_lookup(read(directory/'oriented-charts.json')['charts'],
                              report['selected_origins'],target.keys())
        paired = dict(gained=len(gained), lost=len(lost), gain_native=native_votes(cells,variant,gained,reference,recorded),
                      loss_native=native_votes(old_cells,baseline,lost,reference,recorded))
        row['options'].append(dict(name=name, features=features, score=variant, paired=paired,
                                   decoded_changed=target != base_pack))
    return row


def jobs(runs, guard, archive, out, debug_only, named_cohort):
    hist = {r['id']:r for key in ('transfer','development','camera-variants')
            for r in read(archive/f'{key}.json.gz')}
    atlas = runs/'floating-grid-depth-next-round/atlas'
    for cohort, label in COHORTS.items():
        variants = read(atlas/f'fixed-{label}'/'results.json.gz')
        chooser = {r['id']:r for r in variants['cases']}
        replacement = atlas/f'combined-{cohort}'/'results.json.gz'
        if replacement.is_file():
            chooser.update({r['id']:r for r in read(replacement)['cases']})
        fixture = runs/'floating-grid-headroom-round/grid-bank'/f'guard-{cohort}'/'appearance/fixtures.json'
        if variants['fixture_sha256'] != digest(fixture):
            raise ValueError(f'Changed manifest for {cohort}')
        for detail in read(fixture)['cases']:
            key = detail['id']
            selected = key in DEVELOPMENT
            enabled = (cohort == named_cohort if named_cohort else cohort in ('noon','new-layouts'))
            if (debug_only and selected) or (not debug_only and enabled):
                yield runs, guard, cohort, detail, hist.get(key,{}), chooser[key]['trials']['projected-consensus'], out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('runs','guard','grid_archive','out'):
        parser.add_argument(key,type=Path)
    parser.add_argument('--debug',action='store_true')
    parser.add_argument('--cohort', choices=COHORTS)
    parser.add_argument('--workers',type=int,default=4)
    args=parser.parse_args()
    rows, errors = [], {}
    with ProcessPoolExecutor(args.workers) as pool:
        pending = {pool.submit(run, job):job[3]['id']
                   for job in jobs(args.runs,args.guard,args.grid_archive,args.out,args.debug,args.cohort)}
        for future in as_completed(pending):
            try:
                row = future.result()
            except Exception as error:
                errors[pending[future]] = f'{type(error).__name__}: {error}'
                print(pending[future], errors[pending[future]], flush=True)
                continue
            rows.append(row)
            save(args.out/'cases'/f"{row['id']}.json.gz",row)
            print(row['id'],len(row['options']),flush=True)
    save(args.out/'bank.json.gz',dict(revision=REVISION, rows=sorted(rows,key=lambda r:r['id']),
                                      features=FEATURES,errors=errors))
    if errors:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
