"""Build wall grids from local period measurements and multi-material source-patch correspondences."""
import cv2
import numpy as np
from benchmark.independent_texture_grid import period_peaks
from benchmark.front100_single_plane_fit import source_rectification
from benchmark.full_block_lattice import atlas
from engine.atlas_count import _shortlist
from engine.geometry import project


def pitch_pairs(hp, mask):
    """Offer each axis' leading periods and a neighbor's measurement for weak directions."""
    xs,ys=[period_peaks(hp,mask,axis) for axis in (0,1)]
    if not xs and not ys:
        return []
    pairs={}
    def add(x,y,quality):
        x,y=int(round(x)),int(round(y))
        if min(x,y)<5 or max(x,y)>min(50,min(hp.shape)*.54) or not .45<x/y<2.2:
            return
        pairs[x,y]=max(pairs.get((x,y),-1),quality)
    for sx,x in xs:
        for sy,y in ys:
            agreement=min(x,y)/max(x,y)
            add(x,y,sx+sy+.30*agreement)
        add(x,x,sx+.22)
    for sy,y in ys:
        add(y,y,sy+.22)
    # Primitive peak candidates survive when a repetitive texture gives a stronger harmonic.
    ranked=sorted(pairs,key=pairs.get,reverse=True)
    primitive=sorted(ranked,key=lambda p:np.sqrt(p[0]*p[1])/max(.05,pairs[p]))
    return list(dict.fromkeys(ranked[:4]+primitive[:3]))


