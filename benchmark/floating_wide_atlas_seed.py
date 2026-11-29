"""Acquire calibrated sprite anchors after rectifying an uncharted mask with the RGB reader."""
import cv2
import numpy as np

from benchmark.full_block_lattice import rectified_sprite_hits
from benchmark.front100_single_plane_fit import judge,refine
from engine.geometry import project


def anchor_grid(rgb,mask,seed):
    y,x=np.nonzero(mask[::2,::2])
    sites=np.column_stack([2*x+.5,2*y+.5])
    local=project(np.linalg.inv(seed),sites)
    bounds=np.quantile(local,[.001,.999],axis=0)
    extent=bounds[1]-bounds[0]
    if min(extent)<=0:
        return None,[]
    proposals=[]
    for ratio in (.7,1,1.4):
        rate=min(16.,240/max(extent[0]/ratio,extent[1]))
        step=np.array([ratio/rate,1/rate])
        shape=np.ceil(extent/step+4).astype(int)
        if min(shape)<9:
            continue
        T=np.eye(3)
        T[0,0],T[1,1]=step
        T[:2,2]=bounds[0]-2*step
        rect=seed@T
        yy,xx=np.indices(shape[::-1],dtype=np.float32)
        xy=project(rect,np.stack([xx+.5,yy+.5],-1))-.5
        coords=xy.astype(np.float32)
        pixels=cv2.remap(rgb,coords,None,cv2.INTER_LINEAR)
        support=cv2.remap(mask.astype(np.uint8),coords,None,cv2.INTER_NEAREST)
        hits=rectified_sprite_hits(pixels,support,rect,rgb)
        for hit in hits[:6]:
            pitch=hit["pitch_px"]
            T=np.eye(3)
            T[0,0]=T[1,1]=pitch
            T[:2,2]=hit["corners"][0]
            H=rect@T
            score,proof=judge(H,sites[::2],mask,rgb,max_cells=1800)
            proposals.append(dict(H=H.tolist(),score=score,proof=proof,ratio=ratio,anchor=hit["block"]))
    for op in sorted(proposals,key=lambda x:x["score"],reverse=True)[:2]:
        if op["proof"].get("verified",0)>=3:
            H=refine(np.asarray(op["H"]),mask,rgb,sites[::2],max_cells=1800)
            if H is not None:
                score,proof=judge(H,sites[::2],mask,rgb,max_cells=1800)
                proposals.append(dict(op,H=H.tolist(),score=score,proof=proof))
    valid=[o for o in proposals if o["proof"].get("verified",0)>=3]
    return (np.asarray(max(valid,key=lambda x:x["score"])["H"]) if valid else None),proposals
