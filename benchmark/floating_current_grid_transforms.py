"""Evaluator-only interventions in the two-dimensional projective chart handoff."""
from collections import Counter, defaultdict
from pathlib import Path
from itertools import combinations

import cv2
import numpy as np
from benchmark.expanded_baseline import read
from benchmark.expanded_score_validation import _native_owners
from benchmark.expanded_wall_rulers import jacobian, reference_chart
from benchmark.floating_package_rechecks import native_mask
from benchmark.front100_grid_match_provenance import face_overlap, owner_counts
from benchmark.full_block_lattice import verify_sprite
from benchmark.mobile_surface_evidence import parent
from engine.geometry import UNIT, project

FACTORS = ('dimensions', 'directions', 'origin', 'membership')
COMBINATIONS = tuple('-'.join(group) for n in range(2, 5) for group in combinations(FACTORS,n))
LOCAL_ARMS = (*FACTORS, 'chart-bundle', *COMBINATIONS)


def native_data(entry):
    frame = Path(entry['frame'])
    labels, pose = read(frame/'labels.json'), read(frame/'camera.json')
    with np.load(frame/'labels.npz', allow_pickle=False) as data:
        owners = data['face_id']
        _native_owners(labels, owners, data['depth_z'], pose)
    families = defaultdict(list)
    kinds = {b['id']:b.get('geometry_kind','full_cube') for b in labels['blocks']}
    for face in labels['faces']:
        if kinds[face['block']] != 'full_cube' or face['normal_world'][1]:
            continue
        normal = tuple(face['normal_world'])
        axis = next(i for i,n in enumerate(normal) if n)
        key = (normal, face['corners_world'][0][axis])
        families[key].append(face)
    return owners, families, kinds, np.asarray(labels['camera']['world_to_pixel_homogeneous'])


def indices(chart):
    allowed = set(map(tuple,chart['export_uv'])) if 'export_uv' in chart else None
    return np.array([(c['u'],c['v']) for c in chart['cells'] if allowed is None or (c['u'],c['v']) in allowed],
                    dtype=int).reshape(-1,2)


def translate(offset):
    t = np.eye(3)
    t[:2,2] = offset
    return t