def patch_anchors(patch, valid, rect):
    """Find peaks independently in spatial tiles instead of matching a global average sprite."""
    cat=atlas()
    gray=np.ascontiguousarray(patch.mean(2).astype('f'))
    hp=gray-cv2.GaussianBlur(gray,(0,0),2.5)
    # Uniform occupied bins bound work and represent separate parts of each candidate wall.
    by,bx=np.nonzero(valid)
    nx=max(1,int(np.ceil(patch.shape[1]/115)))
    ny=max(1,int(np.ceil(patch.shape[0]/115)))
    tiles=[]
    for cy in range(ny):
        for cx in range(nx):
            belongs=(bx*nx//patch.shape[1]==cx)&(by*ny//patch.shape[0]==cy)
            if belongs.sum()>=150:
                tiles.append((belongs.sum(),int(np.median(bx[belongs])),int(np.median(by[belongs]))))
    if len(tiles)>24:
        tiles=[tiles[i] for i in np.linspace(0,len(tiles)-1,24,dtype=int)]
    anchors=[]
    for tid,(_,cx,cy) in enumerate(tiles):
        x0,y0=max(0,cx-54),max(0,cy-54)
        x1,y1=min(patch.shape[1],cx+55),min(patch.shape[0],cy+55)
        bounds=np.s_[y0:y1,x0:x1]
        support=valid[bounds]
        area=cv2.integral(support.astype('B'))
        keys,_=_shortlist(patch[bounds],support,cat)
        offers=[]
        for sx,sy in pitch_pairs(hp[bounds],support):
            coverage=area[sy:,sx:]-area[:-sy,sx:]-area[sy:,:-sx]+area[:-sy,:-sx]
            ok=coverage>=.87*sx*sy
            if not ok.any():
                continue
            # For each location take the best whole atlas sprite across material and orientation.
            rsp=np.full(ok.shape,-2.,'f')
            for k in keys[:12]:
                if cat.spreads[k].mean()<2:
                    continue
                for rot in (0,2,4,6,1,3,5,7):
                    tile=cv2.resize(cat.patterns[k,rot],(sx,sy),interpolation=cv2.INTER_LINEAR)
                    response=cv2.matchTemplate(gray[bounds],tile,cv2.TM_CCOEFF_NORMED)
                    np.maximum(rsp,response,out=rsp)
            rsp[~ok]=-2.
            maxima=cv2.dilate(rsp,np.ones((max(3,int(sy*.6)),max(3,int(sx*.6))),'B'))
            yy,xx=np.where((rsp>=maxima-1e-6)&(rsp>.64))
            if not len(xx):
                continue
            quality=rsp[yy,xx]
            keep=np.argsort(-quality,kind='stable')[:18]
            for i in keep:
                offers.append([xx[i]+x0+sx/2,yy[i]+y0+sy/2,sx,sy,float(quality[i]),tid])
        anchors.extend(offers)
    return np.asarray(anchors,float).reshape(-1,6),len(tiles)


def fit_consensus(points):
    if len(points)<6:
        return []
    xy=points[:,:2]
    sizes=points[:,2:4]
    quality=points[:,4]
    tiles=points[:,5]
    options=[]
    order=np.argsort(-quality,kind='stable')
    # The two best peaks of each observed scale and patch get a chance to seed a grid.
    seed_counts={}
    for i in order:
        key=(*sizes[i],tiles[i])
        seed_counts[key]=seed_counts.get(key,0)+1
        if seed_counts[key]>2:
            continue
        seed=xy[i]
        supported=(abs(sizes/sizes[i]-1).max(1)<.18)
        uv0=(xy-seed)/sizes[i]
        rounded=np.rint(uv0)
        delta=abs(uv0-rounded).max(1)
        close=supported&(delta<.15)
        if close.sum()<5:
            continue
        for rad in (7,80):
            tight=close & ((abs(uv0).max(1)<rad) if rad<80 else True)
            if tight.sum()<6 or np.linalg.matrix_rank(rounded[tight]-rounded[tight].mean(0))<2:
                continue
            h,inliers=cv2.findHomography(rounded[tight],xy[tight],cv2.RANSAC,max(.9,min(sizes[i])*.1),maxIters=140)
            if h is None or not np.isfinite(h).all() or abs(np.linalg.det(h))<1.e-7:
                continue
            # Grow across patches with phase, pitch and native center agreement.
            for _ in range(2):
                uv=project(np.linalg.inv(h),xy)
                coord=np.rint(uv)
                reproj=project(h,coord)
                xlen=np.linalg.norm(project(h,coord+[1,0])-reproj,axis=1)
                ylen=np.linalg.norm(project(h,coord+[0,1])-reproj,axis=1)
                size_ratio=np.column_stack((xlen,ylen))/sizes
                good=(abs(uv-coord).max(1)<.13)&(abs(size_ratio-1).max(1)<.19)
                if good.sum()<7 or np.linalg.matrix_rank(coord[good]-coord[good].mean(0))<2:
                    break
                fitted,_=cv2.findHomography(coord[good],xy[good],cv2.RANSAC,max(.9,min(sizes[i])*.1),maxIters=100)
                if fitted is None or not np.isfinite(fitted).all() or abs(np.linalg.det(fitted))<1.e-7:
                    break
                h=fitted
            if good.sum()<7:
                continue
            unique=len(np.unique(coord[good],axis=0))
            patches=len(np.unique(tiles[good]))
            if unique<6:
                continue
            uv_origin=np.median(xy,axis=0)
            samples=project(np.linalg.inv(h),uv_origin+np.array([[0,0],[40,0],[0,40]]))
            if not np.isfinite(samples).all():
                continue
            signature=np.round(np.r_[samples[0]%1,(samples[1:]-samples[0]).ravel()]*5).astype(int).tolist()
            score=unique*(1+.12*min(5,patches))*np.mean(quality[good])
            options.append((float(score),signature,h.copy(),unique,patches,float(np.mean(quality[good]))))
    kept=[]
    for op in sorted(options,key=lambda p:-p[0]):
        if all(np.max(np.abs(np.subtract(op[1],old[1])))>1 for old in kept):
            kept.append(op)
        if len(kept)>=8:
            break
    return kept


def local_grid_bank(rgb,mask):
    rect=source_rectification(rgb,mask,scale=.85)
    if rect is None:
        return [],dict(reason='no rectification')
    rr,patch,valid=rect
    anchors,tiles=patch_anchors(patch,valid,rr)
    grids=[]
    for i,(score,_,h,n,count,q) in enumerate(fit_consensus(anchors)):
        # Measured points are centers. The sampler takes bottom-left corners and a vertical up vector.
        corner=h @ np.array([[1.,0,-.5],[0,-1.,.5],[0,0,1.]])
        grids.append(dict(name=f'local-{i}',H=(rr@corner).tolist(),consensus=score,anchor_cells=n,anchor_tiles=count,mean_anchor_corr=q))
    return grids,dict(anchors=len(anchors),spatial_tiles=tiles)
