"""Source-only footprint tests using the photographed appearance of verified cells on one grid."""
import cv2
import numpy as np
from engine.geometry import project


def empirical_cells(chart,rgb):
    cells=chart['cells']
    strong=np.array([not c.get('fallback') for c in cells],bool)
    if not strong.any():
        return set()
    uv=np.array([[c['u'],c['v']] for c in cells])
    sub=(np.arange(16)+.5)/16.
    t=np.stack(np.meshgrid(sub,1-sub),axis=-1)
    h=np.array(chart['H'])
    patches=[]
    for start in range(0,len(uv),100):
        xy=project(h,uv[start:start+100,None,None,:]+t)
        shape=xy.shape[:3]
        x,y=xy.reshape(-1,16,2).transpose(2,0,1)
        tile=cv2.remap(rgb,(x-.5).astype('f'),(y-.5).astype('f'),cv2.INTER_LINEAR)
        patches.append(tile.reshape(*shape,3))
    tiles=np.concatenate(patches)
    gray=tiles.mean(-1).astype('f')
    def normalized(pixels):
        flat=np.ascontiguousarray(pixels.reshape(len(pixels),-1))
        centered=flat-flat.mean(1,keepdims=True)
        return centered/np.maximum(1.,np.linalg.norm(centered,axis=1,keepdims=True))
    # A verified neighbor is a positive image example. Check the whole repeat and its four halves.
    exemplars=np.flatnonzero(strong)
    if len(exemplars)>320:
        exemplars=exemplars[np.linspace(0,len(exemplars)-1,320,dtype=int)]
    full=normalized(gray)
    quality=full@full[exemplars].T
    winner=exemplars[quality.argmax(1)]
    eligible=quality.max(1)>=.67
    for halves in ((gray[:,:8,:],gray[:,8:,:]),(gray[:,:,:8],gray[:,:,8:])):
        for half in halves:
            feat=normalized(half)
            eligible&=(feat*feat[winner]).sum(1)>=.42
    # Native photographed colors may differ in brightness but should have compatible chromaticity.
    colors=tiles.mean((1,2))
    relative=colors/np.maximum(8.,colors.mean(1,keepdims=True))
    eligible&=abs(relative-relative[winner]).max(1)<.20
    return set(map(tuple,uv[eligible|strong]))


def coherent_with(other,h,uv):
    """Independent grids agree if most sampled cell centers register to integer centers at equal unit size."""
    if not len(uv):
        return False
    bins=np.asarray(uv)[::max(1,len(uv)//60)]+.5
    to_other=np.linalg.inv(np.asarray(other))@np.asarray(h)
    samples=project(to_other,bins)
    dx=project(to_other,bins+[1.,0])-samples
    dy=project(to_other,bins+[0.,1])-samples
    good=(np.abs(np.linalg.norm(dx,axis=1)-1)<.12)&(np.abs(np.linalg.norm(dy,axis=1)-1)<.12)
    good&=abs((samples%1)-.5).max(1)<.14
    return good.mean()>=.65
