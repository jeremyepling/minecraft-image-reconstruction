"""Refit the ordinary Appearance Grid on each proposed visible receiver before assembly."""
import numpy as np
from engine import floating_appearance_grid as appearance
from engine.floating_sky import sky_support
from PIL import Image

def support(mask):
    change=np.diff(np.pad(mask.astype('b'),((0,0),(1,1))),axis=1)
    y,left=np.where(change==1)
    y2,right=np.where(change==-1)
    assert np.array_equal(y,y2)
    return dict(size=list(mask.shape[::-1]),runs=np.column_stack((y,left,right)).tolist())

def refit(packet,planes,rgb,labels,chart,keys):
    parent=next(p for p in planes if p['id']==chart['id'])
    split=[]
    for cid,index in keys.items():
        mask=labels==index
        if mask.sum()<1000:
            continue
        split.append(dict(parent,id=cid,support=support(mask),support_area=int(mask.sum())))
    sky=sky_support(Image.fromarray(rgb))
    proposals,evidence=appearance.propose_grids(packet,split,rgb,sky)
    fitted,trace=appearance.apply_appearance(packet,proposals,evidence,rgb)
    return fitted,trace
