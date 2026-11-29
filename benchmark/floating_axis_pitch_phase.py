"""Source-only direction, receiver pitch and phase ablations for frozen Appearance Grid charts."""
from argparse import ArgumentParser
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
import os

os.environ.update(OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1')
import cv2
import numpy as np
from PIL import Image
from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_wall_rulers import jacobian, resample
from benchmark.floating_appearance_join_replay import native_reference
from benchmark.expanded_scores import load_reference
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import native_mask, border_filter
from benchmark.floating_selective_replay import assemble_arm
from benchmark.front100_grid_match_provenance import audit_cells
from benchmark.full_block_lattice import atlas, verify_sprite
from engine.geometry import project, UNIT
from engine.floating_sky import sky_support

DEV = ('validation-cloister3-cool-high-right', 'front-060-terrace-full-afternoon',
       'front-080-gabled-hall-full-afternoon')
ARMS = ('direction', 'pitch', 'repeat-pitch', 'phase', 'combined', 'repeat-combined')

def transform(h, anchor, factor=1., phase=(0.,0.)):
    return h @ np.array([[factor,0,anchor[0]*(1-factor)+factor*phase[0]],
                         [0,factor,anchor[1]*(1-factor)+factor*phase[1]],[0,0,1.]])


def boundary_fit(h, anchor, mask, gray):
    """Select long segments near this mask including its external contour. Fit both VPs."""
    size = np.array(mask.shape[::-1])
    center = project(h, anchor)
    scale = float(max(size))
    norm = np.array([[1/scale,0,-center[0]/scale],[0,1/scale,-center[1]/scale],[0,0,1.]])
    contours,_ = cv2.findContours(mask.astype('B'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    polygons = [cv2.approxPolyDP(c,2.5,True).reshape(-1,2) for c in contours if cv2.contourArea(c)>100]
    edges = [np.c_[p,np.roll(p,-1,axis=0)] for p in polygons]
    lines = cv2.createLineSegmentDetector().detect(gray)[0]
    if lines is not None:
        lines = lines.reshape(-1,4)
        mid = np.rint((lines[:,:2]+lines[:,2:])/2).astype(int).clip(0,size-1)
        near = cv2.dilate(mask.astype('B'),np.ones((9,9),'B'))
        edges.append(lines[near[mid[:,1],mid[:,0]]>0])
    if not edges:
        return None, {}
    segments = np.concatenate(edges).reshape(-1,2,2)
    diff = segments[:,1]-segments[:,0]
    length = np.linalg.norm(diff,axis=1)
    mid = segments.mean(1)
    valid = length >= max(12., np.sqrt(mask.sum())*.12)
    derivative = jacobian(h,anchor)
    columns, support = [], []
    for axis in (0,1):
        vp = h[:,axis]
        predicted = vp[:2]-mid*vp[2]
        cosine = abs((predicted*diff).sum(1))/(np.linalg.norm(predicted,axis=1)*length+1e-9)
        selected = np.flatnonzero(valid & (cosine>np.cos(np.deg2rad(15))))
        if len(selected)<2:
            return None, dict(support=support+[len(selected)])
        xy = (segments[selected]-center)/scale
        homogeneous = np.concatenate((xy,np.ones((*xy.shape[:2],1))),axis=2)
        line = np.cross(homogeneous[:,0],homogeneous[:,1])
        line /= np.linalg.norm(line[:,:2],axis=1)[:,None]
        weights = length[selected].copy()
        for _ in range(3):
            _,_,vh = np.linalg.svd(line*np.sqrt(weights[:,None]),full_matrices=len(selected)<3)
            point = vh[-1]
            flow = point[:2]-xy.mean(1)*point[2]
            angular = abs(line@point)/np.maximum(1e-8,np.linalg.norm(flow,axis=1))
            weights = length[selected]/np.maximum(1,angular/.025)**2
        point = np.linalg.solve(norm,point)
        direction = point[:2]-center*point[2]
        signed = np.sign(direction@derivative[:,axis])
        columns.append(point*signed*np.linalg.norm(derivative[:,axis])/np.linalg.norm(direction))
        support.append(len(selected))
    local = np.column_stack([*columns,np.r_[center,1.]])
    return transform_origin(local, -anchor), dict(support=support)


def transform_origin(h, offset):
    return h @ np.array([[1.,0,offset[0]],[0,1.,offset[1]],[0,0,1.]])


def native(chart, refdata):
    ids,faces,blocks=refdata
    uv=np.array([[c['u'],c['v']] for c in chart['cells']])
    h=np.array(chart['H'])
    quads=project(h,uv[:,None]+UNIT)
    cells=[dict(chart=chart['id'],xyz=(i,0,0),quad=q.tolist()) for i,q in enumerate(quads)]
    audit,_=audit_cells(cells,ids,faces,blocks)
    matches=set()
    ratios=[]; angles=[]; phases=[]
    for i,row in enumerate(audit.values()):
        face=faces.get(row['dominant_face'])
        if not face or face['normal_world'][1]:
            continue
        if row['face_iou']>=.5 and row['dominant_pixels']>.5*row['pixels']:
            matches.add(row['dominant_face'])
        q=quads[i]
        corners=np.array(face['corners_px'])
        ref=cv2.getPerspectiveTransform(UNIT.astype('f'),corners.astype('f'))
        center=project(h,uv[i]+.5)
        ref_uv=project(np.linalg.inv(ref),center)
        a,b=jacobian(h,uv[i]+.5),jacobian(ref,ref_uv)
        similarity=abs((a/np.linalg.norm(a,axis=0)).T@(b/np.linalg.norm(b,axis=0)))
        order=[0,1] if np.trace(similarity)>=np.trace(similarity[:,::-1]) else [1,0]
        ratios.append(np.linalg.norm(a,axis=0)/np.linalg.norm(b[:,order],axis=0))
        angles.append(np.rad2deg(np.arccos(similarity[[0,1],order].clip(0.,1.))))
        phases.append(abs((ref_uv[order]%1)-.5))
    return dict(cells=len(cells),matches=len(matches),pitch_ratio_uv=np.median(ratios,axis=0).tolist() if ratios else [],
                angle_error_deg_uv=np.median(angles,axis=0).tolist() if angles else [],
                center_phase_error_blocks_uv=np.median(phases,axis=0).tolist() if phases else [])


def legacy_dir(runs,cohort):
    if cohort=='noon':
        return runs/'front100-expanded-split-border-20261128'
    if cohort.endswith('-full'):
        return runs/'front100-lighting-material-round'/(cohort.split('-')[0]+'-baseline')
    return runs/'floating-grid-headroom-round/baseline'/cohort




def trial_centers(h, xy):
    # Four neighbors per anchor let the texture test count evidence shared across a seam.
    anchors = np.floor(project(np.linalg.inv(h), xy)).astype(int)
    return np.unique((anchors[:, None] + np.asarray([[0,0], [1,0], [0,1], [1,1]])).reshape(-1,2), axis=0)


def seam_score(h, bins, rgb, mask):
    """Compare the photographed color jump at the boundary to two interior parallel lines."""
    t = np.linspace(.12, .88, 7)
    uv = np.stack((np.stack((t*0, t), axis=-1), np.stack((t, t*0), axis=-1)))
    values = []
    for axis in range(2):
        normal = np.eye(2)[axis]
        points = bins[:,None,None,:] + uv[axis,None,:,None,:] + normal * np.array([-.22,-.10,-.06,.06,.10,.22])[:,None]
        pix = project(h, points)
        xy = np.floor(pix).astype(int)
        valid = ((xy>=0) & (xy<np.array(mask.shape[::-1]))).all((-2,-1))
        xy = xy.clip(0,np.array(mask.shape[::-1])-1)
        valid &= mask[xy[...,1],xy[...,0]].all(-1)
        colors = rgb[xy[...,1],xy[...,0]].astype(float)
        jump = np.abs(colors[...,2,:] - colors[...,3,:]).mean(-1)
        flanks = (np.abs(colors[...,0,:]-colors[...,1,:]).mean(-1)
                  + np.abs(colors[...,4,:]-colors[...,5,:]).mean(-1)) / 2
        score = (jump-flanks)/(jump+flanks+5)
        values.append(float(score[valid].mean()) if valid.sum()>=18 else -1.)
    return values


def tile_score(h,bins,rgb,mask):
    # Require a nearly complete photographed cell, including its interior.
    f = np.linspace(.05,.95,7)
    uv = np.stack(np.meshgrid(f,f),axis=-1)
    coords = np.floor(project(h,bins[:,None,None]+uv)).astype(int)
    valid = ((coords>=0)&(coords<np.array(mask.shape[::-1]))).all((1,2,3))
    coords = coords.clip(0,np.array(mask.shape[::-1])-1)
    valid &= mask[coords[...,1],coords[...,0]].all((1,2))
    quads = project(h,bins[:,None]+UNIT)
    valid &= np.linalg.norm(quads-np.roll(quads,1,axis=1),axis=2).min(1)>=5.
    hits = {}
    for cell,quad in zip(bins[valid],quads[valid]):
        match = verify_sprite(rgb,quad[[3,2,1,0]])
        if match:
            hits[tuple(cell)] = match[2]
    pairs = [min(strength,hits[n]) for (u,v),strength in hits.items()
             for n in [(u+1,v),(u,v+1)] if n in hits]
    return dict(candidates=len(bins),visible=int(valid.sum()),hits=len(hits),pairs=len(pairs),
                adjacency=sum(pairs)/max(1,len(bins)),strength=sum(hits.values())/max(1,len(bins)))



def repeat_evidence(h,sites,rgb,mask):
    """Compare the photographed interiors of adjacent units at a dense set of visible receiver sites."""
    from engine.geometry import bilinear
    uv=np.floor(project(np.linalg.inv(h),sites))
    frac=(np.arange(6)+.5)/6
    inner=np.stack(np.meshgrid(frac,frac),axis=-1).reshape(36,2)
    blocks=uv[:,None,None]+np.asarray([[0,0],[1,0],[0,1]])[None,:,None]+inner
    pix=project(h,blocks)
    xy=np.floor(pix).astype(int)
    valid=((xy>=0)&(xy<np.array(mask.shape[::-1]))).all((-2,-1))
    xy=xy.clip(0,np.array(mask.shape[::-1])-1)
    valid &= mask[xy[...,1],xy[...,0]].all(-1)
    patches=bilinear(rgb,pix)
    color=patches.mean(-2)
    gray=patches.mean(-1)
    gray-=gray.mean(-1,keepdims=True)
    contrast=gray.std(-1)
    gray/=np.maximum(1,contrast[...,None])
    results=[]
    for nxt in (1,2):
        ok=valid[:,0]&valid[:,nxt]&(contrast[:,0]>2)&(contrast[:,nxt]>2)
        sim=(gray[:,0]*gray[:,nxt]).mean(-1)
        color_ok=np.abs(color[:,0]-color[:,nxt]).mean(-1)<15
        strong=ok&color_ok&(sim>.60)
        results.append(dict(comparable=int(ok.sum()),repeated=int(strong.sum()),
                            fraction=float(strong.sum()/max(1,ok.sum())),
                            median=float(np.median(sim[ok])) if ok.any() else 0.))
    return results



def source_sites(h, uv, n):
    # Far-apart occupied sites reduce dependence on any one edge or masonry repeat.
    uv = np.unique(uv,axis=0)
    pts = project(h,uv+.5)
    active = [int(np.argmin(np.linalg.norm(pts-np.median(pts,axis=0),axis=1)))]
    distance = np.full(len(pts),np.inf)
    for _ in range(min(n,len(uv))-1):
        distance = np.minimum(distance, np.linalg.norm(pts-pts[active[-1]],axis=1))
        active.append(int(np.argmax(distance)))
    return pts[active]


def rim_evidence(h, mask, gray):
    contours,_ = cv2.findContours(mask.astype('B'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    segments = []
    for contour in contours:
        poly = cv2.approxPolyDP(contour,2.5,True).reshape(-1,2)
        if len(poly)>2:
            segments.extend(zip(poly,np.roll(poly,-1,axis=0)))
    if not segments:
        return [],[]
    lines = np.asarray(segments)
    delta = lines[:,1]-lines[:,0]
    length = np.linalg.norm(delta,axis=1)
    mid = lines.mean(1)
    angles=[]
    for axis in range(2):
        vp=h[:,axis]
        dir=vp[:2]-vp[2]*mid
        cosine=np.abs((delta*dir).sum(1))/np.maximum(1e-9,length*np.linalg.norm(dir,axis=1))
        angles.append(np.degrees(np.arccos(cosine.clip(0,1))))
    return np.array(angles),length


def direction_proposal(h,anchor,mask,gray):
    fitted, receipt=boundary_fit(h,anchor,mask,gray)
    if fitted is None:
        return h,receipt
    a,length=rim_evidence(h,mask,gray)
    b,_=rim_evidence(fitted,mask,gray)
    if not len(a):
        return h,receipt
    old=[]; new=[]; counts=[]
    for axis in range(2):
        selected=(length>=max(12.,np.sqrt(mask.sum())*.12)) & (a[axis]<20)
        counts.append(int(selected.sum()))
        old.append(float(np.average(a[axis,selected],weights=length[selected])) if selected.any() else 90.)
        new.append(float(np.average(b[axis,selected],weights=length[selected])) if selected.any() else 90.)
    gain=np.array(old)-new
    accepted=min(receipt['support'])>=5 and min(counts)>=2 and gain.max()>=3 and gain.min()>=-.8
    receipt.update(rim_count=counts,rim_before=old,rim_after=new,accepted=bool(accepted))
    return fitted if accepted else h,receipt


def consider_handoff(h, anchor, sites, seam_sites, rgb, mask, stage):
    def evidence(mat):
        return tile_score(mat,trial_centers(mat,sites),rgb,mask)
    def seam(mat):
        return seam_score(mat, np.floor(project(np.linalg.inv(mat),seam_sites)).astype(int), rgb, mask)
    trials={}
    if stage=='pitch':
        for factor in (1.,.5,2.):
            mat=transform(h,anchor,factor)
            trials[str(factor)]=(mat,seam(mat))
        baseline='1.0'
    else:
        baseline='0,0'
        candidates=[]
        for du in range(-4,4):
            for dv in range(-4,4):
                mat=transform_origin(h,(du/8,dv/8))
                score=seam(mat)
                candidates.append((sum(score),du,dv,mat,score))
        best=sorted(candidates,key=lambda x:-x[0])[:4]
        zero=next(row for row in candidates if row[1:3]==(0,0))
        for _,du,dv,mat,score in [zero,*best]:
            trials[f'{du},{dv}']=(mat,score)
    data={key:dict(seam=seams,**evidence(mat)) for key,(mat,seams) in trials.items()}
    current=data[baseline]
    eligible=[]
    for key,row in data.items():
        gain=np.array(row['seam'])-current['seam']
        if (key!=baseline and row['pairs']>=3 and row['hits']>=5
                and row['adjacency']>=current['adjacency']+.035
                and row['strength']>=current['strength']+.025
                and gain.mean()>=.02 and gain.min()>=-.04):
            eligible.append(key)
    best=max(eligible,key=lambda k:data[k]['adjacency']) if eligible else baseline
    return trials[best][0],dict(options=data,selected=best),{k:mat for k,(mat,_) in trials.items()}


def choose_repeated_pitch(h,options,details,sites,rgb,mask):
    # The atlas can match a doubled crop to an unrelated masonry pattern. A second
    # pitch challenger demands independent repetition and seam evidence on both axes.
    candidates={}
    for key,mat in options.items():
        sample=repeat_evidence(mat,sites,rgb,mask)
        matches=tile_score(mat,trial_centers(mat,sites),rgb,mask)
        candidates[key]=dict(repeat=sample,tiles=matches,seam=details['options'][key]['seam'])
    base=candidates['1.0']
    choices=[]
    for key,v in candidates.items():
        if key=='1.0':
            continue
        tile=v['tiles']
        dr=np.array([a['median']-b['median'] for a,b in zip(v['repeat'],base['repeat'])])
        strength=[a['fraction'] for a in v['repeat']]
        seam=np.asarray(v['seam'])-base['seam']
        if (min(a['comparable'] for a in v['repeat'])>=12 and min(strength)>=.35
                and dr.min()>=.12 and tile['pairs']>=4 and tile['hits']>=8
                and seam.mean()>=.02 and seam.min()>=-.045):
            choices.append(key)
    if choices:
        selected=max(choices,key=lambda k:min(row['median'] for row in candidates[k]['repeat']))
    else:
        selected=details['selected']
    return options[selected],dict(selected=selected,options=candidates)


def footprint_chart(chart,h,mask,rgb,sky):
    # The original occupied cells bound the sampled source region.
    original=np.asarray(chart['H'])
    occupied={(c['u'],c['v']) for c in chart['cells']}
    pix=np.column_stack(np.nonzero(mask)[::-1])+.5
    old_bins=np.floor(project(np.linalg.inv(original),pix)).astype(int)
    inside=np.fromiter((tuple(uv) in occupied for uv in old_bins),bool,len(old_bins))
    if not inside.any():
        return None
    result=resample(chart,h,mask,rgb,pix[inside])
    if result['cells']:
        centers=np.asarray([(c['u']+.5,c['v']+.5) for c in result['cells']])
        bins=np.floor(project(np.linalg.inv(original)@h,centers)).astype(int)
        result['cells']=[c for c,uv in zip(result['cells'],bins) if tuple(uv) in occupied]
    if not result['cells']:
        return None
    result['confidence']=float(np.mean([c['confidence'] for c in result['cells']]))
    # The old uv whitelist is in the old coordinate system. Preserve its actual
    # image footprint under the new grid and independently reapply sky voting.
    old_export=chart.get('export_uv')
    result.pop('export_uv',None)
    assert 'export_cells' not in result
    filtered=border_filter([result],sky)[0][0]
    if old_export is not None:
        allowed=set(map(tuple,old_export))
        uv=np.asarray([(c['u'],c['v']) for c in filtered['cells']])
        bins=np.floor(project(np.linalg.inv(original)@h,uv+.5)).astype(int)
        sky_ok=set(map(tuple,filtered.get('export_uv',uv)))
        filtered['export_uv']=[p.tolist() for p,b in zip(uv,bins) if tuple(b) in allowed and tuple(p) in sky_ok]
    return filtered


def propose(chart,mask,gray,rgb,dev):
    h=np.asarray(chart['H'])
    uv=np.asarray([(c['u'],c['v']) for c in chart['cells']])
    anchor=uv[np.argmin(np.linalg.norm(uv-np.median(uv,axis=0),axis=1))]
    sites=source_sites(h,uv,10)
    seam_sites=source_sites(h,uv,48)
    direction,dr=direction_proposal(h,anchor,mask,gray)
    memo={}
    def stage(matrix,name):
        key=(matrix.tobytes(),name)
        if key not in memo:
            memo[key]=consider_handoff(matrix,anchor,sites,seam_sites,rgb,mask,name)
        return memo[key]
    pitch,pr,p_options=stage(h,'pitch')
    phase,ph,ph_options=stage(h,'phase')
    repeat_pitch,rr=choose_repeated_pitch(h,p_options,pr,seam_sites,rgb,mask)
    directed_pitch,dpr,dp_options=stage(direction,'pitch')
    combined,cph,_=stage(directed_pitch,'phase')
    if direction is h:
        directed_repeat=repeat_pitch
    else:
        directed_repeat,_=choose_repeated_pitch(direction,dp_options,dpr,seam_sites,rgb,mask)
    repeat_combined,rcph,_=stage(directed_repeat,'phase')
    selected=dict(direction=direction,pitch=pitch,phase=phase,combined=combined)
    selected.update({'repeat-pitch':repeat_pitch,'repeat-combined':repeat_combined})
    if dev:
        selected.update({f'forced-pitch-{k}':v for k,v in p_options.items() if k!='1.0'})
        # Carry the strongest nonzero seam proposal even when its atlas vetoes it.
        shifted=[k for k in ph_options if k!='0,0']
        if shifted:
            best=max(shifted,key=lambda k:sum(ph['options'][k]['seam']))
            selected['forced-phase']=ph_options[best]
        selected['resample-control']=h
    return selected,dict(anchor=anchor.tolist(),direction=dr,pitch=pr,phase=ph,combined_pitch=dpr,combined_phase=cph,repeat_pitch=rr,repeat_combined_phase=rcph)


def audit_gain(directory,assembly,aligned,scores,gained,refdata):
    from benchmark.front100_grid_match_provenance import attribution
    from benchmark.mobile_surface_evidence import export_support,parent
    from benchmark.relative_face_scoring import _yaw
    charts=read(directory/'oriented-charts.json')['charts']
    surfaces={parent(c['id']):dict(exports={},decisions=[]) for c in charts}
    export_support(surfaces,charts,'trial',dict(assembly,folder=directory))
    cells=[cell for surf in surfaces.values() for cell in surf['exports']['trial']['cells']]
    registered={tuple(a+b for a,b in zip(_yaw(c['xyz'],scores['yaw_quarters']), scores['translation'])):c for c in cells}
    assert set(registered)==set(aligned)
    owners,faces,blocks=refdata
    audited,_=audit_cells([registered[p] for p in gained],owners,faces,blocks)
    return attribution(gained,registered,audited,faces,blocks)['categories']


def run_case(job):
    runs,out,cohort,case,base_record,development=job
    name=case['id']
    target=out/name
    target.mkdir(parents=True,exist_ok=True)
    if (target/'row.json.gz').exists():
        return read(target/'row.json.gz')
    current=runs/'floating-grid-headroom-round/grid-bank'/('guard-'+cohort)/'appearance/original'/name
    legacy=legacy_dir(runs,cohort)/'original'/name
    source=Path(case['variants']['original']['image'])
    packet=read(current/'charts.json')
    assert digest(source)==case['rgb_sha256']==packet['source_sha256']==base_record['source_sha256']
    surface_file=legacy/'source-handoff/surfaces.json'
    assert digest(surface_file)==packet['surfaces_sha256']
    planes=read(surface_file)['planes']
    chart_hash=digest(current/'charts.json')
    assert chart_hash==base_record['charts_sha256']
    anchored=runs/'floating-appearance-grid-promotion/anchored-replay-integrity'/cohort/name
    base_folder=anchored if (anchored/'reconstruction.zip').exists() else current
    assert digest(base_folder/'reconstruction.zip')==base_record['candidate']['pack_sha256']
    scores={'baseline':base_record['candidate']}
    row=dict(id=name,cohort=cohort,sha256=case['rgb_sha256'],charts_sha256=chart_hash,
             surfaces_sha256=packet['surfaces_sha256'],reference_sha256=case['reference_sha256'],
             examined=[],scores=scores,native={},decisions={},paired={})
    target_arms=list(ARMS)
    priority=sorted((c for c in packet['charts'] if len(c['cells'])>=12
                     and c['id'] in {p['id'] for p in planes}),key=lambda c:-len(c['cells']))
    # Evaluate only the largest mapped wall; use the incumbent for sparse or heavily clipped views.
    if priority:
        chart=priority[0]
        plane=next(p for p in planes if p['id']==chart['id'])
        image=Image.open(source).convert('RGB')
        rgb=np.asarray(image)
        sky=sky_support(image)
        gray=cv2.cvtColor(rgb,cv2.COLOR_RGB2GRAY)
        mask=native_mask(plane,image.size)&~sky
        if mask.sum()<1000:
            priority=[]
    if priority:
        matrices,decision=propose(chart,mask,gray,rgb,development)
        target_arms=list(matrices)
        row['examined']=[chart['id']]
        row['decisions']=decision
        row['method']=chart['method']
        h=np.asarray(chart['H'])
        row['H']=h.tolist()
        # Prediction is complete before labels are opened.
        ref=load_reference(case)
        refdata=native_reference(case,ref)
        original=native(chart,refdata)
        row['native']['baseline']=original
        baseline_aligned_file=(anchored/'aligned.json.gz' if base_folder==anchored else current/'aligned-placements.json.gz')
        base_aligned={tuple(r[:3]) for r in read(baseline_aligned_file)}
        done={}
        for arm,matrix in matrices.items():
            if arm!='resample-control' and np.allclose(h,matrix,atol=1e-12,rtol=1e-12):
                continue
            key=matrix.tobytes()
            if key in done:
                prev=done[key]
                scores[arm]=scores[prev]
                row['native'][arm]=row['native'][prev]
                row['paired'][arm]=row['paired'][prev]
                continue
            updated=footprint_chart(chart,matrix,mask,rgb,sky)
            if not updated:
                continue
            fitted=dict(packet,charts=[updated if c['id']==chart['id'] else c for c in packet['charts']])
            arm_folder=target/arm
            result=assemble_arm(fitted,planes,rgb,{},2.5,arm_folder,save_trace=True,appearance_join=True)
            score,aligned=score_export(case,arm_folder/'reconstruction.zip',result,reference=ref)
            scores[arm]=score
            done[key]=arm
            added=aligned.keys()-base_aligned
            removed=base_aligned-aligned.keys()
            gained=added & ref.truth.keys()
            row['paired'][arm]=dict(gained=len(gained),lost=len(removed&ref.truth.keys()),
                extra_added=len(added-ref.truth.keys()),extra_removed=len(removed-ref.truth.keys()),
                gained_support=audit_gain(arm_folder,result,aligned,score,gained,refdata) if gained else {},
                H=matrix.tolist(),selected=result['selected'])
            row['native'][arm]=native(updated,refdata)
    for arm in target_arms:
        scores.setdefault(arm,scores['baseline'])
        if row['native']:
            row['native'].setdefault(arm,row['native']['baseline'])
    save(target/'row.json.gz',row)
    print(name,row['examined'],list(row['paired']),flush=True)
    return row


def aggregate(rows,arm):
    groups={}
    for field in ['geometry','scores']:
        groups[field]={}
        for mode in ['strict','facade']:
            counts={k:sum(row['scores'].get(arm,row['scores']['baseline'])[field][mode][k] for row in rows)
                    for k in ['correct','missed','extras']}
            counts['f1']=2*counts['correct']/max(1,2*counts['correct']+counts['missed']+counts['extras'])
            groups[field][mode]=counts
    return groups


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('runs',type=Path)
    parser.add_argument('out',type=Path)
    parser.add_argument('cohort',choices=['development','transfer','gabled-morning','camera-variants'])
    parser.add_argument('--workers',type=int,default=4)
    args=parser.parse_args()
    runs,out=args.runs.resolve(),args.out.resolve()
    jobs=[]
    development=args.cohort=='development'
    groups=['additional-views','afternoon-full'] if development else ['noon','new-layouts']
    if args.cohort=='gabled-morning':
        groups=['morning-full']
    elif args.cohort=='camera-variants':
        groups=['additional-views']
    for cohort in groups:
        bank=runs/'floating-grid-headroom-round/grid-bank'/('guard-'+cohort)/'appearance'
        anchor_rows=read(runs/'floating-appearance-grid-promotion/anchored-replay-integrity'/cohort/'rows.json.gz')
        base={r['id']:r for r in anchor_rows}
        for case in read(bank/'fixtures.json')['cases']:
            if args.cohort=='camera-variants' and case['id'].startswith('validation-cloister3-'):
                continue
            if args.cohort=='gabled-morning' and case['id']!='front-080-gabled-hall-full-morning':
                continue
            if not development or case['id'] in DEV:
                jobs.append((runs,out,cohort,case,base[case['id']],development))
    assert len(jobs)=={'development':3,'transfer':123,'gabled-morning':1,'camera-variants':66}[args.cohort]
    with ProcessPoolExecutor(args.workers) as pool:
        futures=[pool.submit(run_case,j) for j in jobs]
        rows=[future.result() for future in as_completed(futures)]
    rows.sort(key=lambda r:(r['cohort'],r['id']))
    arms=set().union(*(r['scores'] for r in rows))
    for c in sorted({r['cohort'] for r in rows}|{'all'}):
        use=[r for r in rows if c=='all' or r['cohort']==c]
        save(out/(c+'-scores.json'),{arm:aggregate(use,arm) for arm in sorted(arms)})
    save(out/'rows.json.gz',rows)
    save(out/'atlas.json',atlas().provenance)


if __name__=='__main__':
    main()


