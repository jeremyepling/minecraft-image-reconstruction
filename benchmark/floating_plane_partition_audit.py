"""Evaluate frozen source partitions on native first-hit pixels inside their receiver."""
import argparse
import cv2
import numpy as np
from benchmark.floating_plane_split_proposals import OUT,cases,read,save,digest
from pathlib import Path

def reference(entry,mask):
    frame=Path(entry['frame'])
    for name in ('labels.json','labels.npz'):
        assert digest(frame/name)==entry['reference_sha256'][name]
    table=read(frame/'labels.json')
    blocks={r['id']:r for r in table['blocks']}
    with np.load(frame/'labels.npz') as z:
        ids=z['face_id']
    assert ids.shape==mask.shape
    idx=np.zeros(int(ids.max())+1,np.int32)
    planes={}
    for face in table['faces']:
        if blocks[face['block']].get('geometry_kind','full_cube')!='full_cube':
            continue
        n=face['normal_world']
        axis=next(i for i in range(3) if n[i])
        key=(axis,n[axis],face['corners_world'][0][axis])
        idx[face['id']]=planes.setdefault(key,len(planes)+1)
    return np.where(mask,idx[ids],0),{v:k for k,v in planes.items()}

def edges(labels,inside):
    border=np.zeros_like(inside)
    for ax in (0,1):
        a,b=(np.s_[1:,:],np.s_[:-1,:]) if ax==0 else (np.s_[:,1:],np.s_[:,:-1])
        cut=inside[a]&inside[b]&(labels[a]!=labels[b])
        border[a]|=cut
        border[b]|=cut
    return border

def metrics(labels,truth,mask):
    ctr=int(truth.max())+1
    a=labels[mask].astype(np.int64)
    b=truth[mask]
    overlap=np.bincount(a*ctr+b,minlength=(int(a.max())+1)*ctr).reshape(-1,ctr)[1:]
    union=overlap.sum(1)[:,None]+overlap.sum(0)[None,:]-overlap
    iou=overlap/np.maximum(1,union)
    tr=overlap[:,1:].sum(0)
    major=tr>=1000
    correct=int(overlap[:,1:].max(1).sum())
    # Boundary pixels must fall within two native pixels of a recorded interior depth/orientation seam.
    roi=mask&(truth>0)
    before,after=edges(truth,roi),edges(labels,roi)
    radius=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))
    valid_pred=int((after & cv2.dilate(before.astype('B'),radius).astype(bool)).sum())
    valid_true=int((before & cv2.dilate(after.astype('B'),radius).astype(bool)).sum())
    return dict(pixels=int(mask.sum()),observed=int(tr.sum()),opening_or_non_cube=int(mask.sum()-tr.sum()),
                dominant_correct=correct,covering_iou_sum=float((iou[:,1:].max(0)*tr).sum()),
                large_planes=int(major.sum()),distinct_major_iou50=int((iou[:,1:].max(0)[major]>=.5).sum()),
                predicted_boundary=int(after.sum()),matched_prediction=valid_pred,true_boundary=int(before.sum()),
                matched_true=valid_true,best_ious={str(i+1):float(iou[:,i+1].max()) for i in np.flatnonzero(major)})

def run(group,entry,arms):
    out=OUT/entry['id']
    with np.load(out/'da3.npz') as data:
        mask=data['labels']>0
    truth,keys=reference(entry,mask)
    np.savez_compressed(out/'exact.npz',labels=truth)
    save(out/'reference.json',dict(planes=keys,reference_sha256=entry['reference_sha256']))
    results={'baseline':metrics(mask.astype('B'),truth,mask)}
    for arm in arms:
        with np.load(out/(arm+'.npz')) as data:
            pred=data['labels']
        if arm!='exact':
            assert np.array_equal(mask,pred>0)
        results[arm]=metrics(pred,truth,mask)
    save(out/'mask-metrics.json',results)
    return dict(id=entry['id'],group=group,scores=results)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--arms',nargs='+',default=['da3','local','sam2','exact'])
    opt=parser.parse_args()
    rows=[run(group,entry,opt.arms) for group,entry in cases()]
    save(OUT/'mask-audit.json',rows)
