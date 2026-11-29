"""Local affine inverse-depth plane proposals independent of histogram valleys."""
import cv2
import numpy as np
from benchmark.floating_plane_split_proposals import OUT,cases,da3,read,save,digest

def fit_planes(depth, mask):
    small=cv2.resize(mask.astype('B'),depth.shape[::-1],interpolation=cv2.INTER_AREA)>0
    inside=cv2.erode(small.astype('B'),np.ones((5,5),'B')).astype(bool)
    y,x=np.where(inside)
    if len(x)<120:
        return mask.astype('B'),[]
    rng=np.random.default_rng(142)
    if len(x)>12000:
        take=rng.choice(len(x),12000,replace=False)
        y,x=y[take],x[take]
    X=np.column_stack((x/depth.shape[1],y/depth.shape[0],np.ones(len(x))))
    z=depth[y,x]
    # Eight-pixel square interiors seed distinct local derivatives.
    smooth=cv2.GaussianBlur(depth,(0,0),1.8)
    dy,dx=np.gradient(smooth)
    tol=.009*max(1.e-5,np.percentile(depth,98)-np.percentile(depth,2))
    available=np.ones(len(x),bool)
    fits=[]
    for _ in range(5):
        indices=np.flatnonzero(available)
        if len(indices)<max(90,int(.07*len(x))):
            break
        seeds=rng.choice(indices,min(160,len(indices)),replace=False)
        best=None
        for seed in seeds:
            yi,xi=y[seed],x[seed]
            ab=np.array([dx[yi,xi]*depth.shape[1],dy[yi,xi]*depth.shape[0]])
            p=np.r_[ab, smooth[yi,xi]-X[seed,:2]@ab]
            agree=np.abs(X@p-z)<tol
            count=np.count_nonzero(available&agree)
            if best is None or count>best[0]:
                best=(count,p)
        count,p=best
        if count<max(90,.07*len(x)):
            break
        for _ in range(4):
            agree=(abs(X@p-z)<tol)&available
            if agree.sum()<3:
                break
            p=np.linalg.lstsq(X[agree],z[agree],rcond=None)[0]
        good=abs(X@p-z)<tol
        mass=np.count_nonzero(available&good)
        if mass < .07*len(x):
            break
        fits.append(dict(coefficients=p.tolist(),covered=mass/len(x),tolerance=float(tol)))
        available &= ~good
    if len(fits)<2:
        return mask.astype('B'),fits
    # Nearest model controls competition only within the source receiver.
    Y,X=np.indices(depth.shape)
    cost=np.stack([abs(depth-(p['coefficients'][0]*X/depth.shape[1]+
                               p['coefficients'][1]*Y/depth.shape[0]+p['coefficients'][2])) for p in fits])
    labels=(np.argmin(cost,axis=0)+1).astype('B')
    labels=cv2.medianBlur(labels,5)
    native=cv2.resize(labels,mask.shape[::-1],interpolation=cv2.INTER_NEAREST)
    native[~mask]=0
    return native,fits

if __name__=='__main__':
    for _,entry in cases():
        out=OUT/entry['id']
        with np.load(out/'da3.npz') as data:
            mask=data['labels']>0
        result,fits=fit_planes(da3(entry)[0],mask)
        np.savez_compressed(out/'local.npz',labels=result)
        save(out/'local.json',dict(source_sha256=entry['rgb_sha256'],mask_sha256=digest(out/'local.npz'),fits=fits))
        print(entry['id'],len(fits),flush=True)
