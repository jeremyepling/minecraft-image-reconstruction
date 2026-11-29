"""Compare photographed block rulers with source-only cues on frozen atlas offers."""
import argparse
from collections import Counter
from itertools import product
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
import benchmark
from benchmark.expanded_baseline import digest, read, save
from benchmark.floating_package_rechecks import native_mask
from engine.geometry import project
from engine.floating_sky import sky_support


def atlas_ok(o):
    proof=o["proof"]
    return (o["score"] >= .12 and proof.get("verified",0) >= max(4,.30*proof.get("tested",0))
            and proof.get("verified_span_fraction",0) >= .35)


def preserve(chart, offer, uv, mask):
    """Put an offered grid in the incumbent gauge, preserving every photographed cell center."""
    original=np.asarray(chart["H"])
    new=np.asarray(offer["H"])
    seen=project(np.linalg.inv(new) @ original,uv+.5)
    options=[]
    for swapped, x, y in product((False,True),(-1,1),(-1,1)):
        rotation=np.diag([x,y])
        if swapped:
            rotation=rotation[:,::-1]
        shift=np.rint(np.median(seen-(uv+.5) @ rotation.T,axis=0))
        offset=np.max(abs(seen-(uv+.5) @ rotation.T-shift))
        options.append((offset,np.column_stack((rotation,shift))))
    error, affine=min(options,key=lambda v:v[0])
    if error > .35:
        return None
    h=new @ np.vstack((affine,[0,0,1]))
    centers=project(h,uv+.5)
    pixel=np.floor(centers).astype(int)
    if not ((pixel>=0)&(pixel<mask.shape[::-1])).all() or not mask[pixel[:,1],pixel[:,0]].all():
        return None
    return h


def sprite_intersections(chart):
    cells={(c["u"],c["v"]):c for c in chart["cells"]}
    return np.array([q for q in sorted(cells) if all((q[0]+u,q[1]+v) in cells
                    for u,v in ((-1,0),(-1,-1),(0,-1)))],dtype=float).reshape(-1,2)


def line_support(segments, sites, rays):
    if not len(segments) or not len(sites):
        return 0.
    d=segments[:,1]-segments[:,0]
    length=np.linalg.norm(d,axis=1)
    keep=(length>=8) & (segments.max(1)>=sites.min(0)-2).all(1) & (segments.min(1)<=sites.max(0)+2).all(1)
    a,d,length=segments[keep,0],d[keep],length[keep]
    if not len(a):
        return 0.
    r=sites[:,None]-a
    t=np.einsum("ijk,jk->ij",r,d)/length**2
    near=np.linalg.norm(r-np.clip(t,0,1)[:,:,None]*d,axis=2)<=2
    unit=rays/np.maximum(1e-9,np.linalg.norm(rays,axis=2))[:,:,None]
    aligned=abs(np.einsum("iak,jk->iaj",unit,d/length[:,None]))>=np.cos(np.deg2rad(3))
    return float((aligned & near[:,None,:]).any(2).all(1).mean())


def evidence(h, vertices, fields, rgb, chart, brick, model):
    from benchmark.floating_learned_seams import STRIP,read_strip,predicted,gradient
    cues={}
    if len(vertices)>=8 and fields:
        sites=project(h,vertices)
        rays=np.stack([project(h,vertices+axis)-sites for axis in ([1,0],[0,1])],axis=1)
        for name,arr in fields.items():
            if name=="point":
                xy=arr[((arr>=sites.min(0)-2)&(arr<=sites.max(0)+2)).all(1)]
                hit=(np.linalg.norm(sites[:,None]-xy,axis=2)<=2).any(1)
                cues[name]=float(hit.mean())
            else:
                cues[name]=line_support(arr,sites,rays)
    if len(brick)>=8:
        pairs=[]
        for uv,axis in brick:
            for shift in (0,.5):
                strip=STRIP+np.float32([shift,0])
                xy=project(h,(strip if axis==0 else strip[...,::-1])+uv)
                pairs.append(read_strip(rgb,xy.astype("f")))
        probs=1/(1+np.exp(-np.clip(predicted(model,np.array(pairs),"cuda"),-35,35)))
        cues["brick"]=float(np.mean(probs[::2]-probs[1::2]))
        grad=gradient(np.array(pairs))/255
        cues["brick_gradient"]=float(np.mean(grad[::2]-grad[1::2]))
    return cues