def warps(h, ref, uv):
    """Match two axis magnitudes or two vanishing directions at one shared observed corner."""
    anchor = uv[np.argmin(np.linalg.norm(uv-np.median(uv,axis=0),axis=1))]
    point = project(h, anchor)
    true_uv = project(np.linalg.inv(ref), point)
    old, truth = jacobian(h,anchor), jacobian(ref,true_uv)
    old_size, ref_size = np.linalg.norm(old,axis=0), np.linalg.norm(truth,axis=0)
    cos = (old / old_size).T @ (truth / ref_size)
    order = np.array([0,1] if np.trace(abs(cos)) >= np.trace(abs(cos[:,::-1])) else [1,0])
    sign = np.where(cos[[0,1],order]>=0., 1., -1.)
    ratio = ref_size[order]/old_size
    dimensions = h @ translate(anchor) @ np.diag([*ratio,1.]) @ translate(-anchor)
    ref_denom = (ref @ np.r_[true_uv, 1.])[2]
    columns = ref[:,order] / ref_denom * (sign / ratio)
    directions = np.column_stack([columns, np.r_[point,1.]]) @ translate(-anchor)
    # This translates the grid on the existing surface while preserving the continuous
    # pitch and vanishing points at matched screenshot locations. Only this corner snaps.
    nearest = np.rint(true_uv)
    snapped = project(ref, nearest)
    origin = h @ translate(project(np.linalg.inv(h), snapped) - anchor)
    canonical = np.eye(3)
    canonical[:2,:2] = np.eye(2)[:,order] * sign
    complete = ref @ translate(nearest) @ canonical @ translate(-anchor)

    np.testing.assert_allclose(project(dimensions,anchor), point, atol=1e-6)
    np.testing.assert_allclose(project(directions,anchor), point, atol=1e-6)
    np.testing.assert_allclose(np.linalg.norm(jacobian(dimensions,anchor),axis=0),ref_size[order],rtol=1e-7)
    np.testing.assert_allclose(jacobian(directions,anchor),truth[:,order]*(sign/ratio),atol=1e-7)
    np.testing.assert_allclose(project(origin,anchor),snapped,atol=1e-6)
    corners = (uv[:,None]+UNIT).reshape(-1,2)
    bundle_uv = project(np.linalg.inv(ref),project(complete,corners))
    np.testing.assert_allclose(bundle_uv, np.rint(bundle_uv),atol=1e-5)
    # Evaluate the compromise over the whole source chart, rather than labelling
    # a best-fit anchor exact when spacing/directions drift elsewhere.
    source_at = project(h,uv+.5)
    exact_at = project(np.linalg.inv(ref),source_at)
    pitch_ratios = np.array([np.linalg.norm(jacobian(h,cell),axis=0) /
        np.linalg.norm(jacobian(ref,rr),axis=0)[order] for cell,rr in zip(uv+.5,exact_at)])
    after = project(np.linalg.inv(ref),project(origin,corners))
    drift = np.linalg.norm(after-np.rint(after),axis=1)
    matrices = {'':h, 'dimensions':dimensions, 'directions':directions, 'origin':origin,
                'dimensions-directions': ref @ translate(true_uv) @ canonical @ translate(-anchor),
                'bundle':complete}
    for pair in ('dimensions','directions','dimensions-directions'):
        fixed = matrices[pair]
        matrices[pair+'-origin'] = fixed @ translate(project(np.linalg.inv(fixed),snapped)-anchor)
    np.testing.assert_allclose(project(matrices['dimensions-directions-origin'],corners),
                               project(complete,corners),atol=1e-5)
    return matrices, dict(
        anchor_uv=anchor.tolist(), anchor_px=point.tolist(), snapped_px=snapped.tolist(),
        reference_pitch_ratio_uv=ratio.tolist(), axis_error_deg=np.rad2deg(np.arccos(abs(cos[[0,1],order]).clip(0,1))).tolist(),
        max_pitch_relative_error=float(abs(pitch_ratios-1).max()), phase_corner_p95_blocks=float(np.quantile(drift,.95)))


def footprint(h, uv, shape):
    canvas = np.zeros(shape, np.uint8)
    quads = project(h, uv[:,None]+UNIT)
    for quad in quads:
        if np.isfinite(quad).all() and np.max(abs(quad)) < 1e6:
            cv2.fillConvexPoly(canvas, np.int32(np.rint((quad-.5)*16)), 1, shift=4)
    return canvas.astype(bool)


def membership(chart, h, faces, owners, rgb, preserve_material):
    """Offer a frozen-ruler bin only when a projected face has native majority and whole-face IoU."""
    source = {(c['u'],c['v']):c for c in chart['cells']}
    kept = {}
    for face in faces:
        # Project the center in 3D via the diagonal intersection; polygon centroid differs under perspective.
        q = np.asarray(face['corners_px'])
        diagonal = np.cross(np.cross(*np.c_[q[[0,2]],np.ones(2)]), np.cross(*np.c_[q[[1,3]],np.ones(2)]))
        center = diagonal[:2]/diagonal[2]
        cell = tuple(np.floor(project(np.linalg.inv(h),center)).astype(int))
        if cell in kept:
            continue
        quad = project(h, UNIT+cell)
        if not np.isfinite(quad).all() or np.max(abs(quad))>1e6:
            continue
        counts = owner_counts(quad,owners)
        if counts.get(face['id'],0)*2 <= sum(counts.values()) or face_overlap(quad,face)[0]<.50:
            continue
        if preserve_material and cell in source:
            item = source[cell]
        else:
            texture = verify_sprite(rgb,quad[[3,2,1,0]])
            item = dict(u=int(cell[0]),v=int(cell[1]),block_id=texture[0] if texture else 'smooth_stone',
                        confidence=texture[2] if texture else 0.,fallback=texture is None)
        kept[cell] = item
    modified = dict(chart, H=h.tolist(), cells=list(kept.values()))
    if 'export_uv' in chart:
        modified['export_uv'] = [[int(i) for i in uv] for uv in kept]
    return modified


