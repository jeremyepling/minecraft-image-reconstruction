"""Calibrate DA3 inverse disparity with the receiver's photographed unit ruler."""
import cv2
import numpy as np
from engine.surface_model import SETTINGS,intrinsic

def source_offsets(labels,chart,label_counts,raw):
    anchor=max(label_counts,key=label_counts.get)
    h=np.array(chart['H'])
    height,width=labels.shape
    f=height/(2*np.tan(np.deg2rad(SETTINGS['assumed_vertical_fov_degrees']/2)))
    k=intrinsic((width,height),f)
    lift=np.linalg.solve(k,h)
    norm=np.cross(lift[:,0],lift[:,1])
    norm/=np.linalg.norm(norm)
    if norm[2]>0:
        norm*=-1
    unit=np.mean(np.linalg.norm(lift[:,:2],axis=0))
    samples={}
    for key in label_counts:
        mask=(labels==key).astype('B')
        yy,xx=np.where(cv2.erode(mask,np.ones((9,9),'B')))
        if len(xx)<64:
            continue
        indices=np.linspace(0,len(xx)-1,min(2048,len(xx)),dtype=int)
        pix=np.column_stack((xx[indices]+.5,yy[indices]+.5,np.ones(len(indices))))
        X=pix@np.linalg.inv(h).T
        plane_z=np.abs(1/(unit*X[:,2]))
        uv=(pix[:,:2]*np.array(raw.shape[::-1])/np.array([width,height])-.5).astype('f')
        model=cv2.remap(raw,uv[:,0,None],uv[:,1,None],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).ravel()
        ray=pix@np.linalg.inv(k).T@norm
        samples[key]=(model,plane_z,ray,pix)
    if anchor not in samples:
        return None,dict(reason='small anchor')
    a,z,n,xy=samples[anchor]
    axis=np.argmax(np.ptp(xy[:,:2],axis=0))
    median=np.median(xy[:,axis])
    estimates={}
    for part,sub in [('all',np.ones(len(z),bool)),('low',xy[:,axis]<median),('high',xy[:,axis]>=median)]:
        if sub.sum()<24 or np.ptp(a[sub])<.01*np.median(a[sub]):
            continue
        design=np.column_stack((a[sub],np.ones(sub.sum())))
        target=1/z[sub]
        weight=np.ones(len(target))
        for _ in range(3):
            slope,offset=np.linalg.lstsq(design*weight[:,None],target*weight,rcond=None)[0]
            err=abs(target-(slope*a[sub]+offset))
            weight=np.sqrt(np.minimum(1.,max(1.e-10,1.5*np.median(err))/np.maximum(err,1.e-12)))
        if slope<=0 or np.min(slope*a+offset)<=0:
            continue
        base=np.median(n/(slope*a+offset))
        record={}
        for other,(d,_,r,_) in samples.items():
            if np.min(slope*d+offset)>0:
                record[other]=float(np.median(r/(slope*d+offset))-base)
        estimates[part]=record
    integer={}
    for key in label_counts:
        trials=[row[key] for row in estimates.values() if key in row]
        if len(trials)==3 and max(abs(v-trials[0]) for v in trials)<=1 and abs(trials[0])<=8:
            integer[key]=int(np.rint(trials[0]))
    return (integer if len(integer)==len(label_counts) else None),dict(anchor=anchor,estimates=estimates,integers=integer)
