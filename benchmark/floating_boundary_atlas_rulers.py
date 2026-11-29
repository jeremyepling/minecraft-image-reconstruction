"""Frozen source-only perspective and tile-harmonic ruler comparison."""
from argparse import ArgumentParser

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import json

import cv2
import numpy as np
from PIL import Image, ImageDraw
from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_wall_rulers import jacobian, resample
from benchmark.floating_appearance_join_replay import native_reference
from benchmark.expanded_scores import load_reference
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import native_mask, border_filter
from benchmark.floating_selective_replay import assemble_arm
from benchmark.front100_grid_match_provenance import audit_cells
from benchmark.full_block_lattice import atlas, verify_sprite
from benchmark.mask_blocks import decoded_pack
from engine.geometry import project, UNIT
from engine.floating_sky import sky_support

DEV = ('validation-cloister3-cool-high-right', 'front-060-terrace-full-afternoon',
       *('front-080-gabled-hall-full-' + light for light in ('noon','morning','afternoon')))
TRANSFER = ('005','016','031','033','047','051','075','081','091','096')
AFTERNOON = ('032','088','066','094')
EXTRA = ('validation-cloister1-earth-high-right','validation-cloister2-cool-low-left',
         'test-twinspire1-earth-high-right','train-arcbridge3-earth-low-left')
ARMS = ('boundary','harmonic','combined','phase','edge','edge_phase','donor','half','archive')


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
            _,_,vh = np.linalg.svd(line*np.sqrt(weights[:,None]),full_matrices=True)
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


def grid_quality(h, sites, rgb, mask):
    bins = np.unique(np.floor(project(np.linalg.inv(h),sites)).astype(int),axis=0)
    if len(bins)>40:
        bins=bins[np.linspace(0,len(bins)-1,40).astype(int)]
    quads=project(h,bins[:,None,:]+UNIT)
    size=np.array(mask.shape[::-1])
    samples = (quads*.85+quads.mean(1)[:,None,:]*.15).astype(int)
    valid = ((samples>=0)&(samples<size)).all((1,2))
    samples=samples.clip(0,size-1)
    valid &= mask[samples[:,:,1],samples[:,:,0]].all(1)
    hits=[verify_sprite(rgb,q[[3,2,1,0]]) for q in quads[valid]]
    return sum(hit[2]**2 for hit in hits if hit)/max(1,len(bins)),sum(bool(x) for x in hits)


def phase_trial(h, sites, gradient):
    bins=np.floor(project(np.linalg.inv(h),sites))
    fractions=np.arange(1,8)/8
    offsets=np.vstack((np.c_[fractions,np.zeros(7)],np.c_[np.zeros(7),fractions]))
    size=np.array(gradient.shape[::-1])
    def score(p):
        pixels=np.floor(project(h,bins[:,None]+offsets+p)).astype(int).clip(0,size-1)
        return float(np.mean(gradient[pixels[:,:,1],pixels[:,:,0]]))
    options = [(score(np.array([a,b])),[a,b]) for a in (-.25,-.125,0.,.125,.25)
               for b in (-.25,-.125,0.,.125,.25)]
    return max(options,key=lambda row:row[0])[1]