def split_membership(source,selected,extend):
    charts=[]
    for chart,target in zip(source['charts'],selected['charts'],strict=True):
        assert chart['id']==target['id'] and chart['H']==target['H']
        source_uv=set(map(tuple,indices(chart)))
        selected_uv=set(map(tuple,indices(target)))
        source_by_uv={(c['u'],c['v']):c for c in chart['cells']}
        target_by_uv={(c['u'],c['v']):c for c in target['cells']}
        if extend:
            desired=source_uv | selected_uv
            cells=list(chart['cells'])+[c for uv,c in target_by_uv.items() if uv not in source_by_uv]
        else:
            desired=source_uv & selected_uv
            cells=[c for uv,c in source_by_uv.items() if uv in desired]
        result=dict(chart,cells=cells)
        if 'export_uv' in chart:
            result['export_uv']=[list(map(int,uv)) for uv in sorted(desired)]
        assert set(map(tuple,indices(result)))==desired
        charts.append(result)
    return dict(source,charts=charts)


def native_face_id(h,uv,owners,faces):
    quad=project(h,UNIT+uv)
    if not np.isfinite(quad).all() or np.max(abs(quad))>1e6:
        return 0
    counts=owner_counts(quad,owners)
    fid=max(counts,key=counts.get,default=0)
    if fid in faces and counts[fid]*2>sum(counts.values()) and face_overlap(quad,faces[fid])[0]>=.50:
        return fid
    return 0


def restricted_reference_packet(entry,packet,offers):
    """Hold recorded grouping and H fixed while restricting to offered native whole faces."""
    owners,groups,_,_=native_data(entry)
    faces={f['id']:f for fs in groups.values() for f in fs}
    available=set(faces)
    if offers is not None:
        available=set()
        for chart in offers['charts']:
            if chart.get('normal_camera') is not None and abs(chart['normal_camera'][1])<.67:
                h=np.asarray(chart['H'])
                available.update(native_face_id(h,uv,owners,faces) for uv in indices(chart))
        available.discard(0)
    charts=[]
    for chart in packet['charts']:
        h=np.asarray(chart['H'])
        cells=[c for c in chart['cells'] if native_face_id(h,(c['u'],c['v']),owners,faces) in available]
        charts.append(dict(chart,cells=cells))
    return dict(packet,charts=charts)


def missing_face_reasons(owners,faces,planes,changes,missing):
    histograms={p['id']:np.bincount(owners[native_mask(p,owners.shape[::-1])],minlength=int(owners.max())+1)
                for p in planes if p.get('support') and p.get('normal_camera') is not None and abs(p['normal_camera'][1])<.67}
    reasons=defaultdict(list)
    for fid in sorted(missing):
        face=faces[fid]
        normal=face['normal_world']
        axis=next(i for i,v in enumerate(normal) if v)
        coord=face['corners_world'][0][axis]
        majority={pid for pid,hits in histograms.items() if 2*hits[fid]>=face['visible_pixels']}
        candidates=[r for cid,r in changes.items() if parent(cid) in majority]
        matching=[r for r in candidates if r.get('direction')==normal and r.get('plane')==coord and r['reason']=='edited']
        reason=('outside majority mask' if not majority else 'parent mask has no source grid' if not candidates else
                'no source grid represents this plane' if not matching else 'owned plane but excluded by membership')
        reasons[reason].append(fid)
    return dict(reasons)