def main():
    import torch
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("bank","fields","hawp","native","seam","out"):
        p.add_argument(key,type=Path)
    p.add_argument("--lighting-check",action="store_true",help="Other lights of held-out families and Gabled Hall 066.")
    a=p.parse_args()
    benchmark.__path__.append(str(a.seam.resolve()/"benchmark"))
    from benchmark.floating_learned_seams import cases,SeamNet
    from benchmark.floating_seam_options import handoff
    cv2.setNumThreads(1)
    model=SeamNet().cuda().eval()
    weights=a.seam/"benchmark/reviews/floating-learned-block-seams/seam-net-hard.pt"
    model.load_state_dict(torch.load(weights,weights_only=True))
    hashed={r["id"]:r for r in read(a.fields/"manifest.json")["cases"]}
    native={}
    for folder in [a.native,a.hawp/"runs/hawp/control-native"]:
        for r in read(folder/"manifest.json")["cases"]:
            native.setdefault(r["id"],(folder,r))
    output=[]
    entries=cases(a.bank)
    if a.lighting_check:
        entries=[(cohort,c["split"],c,None) for cohort in ("morning-full","afternoon-full")
                 for c in read(a.bank/cohort/"fixtures.json")["cases"]
                 if c["split"]=="test" or c["id"].startswith("front-066-")]
    for cohort,split,c,_ in entries:
        key=c["id"]
        if not a.lighting_check and cohort not in ("noon","new-layouts","additional-views"):
            continue
        bank=a.bank/cohort/"original"/key/"prediction-options.json"
        guard=a.bank/("guard-"+cohort)/"appearance/original"/key/"charts.json"
        src=Path(c["variants"]["original"]["image"])
        planes=handoff(a.bank,cohort,key)
        options,packet=read(bank),read(guard)
        assert digest(src)==options["source_sha256"]==packet["source_sha256"]==c["rgb_sha256"]
        assert digest(planes)==options["hand_sha256"]==packet["surfaces_sha256"]
        planes={p["id"]:p for p in read(planes)["planes"]}
        rgb=np.asarray(Image.open(src).convert("RGB"))
        sky=sky_support(Image.fromarray(rgb))
        fields={}
        if cohort=="noon":
            path=a.fields/(key+".npz")
            assert digest(path)==hashed[key]["sha256"]
            with np.load(path) as f:
                fields.update(point=f["points"]+.5,scale=f["xy"][f["votes"]>10])
            folder,r=native[key]
            path=folder/(key+".npz")
            assert digest(path)==r["sha256"] and r["source_sha256"]==c["rgb_sha256"]
            with np.load(path) as f:
                fields["native"]=f["xy"]
            fields["classical"]=cv2.createLineSegmentDetector(cv2.LSD_REFINE_STD).detect(cv2.cvtColor(rgb,cv2.COLOR_RGB2GRAY))[0].reshape(-1,2,2)
        walls=[]
        tally=Counter()
        for chart in packet["charts"]:
            cid=chart["id"]
            opts=options["planes"].get(cid,{}).get("options",[])
            if not chart["cells"] or not opts:
                continue
            tally["charted_offer_banks"]+=1
            base=next((o for o in opts if np.allclose(o["H"],chart["H"])),None)
            if base is None or not atlas_ok(base) or any(k in chart for k in ("export_uv","export_cells")):
                continue
            tally["incumbent_atlas"]+=1
            ties=[o for o in opts if o!=base and atlas_ok(o) and abs(o["score"]-base["score"])<=.10]
            if not ties:
                continue
            tally["atlas_ties"]+=1
            uv=np.array([[c["u"],c["v"]] for c in chart["cells"]])
            mask=native_mask(planes[cid],sky.shape[::-1]) & ~sky
            verts=sprite_intersections(chart)
            if len(verts)>80:
                verts=verts[np.linspace(0,len(verts)-1,80,dtype=int)]
            bricks={(c["u"],c["v"]):c["block_id"] for c in chart["cells"]
                    if not c.get("fallback") and "brick" in c["block_id"]}
            brick=[(np.array([u,v]),axis) for (u,v),block in sorted(bricks.items())
                   for axis,adj in [(0,(u-1,v)),(1,(u,v-1))] if bricks.get(adj)==block]
            if len(brick)>48:
                brick=[brick[i] for i in np.linspace(0,len(brick)-1,48,dtype=int)]
            if len(brick)>=8:
                tally["brick_atlas_ties"]+=1
            accepted=[]
            for o in ties:
                h=preserve(chart,o,uv,mask)
                if h is None:
                    continue
                displacement=np.max(np.linalg.norm(project(h,uv+.5)-project(np.array(chart["H"]),uv+.5),axis=1))
                if displacement<.05:
                    continue
                accepted.append((o,h))
            if not accepted:
                continue
            tally["preserved_ties"]+=1
            if len(brick)>=8:
                tally["brick_preserved_ties"]+=1
            scored=[]
            for o,h in [(base,np.array(chart["H"])),*accepted]:
                signals=evidence(h,verts,fields,rgb,chart,brick,model)
                scored.append(dict(name=o["name"],H=h.tolist(),atlas=o["score"],signals=signals))
            chosen={}
            for method,base_score in scored[0]["signals"].items():
                best=max(scored,key=lambda op:op["signals"][method])
                if best["signals"][method]>base_score+{"brick":.08,"brick_gradient":.03}.get(method,.05):
                    chosen[method]=best["name"]
            walls.append(dict(id=cid,cells=len(uv),vertices=len(verts),brick_edges=len(brick),
                              options=scored,chosen=chosen))
        output.append(dict(id=key,cohort=cohort,split=split,family=c["family"],rgb_sha256=digest(src),
                           chart_sha256=digest(guard),offers_sha256=digest(bank),tally=tally,walls=walls))
        print(key,dict(tally),[w["chosen"] for w in walls],flush=True)
    save(a.out,dict(rows=output,weights=digest(weights)))


if __name__=="__main__":
    main()