def proposals(chart,old,mask,rgb,gray,gradient,*,boundary,donors):
    h=np.array(chart['H'])
    uv=np.array([[c['u'],c['v']] for c in chart['cells']])
    anchor=np.median(uv,axis=0)
    sites=project(h,uv[np.linspace(0,len(uv)-1,min(len(uv),160)).astype(int)]+.5)
    selected=None
    options=[]
    if boundary:
        fit, support=boundary_fit(h,anchor,mask,gray)
        if fit is not None:
            options.append(('edge-directions',fit))
            peers=[peer for peer in donors if peer['id']!=chart['id'] and peer['cells'] and
                   np.dot(peer['normal_camera'],chart['normal_camera'])>.98]
            if peers:
                peer=max(peers,key=lambda c:len(c['cells']))
                donor=np.asarray(peer['H'])
                xy=project(h,anchor)
                target=jacobian(donor,project(np.linalg.inv(donor),xy))
                base=jacobian(fit,anchor)
                similarity=abs((target/np.linalg.norm(target,axis=0)).T@(base/np.linalg.norm(base,axis=0)))
                order=[0,1] if np.trace(similarity)>=np.trace(similarity[:,::-1]) else [1,0]
                factors=np.linalg.norm(target[:,order],axis=0)/np.linalg.norm(base,axis=0)
                support.update(donor=peer['id'],pitch_factors=factors.tolist())
                if np.min(factors)>.55 and np.max(factors)<2.:
                    stretch=np.eye(3)
                    stretch[:2,:2]=np.diag(factors)
                    stretch[:2,2]=anchor*(1-factors)
                    options.append(('peer-pitch',fit@stretch))
            if 'peer-pitch' not in dict(options):
                # Transfer only height at a photographed intersection of the two footprints.
                # An isotropic correction keeps the square-block ruler's current aspect.
                target_corners=project(fit,(uv[:,None]+UNIT)).reshape(-1,2)
                neighbors=cv2.ml.KNearest_create()
                neighbors.train(target_corners.astype('f'),cv2.ml.ROW_SAMPLE,np.arange(len(target_corners),dtype='f'))
                for peer in donors:
                    if peer['id']==chart['id'] or abs(np.dot(peer['normal_camera'],chart['normal_camera']))>.45:
                        continue
                    dh=np.asarray(peer['H'])
                    puv=np.array([[c['u'],c['v']] for c in peer['cells']])
                    pix=project(dh,puv[:,None]+UNIT).reshape(-1,2)
                    _,indices,_,squared=neighbors.findNearest(pix.astype('f'),1)
                    distances=np.sqrt(squared.ravel())
                    indices=indices.ravel().astype(int)
                    near=np.flatnonzero(distances<=3.)
                    ratios=[]
                    for j in near:
                        at=(pix[j]+target_corners[indices[j]])/2
                        donor_j=jacobian(dh,project(np.linalg.inv(dh),at))
                        target_j=jacobian(fit,project(np.linalg.inv(fit),at))
                        vertical=target_j[:,1]
                        alignment=abs(vertical@donor_j)/(np.linalg.norm(vertical)*np.linalg.norm(donor_j,axis=0))
                        index=np.argmax(alignment)
                        if alignment[index]>.99:
                            ratios.append(np.linalg.norm(donor_j[:,index])/np.linalg.norm(vertical))
                    if len(ratios)>=4 and .7<np.median(ratios)<1.6:
                        factor=float(np.median(ratios))
                        options.append(('shared-height',transform(fit,anchor,factor)))
                        support.update(height_donor=peer['id'],height_factor=factor,near_corners=len(ratios))
                        break
    else:
        if old is None:
            return None, {}
        prev=np.array(old['H'])
        xy=project(h,anchor)
        ratio=abs(np.linalg.det(jacobian(h,anchor))/np.linalg.det(jacobian(prev,project(np.linalg.inv(prev),xy))))
        if not 2.4<=ratio<=6.:
            return None, dict(area_ratio=ratio)
        support=dict(area_ratio=ratio)
        for name,mat in [('half-pitch',transform(h,anchor,.5)),('archived-pitch',prev)]:
            options.append((name,mat))
    options.insert(0,('incumbent',h))
    qualities={}
    matrices={}
    for name,mat in options:
        phase=phase_trial(mat,sites,gradient)
        phases=[(name,[0.,0.]),(name+'-phase',phase)]
        if name=='half-pitch':
            phases.extend((f'half-phase-{u}-{v}',[u,v]) for u in (-.5,-.25,0.,.25)
                          for v in (-.5,-.25,0.,.25) if (u,v)!=(0.,0.))
        for key,offset in phases:
            trial=transform_origin(mat,offset)
            score,hits=grid_quality(trial,sites,rgb,mask)
            qualities[key]=dict(score=score,hits=hits,phase=offset)
            matrices[key]=trial
    winner=max(qualities,key=lambda key:qualities[key]['score'])
    if winner!='incumbent' and qualities[winner]['hits']>=4 and qualities[winner]['score']>qualities['incumbent']['score']+.035:
        selected=winner
    if boundary and not selected and 'peer-pitch-phase' in matrices and min(support['support'])>=5:
        selected='peer-pitch-phase'
    if boundary and not selected and 'edge-directions' in matrices and min(support['support'])>=5:
        original=jacobian(h,anchor)
        fitted=jacobian(matrices['edge-directions'],anchor)
        cosine=abs((original*fitted).sum(0))/(np.linalg.norm(original,axis=0)*np.linalg.norm(fitted,axis=0))
        if np.min(cosine)<np.cos(np.deg2rad(4.)):
            selected='shared-height-phase' if 'shared-height-phase' in matrices else 'edge-directions-phase'
    if not boundary and not selected and 3.0<support['area_ratio']<5.0:
        half=max((k for k in qualities if k.startswith('half-')),key=lambda k:qualities[k]['score'])
        if qualities[half]['hits']>=8 and qualities[half]['score']>=.5*qualities['incumbent']['score']:
            selected=half
    detail=dict(**support,options=qualities,selected=selected)
    forced={'phase':'incumbent-phase','edge':'edge-directions','edge_phase':'edge-directions-phase',
            'donor':'peer-pitch-phase','archive':'archived-pitch'}
    if 'shared-height-phase' in matrices:
        forced['donor']='shared-height-phase'
    halves=[k for k in qualities if k.startswith('half-')]
    if halves:
        forced['half']=max(halves,key=lambda k:qualities[k]['score'])
    detail['forced']={k:v for k,v in forced.items() if v in matrices}
    outputs={k:matrices[v] for k,v in detail['forced'].items()}
    if selected:
        outputs['combined']=matrices[selected]
    return outputs,detail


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


