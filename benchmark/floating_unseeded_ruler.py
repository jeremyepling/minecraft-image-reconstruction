"""Pilot a source-only ruler on a photographed wall mask that has no current chart."""
import argparse
from pathlib import Path
import time
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import torch

from benchmark.expanded_baseline import read, save
from benchmark.floating_dense_grid_data import fixtures, sha, SEED
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import native_mask, border_filter
from benchmark.floating_rectified_ruler import local_chart, rectify, verifier
from benchmark.floating_seam_options import handoff
from benchmark.floating_selective_replay import assemble_arm
from benchmark.floating_wide_grid_reader import RulerReader, chips, geometry
from benchmark.front100_grid_match_provenance import face_overlap, owner_counts
from benchmark.mask_blocks import decoded_pack
from benchmark.texture_grid_support import empirical_cells
from engine.floating_appearance_grid import _fit_chart, propose_grids, apply_appearance
from engine.floating_sky import sky_support
from engine.geometry import UNIT, project


def projective_seed(sites, pred):
    center=np.median(sites,axis=0)
    width=max(40,float(np.max(np.ptp(sites,axis=0))))
    xy=(sites-center)/width
    T=np.array([[1/width,0,-center[0]/width],[0,1/width,-center[1]/width],[0,0,1]])
    gradients=np.stack([np.column_stack([np.cos(pred[:,2]),np.sin(pred[:,2])]),
                        np.column_stack([-np.sin(pred[:,3]),np.cos(pred[:,3])])],axis=1)
    gradients*=width/(32*(2**pred[:,:2,None]))
    top=None
    for c in np.linspace(-.4,.4,5):
        for d in np.linspace(-.4,.4,5):
            D=np.array([c,d])
            den=1.+xy@D
            L=np.eye(2)[None]/den[:,None,None]-D[:,None]*xy[:,None,:]/den[:,None,None]**2
            inverse=np.eye(3)
            inverse[2,:2]=D
            for axis in range(2):
                # Fit directions and scale jointly with comparable weight at far and near sites.
                weights=1/np.maximum(1e-6,np.linalg.norm(gradients[:,axis],axis=1))
                inverse[axis,:2]=np.linalg.lstsq((L*weights[:,None,None]).reshape(-1,2),
                                     (gradients[:,axis]*weights[:,None]).ravel(),rcond=None)[0]
            H=np.linalg.inv(inverse@T)
            g=geometry(H,sites)
            error=float(np.median(abs(g[:,:2]-pred[:,:2]))+.7*np.median(abs(g[:,2:4]-pred[:,2:4])))
            if top is None or error<top[0]:
                top=error,H
    H=top[1]
    current=geometry(H,sites)
    delta=(pred[:,4:6]+1j*pred[:,6:])*(current[:,4:6]-1j*current[:,6:])
    shift=np.angle(delta.mean(axis=0))/(2*np.pi)
    offset=np.eye(3)
    offset[:2,2]=-shift
    return H@offset


def improve(rgb,H,sites,model):
    def quality(h, locations):
        x=rectify(rgb,[local_chart(h,xy) for xy in locations])
        with torch.inference_mode():
            return float(model(torch.from_numpy(x).cuda())[:,0].sigmoid().mean())
    # The random source sites were frozen before the split. The verification
    # half cannot tune the proposals and can keep the unmodified direct seed.
    dev, check=sites[::2][:24],sites[1::2][:24]
    base=H.copy()
    for arg in ("phase","scale","slant","phase"):
        for axis in range(2):
            original=H
            opts=[H]
            values={"phase":(-.4,-.25,-.125,.125,.25,.4),"scale":(.5,.67,.85,1.16,1.5,2),
                    "slant":(-.12,-.05,.05,.12)}[arg]
            for value in values:
                T=np.eye(3)
                if arg=="phase":
                    T[axis,2]=value
                elif arg=="scale":
                    T[axis,axis]=value
                else:
                    T[axis,1-axis]=value
                opts.append(original@T)
            H=max(opts,key=lambda h:quality(h,dev))
    initial=quality(base,check)
    changed=quality(H,check)
    use=changed>initial+.08
    return H if use else base, dict(seed=initial,refined=changed,accepted=use)