def supplement_packets(entry,packet,recorded,changes,planes):
    """Add only genuinely missing whole-face inputs to the corrected source-chart bundle."""
    owners,groups,_,_=native_data(entry)
    faces={f['id']:f for fs in groups.values() for f in fs}
    local={native_face_id(np.array(c['H']),uv,owners,faces) for c in packet['charts'] for uv in indices(c)}
    native_by_chart=[]
    for chart in recorded['charts']:
        h=np.array(chart['H'])
        native_by_chart.append([native_face_id(h,(c['u'],c['v']),owners,faces) for c in chart['cells']])
    offered={fid for fs in native_by_chart for fid in fs if fid}
    reasons=missing_face_reasons(owners,faces,planes,changes,offered-local)
    missing_masks=set(reasons.get('parent mask has no source grid',[]))
    missing_planes=set(reasons.get('no source grid represents this plane',[]))
    out={}
    for arm,wanted in [('add-ungridded-masks',missing_masks),('add-missing-planes',missing_planes),
                       ('add-masks-and-planes',missing_masks|missing_planes)]:
        addition=[]
        for chart,ids in zip(recorded['charts'],native_by_chart,strict=True):
            slots=[c for c,fid in zip(chart['cells'],ids,strict=True) if fid in wanted]
            if slots:
                addition.append(dict(chart,id='supplement-'+chart['id'],cells=slots))
        out[arm]=dict(packet,charts=packet['charts']+addition)
    return out


def complete_visible_packet(entry,packet,planes,rgb,masked):
    """Reference wall components with exact projected units; choose every ID from the source crop."""
    from benchmark.full_block_lattice import atlas
    from engine.atlas_count import rank_tile

    owners, families, kinds, camera = native_data(entry)
    axis_basis = camera[:,:3].copy()
    axis_basis[:2] -= (np.asarray(owners.shape[::-1]) / 2)[:,None] * axis_basis[2]
    axis_basis /= np.linalg.norm(axis_basis,axis=1,keepdims=True)
    mask_bank = [native_mask(p,owners.shape[::-1]) for p in planes if p.get('support')
                 and p.get('normal_camera') is not None and abs(p['normal_camera'][1])<.67] if masked else []
    hits = np.array([np.bincount(owners[m],minlength=int(owners.max())+1) for m in mask_bank])
    groups = defaultdict(list)
    for group in families.values():
        for face in group:
            fid=face['id']
            if masked and (not len(hits) or 2*hits[:,fid].max()<face['visible_pixels']):
                continue
            groups[(face['surface_id'],tuple(face['normal_world']))].append(face)
    texels=np.stack(np.meshgrid(*[(np.arange(16)+.5)/16]*2),axis=-1)
    charts=[]
    # Archived exact-grid order is first encounter by ascending visible face ID.
    for index,((_,normal),group) in enumerate(sorted(groups.items(),key=lambda pair:min(f['id'] for f in pair[1]))):
        group=sorted(group,key=lambda f:f['id'])
        h,_ = reference_chart(group,kinds,camera)
        inverse=np.linalg.inv(h)
        cells=[]
        for face in group:
            coord=project(inverse,np.asarray(face['corners_px']))
            uv=np.rint(coord.min(0)).astype(int)
            np.testing.assert_allclose(np.sort(coord,axis=0),np.sort(UNIT+uv,axis=0),atol=1e-6)
            x,y = np.floor(project(h,uv+texels)).astype(int).transpose(2,0,1)
            keep=(x>=0)&(x<owners.shape[1])&(y>=0)&(y<owners.shape[0])
            x,y=x.clip(0,owners.shape[1]-1),y.clip(0,owners.shape[0]-1)
            keep &= owners[y,x]==face['id']
            if masked:
                keep &= mask_bank[np.argmax(hits[:,face['id']])][y,x]
            result=rank_tile(dict(rgb=rgb[y,x],mask=keep),atlas())
            cells.append(dict(u=int(uv[0]),v=int(uv[1]), block_id=result['block_id'] or 'smooth_stone',
                              fallback=result['block_id'] is None,
                              confidence=max(0.,result['evidence'].get('correlation',0.))))
        charts.append(dict(id=f'recorded-wall-{index}',H=h.tolist(),normal_camera=(axis_basis@normal).tolist(),
                           cells=cells,confidence=1.))
    return dict(packet,charts=charts)