def run_case(job):
    runs,out,cohort,case=job
    name=case['id']
    current=runs/'floating-grid-headroom-round/grid-bank'/('guard-'+cohort)/'appearance/original'/name
    legacy=legacy_dir(runs,cohort)/'original'/name
    source=Path(case['variants']['original']['image'])
    assert digest(source)==case['rgb_sha256']
    packet=read(current/'charts.json')
    old=read(legacy/'charts.json')
    planes=read(legacy/'source-handoff/surfaces.json')['planes']
    assert packet['source_sha256']==old['source_sha256']==case['rgb_sha256']
    assert digest(legacy/'source-handoff/surfaces.json')==packet['surfaces_sha256']
    prior={c['id']:c for c in old['charts']}
    image=Image.open(source).convert('RGB')
    rgb=np.asarray(image)
    sky=sky_support(image)
    gray=cv2.cvtColor(rgb,cv2.COLOR_RGB2GRAY)
    gradient=cv2.magnitude(cv2.Sobel(gray,cv2.CV_32F,1,0),cv2.Sobel(gray,cv2.CV_32F,0,1))
    changed={a:{} for a in ARMS}
    probes={}
    focus=[]
    walls=sorted((c for c in packet['charts'] if c['cells'] and c['id'] in {p['id'] for p in planes}),
                 key=lambda c:-len(c['cells']))[:3]
    for chart in walls:
        cid=chart['id']
        plane=next(p for p in planes if p['id']==cid)
        mask=native_mask(plane,image.size)&~sky
        boundary=chart['method']=='shared-corner-rows' and chart is walls[0]
        harmonic=chart['method'] in ('independent-texture-fold','local-texture-anchors')
        if not (boundary or harmonic) or mask.sum()<1000:
            continue
        mat,detail=proposals(chart,prior.get(cid),mask,rgb,gray,gradient,boundary=boundary,donors=walls)
        probes[cid]=detail
        if 'options' not in detail:
            continue
        focus.append(chart)
        already={}
        for arm,matrix in mat.items():
            if arm!='combined' and name not in DEV[:2]:
                continue
            if np.allclose(chart['H'],matrix):
                continue
            preserve_footprint=arm=='combined' and harmonic
            token=(matrix.tobytes(),preserve_footprint)
            if token not in already:
                fitted=resample(chart,matrix,mask,rgb,np.column_stack(np.nonzero(mask)[::-1])+.5)
                if preserve_footprint:
                    # Keep only evidence inside the incumbent's approved occupied face footprints.
                    occupied={(c['u'],c['v']) for c in chart['cells']}
                    centers=np.asarray([[c['u']+.5,c['v']+.5] for c in fitted['cells']])
                    if len(centers):
                        bins=np.floor(project(np.linalg.inv(np.asarray(chart['H']))@matrix,centers)).astype(int)
                        fitted['cells']=[c for c,uv in zip(fitted['cells'],bins) if tuple(uv) in occupied]
                already[token]=border_filter([fitted],sky)[0][0]
            fitted=already[token]
            if fitted['cells']:
                changed[arm][cid]=fitted
                if arm=='combined':
                    changed['boundary' if boundary else 'harmonic'][cid]=fitted
    # Source decisions are complete. Only now open labels and scores.
    dest=out/name
    dest.mkdir(parents=True,exist_ok=True)
    ref=load_reference(case)
    baseline=read(current/'case.json')['score']
    anchored=runs/'floating-appearance-grid-promotion/anchored-replay-integrity'/cohort
    anchorpack=anchored/name/'reconstruction.zip'
    if anchorpack.is_file():
        baseline=next(r['candidate'] for r in read(anchored/'rows.json.gz') if r['id']==name)
    refdata=native_reference(case,ref) if focus else None
    row=dict(id=name,cohort=cohort,sha256=case['rgb_sha256'],charts_sha256=digest(current/'charts.json'),
             archived_charts_sha256=digest(legacy/'charts.json'),surfaces_sha256=packet['surfaces_sha256'],
             reference_sha256=case['reference_sha256'],probes=probes,native={},scores=dict(baseline=baseline),selected={})
    cache={}
    for arm,updates in changed.items():
        key=tuple((cid,id(updates[cid])) for cid in sorted(updates))
        row['selected'][arm]=sorted(updates)
        if not key:
            row['scores'][arm]=baseline
        elif key in cache:
            row['scores'][arm]=cache[key]
        else:
            target=dest/arm
            fitted=dict(packet,charts=[updates.get(c['id'],c) for c in packet['charts']])
            result=assemble_arm(fitted,planes,rgb,{},2.5,target,save_trace=True,appearance_join=True)
            cache[key],_=score_export(case,target/'reconstruction.zip',result,reference=ref)
            row['scores'][arm]=cache[key]
    for chart in focus:
        cid=chart['id']
        fitted=changed['combined'].get(cid,chart)
        a=native(chart,refdata)
        row['native'][cid]=dict(baseline=a,candidate=native(fitted,refdata) if fitted is not chart else a)
        if name in DEV[:2]:
            for arm in ARMS:
                alternate=changed[arm].get(cid)
                if alternate is not None and arm not in ('combined','boundary','harmonic'):
                    row['native'][cid][arm]=native(alternate,refdata)
            if cid in prior:
                row['native'][cid]['archived']=native(prior[cid],refdata)
            panels=[]
            for label,c in [('Current',chart),('Source-only selection',fitted),('Edge or half-pitch',changed['edge_phase' if cid=='mask-1' else 'half'].get(cid)),('Archived ruler',prior.get(cid))]:
                if c is None:
                    continue
                panel=image.copy()
                draw=ImageDraw.Draw(panel)
                H=np.array(c['H'])
                for cell in c['cells']:
                    quad=project(H,UNIT+[cell['u'],cell['v']])
                    draw.line([tuple(p) for p in [*quad,quad[0]]],fill=(0,236,235),width=1)
                panel.thumbnail((540,400))
                labeldraw=ImageDraw.Draw(panel)
                labeldraw.rectangle((0,0,245,20),fill='black')
                labeldraw.text((5,4),label+' '+cid,fill='white')
                panels.append(panel)
            board=Image.new('RGB',(sum(p.width for p in panels),panels[0].height))
            x=0
            for p in panels:
                board.paste(p,(x,0)); x+=p.width
            board.save(dest/(cid+'.png'))
    save(dest/'result.json',row)
    print(name,row['selected']['combined'],flush=True)
    return row


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('runs',type=Path)
    parser.add_argument('out',type=Path)
    parser.add_argument('round',choices=['dev','transfer'])
    parser.add_argument('--workers',type=int,default=3)
    args=parser.parse_args()
    args.runs=args.runs.resolve()
    args.out=args.out.resolve()
    jobs=[]
    for cohort in ('noon','morning-full','afternoon-full','new-layouts','additional-views'):
        bank=args.runs/'floating-grid-headroom-round/grid-bank'/('guard-'+cohort)/'appearance'
        for case in read(bank/'fixtures.json')['cases']:
            name=case['id']
            dev=name in DEV
            transfer=(name in EXTRA or (name.startswith('front-') and
                     ((cohort=='noon' and name.split('-')[1] in TRANSFER) or
                      (cohort=='afternoon-full' and name.split('-')[1] in AFTERNOON))))
            if (dev if args.round=='dev' else transfer):
                if name not in [j[-1]['id'] for j in jobs]:
                    jobs.append((args.runs,args.out,cohort,case))
    assert len(jobs)==(5 if args.round=='dev' else 18),[j[-1]['id'] for j in jobs]
    with ProcessPoolExecutor(args.workers) as pool:
        rows=list(pool.map(run_case,jobs))
    scores={}
    for arm in ('baseline',*(ARMS if args.round=='dev' else ARMS[:3])):
        totals={}
        for field in ('geometry','scores'):
            totals[field]={}
            for mode in ('strict','facade'):
                counts={k:sum(row['scores'][arm][field][mode][k] for row in rows) for k in ('correct','missed','extras')}
                counts['f1']=2*counts['correct']/(2*counts['correct']+counts['missed']+counts['extras'])
                totals[field][mode]=counts
        scores[arm]=totals
    save(args.out/'summary.json',dict(rows=[r['id'] for r in rows],scores=scores,atlas=atlas().provenance))
    print(json.dumps(scores),flush=True)


if __name__=='__main__':
    main()


