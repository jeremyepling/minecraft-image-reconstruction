"""Verify complete proposed rulers on rectified single-cell detail and three-cell context."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import time

import cv2
import numpy as np
from PIL import Image
import torch
from torch.nn import functional as F

from benchmark.expanded_baseline import read, save
from benchmark.floating_dense_grid_data import fixtures, sha, SEED
from benchmark.floating_package_rechecks import native_mask
from benchmark.floating_seam_options import handoff
from benchmark.floating_wide_grid_reader import RulerReader, GRID, SIZE, examples, face_homography
from benchmark.floating_wide_grid_options import option_metrics
from engine.floating_sky import sky_support


def local_chart(H, site):
    """Put the candidate cell containing the observed site at the rectified center."""
    inv=np.linalg.inv(H)
    uv=inv@np.r_[site,1.]
    uv=uv[:2]/uv[2]
    middle=np.floor(uv)+.5
    coords=np.array([middle,middle+[1,0],middle+[0,1]],np.float64)
    xy=cv2.perspectiveTransform(coords[:,None],H)[:,0]
    vectors=xy[1:]-xy[:1]
    # Sort by amount of vertical image motion: horizontal world axis first.
    h,v=np.argsort(abs(vectors[:,1])/np.maximum(np.linalg.norm(vectors,axis=1),1e-6))
    T=np.zeros((3,3),float)
    T[h,0]=1 if vectors[h,0]>=0 else -1
    T[v,1]=1 if vectors[v,1]>=0 else -1
    T[:2,2]=middle
    T[2,2]=1
    return H@T


def rectify(rgb, transforms):
    """The same candidate supplies both RGB patches; no reference pixels are read."""
    matrices=np.asarray(transforms)
    squares=[]
    for extent in (1,3):
        xy=np.einsum("nij,hwj->nhwi",matrices,np.dstack([GRID*extent,np.ones_like(GRID[:,:,0])]))
        xy=(xy[...,:2]/xy[...,2:]-.5).astype(np.float32).reshape(-1,SIZE,2)
        sampled=cv2.remap(rgb,xy,None,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        squares.append(sampled.reshape(-1,SIZE,SIZE,3))
    return np.concatenate(squares,axis=-1)


def sample_frame(row):
    count=64 if row["split"]=="train" else 24
    folder=Path(row["frame"])
    for k,h in {"rgb.png":row["rgb_sha256"],**row["reference_sha256"]}.items():
        assert sha(folder/k)==h
    face={f["id"]:f for f in read(folder/"labels.json")["faces"] if
          f["direction"] not in ("up","down") and f["visible_pixels"]>=24}
    with np.load(folder/"labels.npz") as f:
        owner=f["face_id"]
    rgb=np.asarray(Image.open(folder/"rgb.png").convert("RGB"))
    y,x=np.nonzero(np.isin(owner[::3,::3],list(face)))
    rng=np.random.default_rng(SEED+int(row["rgb_sha256"][:8],16))
    picks=rng.choice(len(x),count,replace=len(x)<count)
    transforms=[]
    targets=[]
    for y0,x0 in zip(y[picks]*3,x[picks]*3):
        H=local_chart(face_homography(face[owner[y0,x0]]),[x0+.5,y0+.5])
        transforms.append(H)
        targets.append(1)
        for kind in (0,1):
            T=np.eye(3)
            axis=rng.integers(2)
            if kind==0:
                T[axis,axis]=rng.choice([.5,.667,1.5,2.])
                if rng.random()<.35:
                    T[1-axis,1-axis]=T[axis,axis]
                # Physical impostors which align on real corners instead of centers.
                if rng.random()<.5:
                    T[axis,2]=(T[axis,axis]-1)*.5
            elif rng.random()<.75:
                T[axis,2]=rng.choice([-.5,-.333,-.25,.25,.333,.5])
            else:
                T[axis,1-axis]=rng.choice([-.28,-.15,.15,.28])
            transforms.append(H@T)
            targets.append(0)
    return rectify(rgb,transforms),np.uint8(targets)


def verifier():
    model=RulerReader()
    model.decode[-1]=torch.nn.Linear(128,1)
    return model.cuda().to(memory_format=torch.channels_last)


def train(capture,bank,out):
    torch.manual_seed(SEED)
    cv2.setNumThreads(1)
    rows=examples(capture,bank)
    xs=[]; ys=[]; splits=[]
    with ThreadPoolExecutor(4) as pool:
        for row,(x,y) in zip(rows,pool.map(sample_frame,rows)):
            xs.append(x)
            ys.append(y)
            splits.extend([(row["group"],row["split"])]*len(y))
    print("rectified training bank ready",len(splits),flush=True)
    x=torch.from_numpy(np.concatenate(xs)).cuda()
    y=torch.from_numpy(np.concatenate(ys)).cuda().float()
    ids=torch.as_tensor([i for i,(_,s) in enumerate(splits) if s=="train"],device="cuda")
    model=verifier()
    optim=torch.optim.AdamW(model.parameters(),lr=.001,weight_decay=.001)
    start=time.perf_counter()
    for epoch in range(8):
        for ix in ids[torch.randperm(len(ids),device="cuda")].split(128):
            with torch.autocast(device_type="cuda",dtype=torch.bfloat16):
                logits=model(x[ix])[:,0].float()
                loss=F.binary_cross_entropy_with_logits(logits,y[ix],pos_weight=torch.tensor(2.,device="cuda"))
            optim.zero_grad(set_to_none=True)
            loss.backward()
            optim.step()
        if epoch==4:
            optim.param_groups[0]["lr"]*=.4
    torch.cuda.synchronize()
    elapsed=time.perf_counter()-start
    torch.save(model.state_dict(),out/"rectified.pt")
    with torch.inference_mode():
        probs=torch.cat([model(z)[:,0].sigmoid() for z in x.split(128)]).cpu().numpy()
    actual=y.cpu().numpy()
    results={}
    for group,split in sorted(set(splits)):
        if split=="train":
            continue
        keep=np.array([s==(group,split) for s in splits])
        p=probs[keep].reshape(-1,3)
        results[group+"/"+split]=dict(groups=len(p),align_vs_pitch=float((p[:,0]>p[:,1]).mean()),
            align_vs_phase_or_slant=float((p[:,0]>p[:,2]).mean()),both=float((p[:,0]>p[:,1:].max(axis=1)).mean()))
    save(out/"training.json",dict(metrics=results,training_crops=len(ids),seconds=elapsed,checkpoint=sha(out/"rectified.pt")))
    print(results,flush=True)


def score(bank,out,wide):
    rows=read(wide/"source.json.gz")["records"]
    by_case={}
    for r in rows:
        by_case.setdefault(r["case"],[]).append(r)
    model=verifier().eval()
    model.load_state_dict(torch.load(out/"rectified.pt",weights_only=True))
    began=time.perf_counter()
    for cohort,split,case,_ in fixtures(bank):
        if case["id"] not in by_case:
            continue
        rgb=np.asarray(Image.open(case["variants"]["original"]["image"]).convert("RGB"))
        assert sha(Path(case["variants"]["original"]["image"]))==case["rgb_sha256"]
        sky=sky_support(Image.fromarray(rgb))
        route=bank/cohort/"original"/case["id"]/"prediction-options.json"
        offers=read(route)
        source=handoff(bank,cohort,case["id"])
        assert sha(source)==offers["hand_sha256"]
        planes={p["id"]:p for p in read(source)["planes"]}
        for r in by_case[case["id"]]:
            assert sha(route)==r["offers_sha256"] and r["source_sha256"]==case["rgb_sha256"]
            cid=r["plane"]
            options={o["name"]:np.asarray(o["H"]) for o in offers["planes"][cid]["options"]}
            options["__synthesized"]=np.array(r["generated"]["H"])
            mask=native_mask(planes[cid],rgb.shape[1::-1]) & ~sky
            y,x=np.nonzero(mask[::4,::4])
            rng=np.random.default_rng(SEED)
            ii=rng.choice(len(x),min(48,len(x)),replace=False)
            sites=np.column_stack([4*x[ii]+.5,4*y[ii]+.5])
            for name,H in options.items():
                # Fixed photographed locations compared across every possible ruler.
                transforms=[local_chart(H,site) for site in sites]
                stack=rectify(rgb,transforms)
                with torch.inference_mode():
                    p=model(torch.from_numpy(stack).cuda())[:,0].sigmoid().cpu().numpy()
                target=r["generated"] if name=="__synthesized" else r["options"][name]
                target["direct_loss"]=target["loss"]
                target["loss"]=float(1-p.mean())
    save(out/"source.json.gz",dict(records=rows,model=sha(out/"rectified.pt"),seconds=time.perf_counter()-began))
    option_metrics(bank,rows,out)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("capture",type=Path)
    p.add_argument("bank",type=Path)
    p.add_argument("wide",type=Path)
    a=p.parse_args()
    out=a.wide/"rectified"
    out.mkdir(exist_ok=True)
    train(a.capture,a.bank,out)
    score(a.bank,out,a.wide)