def make_options(entry, packet, planes, rgb):
    owners, families, kinds, camera = native_data(entry)
    lookup = {f['id']:key for key,group in families.items() for f in group}
    by_plane = {p['id']:p for p in planes}
    refs = {}
    masks, prepared, evidence = {}, {}, {}
    for chart in packet['charts']:
        cid = chart['id']
        pid = parent(cid)
        uv = indices(chart)
        if not len(uv) or not chart.get('H') or pid not in by_plane or not by_plane[pid].get('support'):
            evidence[cid] = dict(reason='no source wall or footprint')
            continue
        if pid not in masks:
            mask = native_mask(by_plane[pid],owners.shape[::-1])
            masks[pid] = mask, np.bincount(owners[mask],minlength=int(owners.max())+1)
        mask, _ = masks[pid]
        h = np.asarray(chart['H'])
        hits = owners[footprint(h,uv,owners.shape) & mask]
        freq = Counter()
        for fid,n in zip(*np.unique(hits,return_counts=True)):
            if fid in lookup:
                freq[lookup[fid]] += int(n)
        if not freq:
            evidence[cid] = dict(reason='no observed wall pixels')
            continue
        key, hit = freq.most_common(1)[0]
        evidence[cid] = dict(reason='mixed plane', pixels=len(hits), strongest_wall_pixels=hit,
                             direction=list(key[0]), plane=key[1])
        if hit*2 <= len(hits):
            continue
        if key not in refs:
            refs[key] = reference_chart(families[key],kinds,camera)
        ref,error = refs[key]
        transforms, props = warps(h,ref,uv)
        evidence[cid].update(props, reason='edited', max_corner_px=error)
        prepared[cid] = dict(pid=pid, key=key, options=transforms, uv=uv, h=h,
                             centers=project(h,uv+.5), faces=[])
    # A parent mask can contain several split charts. Assign each majority-covered
    # recorded face once per parent, to its closest source footprint on that plane.
    groups = defaultdict(list)
    for cid, item in prepared.items():
        groups[(item['pid'],item['key'])].append(cid)
    for (pid,key), siblings in groups.items():
        hits = masks[pid][1]
        for face in families[key]:
            if hits[face['id']]*2 <= face['visible_pixels']:
                continue
            center = np.asarray(face['corners_px']).mean(0)
            owner = min(siblings,key=lambda cid: np.min(np.linalg.norm(prepared[cid]['centers']-center,axis=1)))
            prepared[owner]['faces'].append(face)
    options = {arm:[] for arm in LOCAL_ARMS}
    for chart in packet['charts']:
        cid = chart['id']
        item = prepared.get(cid)
        if item is None:
            for out in options.values():
                out.append(chart)
            continue
        t = item['options']
        for arm in ('directions','dimensions','origin'):
            options[arm].append(dict(chart,H=t[arm].tolist()))
        subset = membership(chart,item['h'],item['faces'],owners,rgb,True)
        exact = membership(chart,t['bundle'],item['faces'],owners,rgb,False)
        options['membership'].append(subset)
        options['chart-bundle'].append(exact)
        for name in COMBINATIONS:
            apply_membership = name.endswith('-membership')
            geometry = name.removesuffix('-membership')
            h = t[geometry]
            edit = membership(chart,h,item['faces'],owners,rgb,True) if apply_membership else dict(chart,H=h.tolist())
            options[name].append(edit)
        evidence[cid].update(source_cells=len(item['uv']), assigned_faces=len(item['faces']),
                             supported_members=len(subset['cells']), bundle_members=len(exact['cells']))
    return {k:dict(packet, charts=v) for k,v in options.items()}, evidence
