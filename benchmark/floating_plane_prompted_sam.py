"""SAM 2.1 tiny mask proposals from source-only interior point prompts."""
import time
import subprocess
import cv2
import numpy as np
import torch
from PIL import Image
from sam2.build_sam import build_sam2
from sam2.sam2_image_predictor import SAM2ImagePredictor
from benchmark.floating_plane_split_proposals import OUT, cases, read, digest, save

def points(mask):
    # Fixed 3x3 image-space tiles each supply their most interior receiver pixel.
    ys,xs=np.where(mask)
    box=[xs.min(),ys.min(),xs.max()+1,ys.max()+1]
    distance=cv2.distanceTransform(mask.astype('B'),cv2.DIST_L2,3)
    xcuts=np.linspace(box[0],box[2],4,dtype=int)
    ycuts=np.linspace(box[1],box[3],4,dtype=int)
    result=[]
    for x0,x1 in zip(xcuts,xcuts[1:]):
        for y0,y1 in zip(ycuts,ycuts[1:]):
            tile=distance[y0:y1,x0:x1]
            if tile.size and tile.max()>=6:
                y,x=np.unravel_index(tile.argmax(),tile.shape)
                result.append([int(x0+x),int(y0+y)])
    return result

def partition(model,rgb,mask):
    model.set_image(rgb)
    proposals=[]
    samples=points(mask)
    for point in samples:
        predictions,scores,_=model.predict(point_coords=np.array([point]),
                    point_labels=np.ones(1,dtype=int),multimask_output=True)
        for k,(pred,score) in enumerate(zip(predictions,scores)):
            pred=pred.astype(bool)
            kept=pred&mask
            size=kept.sum()
            fraction=size/mask.sum()
            if score>=.78 and .055<=fraction<=.86 and size>=.7*pred.sum():
                proposals.append((float(score),size,point,k,kept))
    out=np.zeros(mask.shape,'B')
    used=[]
    for score,size,point,k,region in sorted(proposals,key=lambda r:-r[0]):
        free=region&(out==0)
        if free.sum()<.72*size or free.sum()<.05*mask.sum():
            continue
        out[free]=len(used)+1
        used.append(dict(score=score,point=point,mask_index=k,pixels=int(free.sum())))
        if len(used)>=5:
            break
    out[mask&(out==0)]=len(used)+1
    return out,dict(prompts=samples,accepted=used)

def main():
    source=OUT/'sam2-source'
    weights=OUT/'sam2.1_hiera_tiny.pt'
    sha=digest(weights)
    rev=subprocess.check_output(['git','-C',str(source),'rev-parse','HEAD'],text=True).strip()
    if (sha!='7402e0d864fa82708a20fbd15bc84245c2f26dff0eb43a4b5b93452deb34be69' or
            rev!='2b90b9f5ceec907a1c18123530e92e794ad901a4'):
        raise ValueError('Expected the pinned official SAM 2.1 tiny checkpoint and source')
    predictor=SAM2ImagePredictor(build_sam2('configs/sam2.1/sam2.1_hiera_t.yaml',str(weights)))
    cv2.setNumThreads(1)
    with torch.inference_mode(),torch.autocast('cuda',dtype=torch.bfloat16):
        for group,entry in cases():
            out=OUT/entry['id']
            image=entry['variants']['original']['image']
            with Image.open(image) as raw:
                rgb=np.array(raw.convert('RGB'))
            with np.load(out/'da3.npz') as data:
                mask=data['labels']>0
            start=time.perf_counter()
            result,proof=partition(predictor,rgb,mask)
            np.savez_compressed(out/'sam2.npz',labels=result)
            save(out/'sam2.json',dict(source_sha256=entry['rgb_sha256'],weights_sha256=sha,revision=rev,
                 output_sha256=digest(out/'sam2.npz'),seconds=time.perf_counter()-start,**proof))
            print(entry['id'],len(proof['accepted']),flush=True)

if __name__=='__main__':
    main()