def first_hit(chart, case):
    folder=Path(case["frame"])
    assert sha(folder/"labels.json")==case["reference_sha256"]["labels.json"]
    assert sha(folder/"labels.npz")==case["reference_sha256"]["labels.npz"]
    faces={f["id"]:f for f in read(folder/"labels.json")["faces"]}
    with np.load(folder/"labels.npz") as arrays:
        owner=arrays["face_id"]
    matched=set()
    evidence=[]
    for cell in chart["cells"]:
        uv=np.array([cell["u"],cell["v"]])
        quad=project(np.asarray(chart["H"]),uv+UNIT)
        counts=owner_counts(quad,owner)
        winner=max(counts,key=counts.get,default=0)
        face=faces.get(winner)
        iou,_=face_overlap(quad,face) if face else (0.,None)
        if iou>=.8:
            matched.add(winner)
        evidence.append(iou)
    return dict(cells=len(evidence),distinct80=len(matched),median_iou=float(np.median(evidence)) if evidence else 0.)


def label_image(rgb,mask,charts,raw,out,case,cid):
    x,y=np.nonzero(mask)[::-1]
    box=(max(0,x.min()-10),max(0,y.min()-10),min(rgb.shape[1],x.max()+11),min(rgb.shape[0],y.max()+11))
    sheet=Image.new("RGB",(1050,790),"#13181d")
    draw=ImageDraw.Draw(sheet)
    try:
        font=ImageFont.truetype("arial.ttf",16)
    except OSError:
        font=ImageFont.load_default()
    draw.text((12,10),f"{case}  /  {cid}   |   Wall with no incumbent ruler   |   Orange: sampled    Green: retained",fill="white",font=font)
    for i,(title,c) in enumerate([("Source mask",None),*charts.items()]):
        img=rgb.copy()
        img[~mask]=(img[~mask]*.4).astype(np.uint8)
        for grid,color in ((raw.get(title),(255,132,47)),(c,(74,255,185))):
            if grid:
                for v in grid["cells"]:
                    quad=project(np.asarray(grid["H"]),np.array([v["u"],v["v"]])+UNIT)
                    cv2.polylines(img,[np.rint(quad-.5).astype(np.int32)],True,color,1,cv2.LINE_AA)
        pic=Image.fromarray(img).crop(box)
        pic.thumbnail((335,335))
        xpos,ypos=12+345*(i%3),365*(i//3)
        sheet.paste(pic,(xpos,ypos+65))
        draw.text((xpos,ypos+40),title,fill="white",font=font)
    out.parent.mkdir(parents=True,exist_ok=True)
    sheet.save(out,quality=92)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("bank",type=Path)
    p.add_argument("weights",type=Path)
    p.add_argument("out",type=Path)
    p.add_argument("case_masks",nargs="+",help="case/mask pairs selected for this diagnostic pilot")
    a=p.parse_args()
    cv2.setNumThreads(1)
    reader=RulerReader().cuda().eval()
    reader.load_state_dict(torch.load(a.weights/"ruler.pt",weights_only=True))
    model=verifier().eval()
    model.load_state_dict(torch.load(a.weights/"rectified/rectified.pt",weights_only=True))
    groups=("noon","morning-full","afternoon-full","new-layouts","additional-views")
    entries={c["id"]:(g,c["split"],c) for g in groups for c in read(a.bank/g/"fixtures.json")["cases"]}
    results=[]
    for pair in a.case_masks:
        key,cid=pair.rsplit("/",1)
        cohort,split,case=entries[key]
        source=handoff(a.bank,cohort,key)
        original=a.bank/("guard-"+cohort)/"appearance/original"/key
        packet=read(original/"charts.json")
        assert sha(original/"charts.json")==read(original/"case.json")["charts_sha256"]
        path=Path(case["variants"]["original"]["image"])
        assert sha(path)==packet["source_sha256"]==case["rgb_sha256"] and sha(source)==packet["surfaces_sha256"]
        assert all(c["id"]!=cid and not c["id"].startswith(cid+"~p") for c in packet["charts"]),pair
        planes=read(source)["planes"]
        plane=next(p for p in planes if p["id"]==cid)
        rgb=np.asarray(Image.open(path).convert("RGB"))
        sky=sky_support(Image.fromarray(rgb))
        mask=native_mask(plane,rgb.shape[1::-1]) & ~sky
        y,x=np.nonzero(cv2.erode(mask.astype(np.uint8),np.ones((3,3),np.uint8))[::2,::2])
        rng=np.random.default_rng(SEED)
        pick=rng.choice(len(x),min(len(x),128),replace=False)
        sites=np.column_stack([2*x[pick]+.5,2*y[pick]+.5])
        with torch.inference_mode():
            pred=reader(torch.from_numpy(chips(rgb,sites,np.ones(len(sites)))).cuda()).cpu().numpy()
        seed=projective_seed(sites,pred)
        adjusted,check=improve(rgb,seed,sites,model)
        from benchmark.floating_wide_atlas_seed import anchor_grid
        anchored,anchor_trace=anchor_grid(rgb,mask,seed)
        charts={}
        raw={}
        for name,H in (("direct",seed),("verified",adjusted),("atlas-anchored",anchored)):
            if H is None:
                charts[name]=dict(id=cid,H=seed.tolist(),cells=[])
                continue
            chart=border_filter([_fit_chart(plane,{},dict(H=H),"independent-texture-fold",mask,rgb)],sky)[0][0]
            raw[name]=chart
            allowed=empirical_cells(chart,rgb)
            charts[name]=dict(chart,cells=[c for c in chart["cells"] if (c["u"],c["v"]) in allowed])
        # The same source mask receives the existing Appearance Grid proposal budget.
        proposals,proof=propose_grids(packet,[plane],rgb,sky)
        unseeded,_=apply_appearance(packet,proposals,proof,rgb)
        raw["appearance-on-mask"]=proposals.get(cid)
        charts["appearance-on-mask"]=next((c for c in unseeded["charts"] if c["id"]==cid),dict(id=cid,H=seed.tolist(),cells=[]))
        # Freeze all ordinary outputs before accessing first-hit or decoded scoring references.
        case_out=a.out/key/cid
        case_out.mkdir(parents=True,exist_ok=True)
        save(case_out/"predictions.json.gz",dict(charts=charts,raw=raw,anchor_trace=anchor_trace))
        label_image(rgb,mask,charts,raw,a.out/"labeled"/(key+"-"+cid+".jpg"),key,cid)
        row=dict(case=key,plane=cid,source=sha(path),handoff=sha(source),chart_sha256=sha(original/"charts.json"),
                 source_quality=check,arms={})
        baseline=None
        for name,added in (("baseline",None),*charts.items()):
            directory=case_out/name
            packet_charts=packet["charts"]+([added] if added and added["cells"] else [])
            assembly=assemble_arm(dict(packet,charts=packet_charts),planes,rgb,{},2.5,directory,
                        save_trace=True,appearance_join=True,coplanar_placement=True,projected_material=True,selected_orientation=True)
            score,_=score_export(case,directory/"reconstruction.zip",assembly)
            if baseline is None:
                baseline=decoded_pack(directory/"reconstruction.zip")
            row["arms"][name]=dict(score=score,selected=assembly["selected"],changed=decoded_pack(directory/"reconstruction.zip")!=baseline,
                                  native=first_hit(added,case) if added else dict(cells=0,distinct80=0))
            if raw.get(name):
                row["arms"][name]["pre_verification"]=first_hit(raw[name],case)
                row["arms"][name]["atlas_hits"]=sum(not c.get("fallback") for c in raw[name]["cells"])
        results.append(row)
        save(a.out/"results.json.gz",results)
        print(key,cid,[(k,v["native"],v["score"]["geometry"]["strict"]) for k,v in row["arms"].items()],flush=True)


if __name__=="__main__":
    main()
