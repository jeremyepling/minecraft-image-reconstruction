"""Measure line recall on the actual authored openings, verified against native first-hit owners."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from itertools import repeat
from pathlib import Path
import json
import numpy as np
import cv2
from PIL import Image

from benchmark.expanded_baseline import digest, read
from benchmark.hawp_structural_score import point_hits
from training.front_layouts import design


def window_samples(case):
    frame = Path(case["frame"])
    for name, sha in case["reference_sha256"].items():
        if digest(frame/name)!=sha:
            raise ValueError(frame/name)
    lab=read(frame/"labels.json")
    with np.load(frame/"labels.npz") as arrays:
        owners,depth=arrays["face_id"],arrays["depth_z"]
    number=int(case["id"].split("-")[1])
    holes={}
    meta, built, _ = design(number,window_cells=holes)
    if meta["layout"]!=case["layout"]:
        raise ValueError(meta["layout"])
    # The release generator translates the same block design by this offset.
    offset=np.array([384*number,145,0])
    for b in lab["blocks"]:
        if built[tuple(np.array(b["xyz_world"])-offset)] != b["block_id"].removeprefix("minecraft:"):
            raise ValueError("Mismatch to release layout")
    camera=lab["camera"]
    rays=np.linalg.inv(camera["K"]).T @ np.array(camera["world_to_camera_rotation"])
    eye=camera["eye_world"]
    results={"open":[],"recess":[]}
    for f in lab["faces"]:
        if not f["normal_world"][2]:
            continue
        xyz=np.array(f["xyz_world"])-offset
        corners=np.array(f["corners_world"])
        center=corners.mean(0)
        quad=np.array(f["corners_px"])
        for edge in range(4):
            nex=(edge+1)%4
            step=np.rint(corners[edge]+corners[nex]-2*center).astype(int)
            target=tuple(xyz+step)
            if target not in holes or target in built:
                continue
            a,b=quad[[edge,nex]]
            d=b-a
            length=np.linalg.norm(d)
            if length<8:
                continue
            n=np.array([-d[1],d[0]])/length
            if (quad.mean(0)-a)@n<0:
                n=-n
            points=a+np.linspace(.18,.82,5)[:,None]*d
            inside,outside=[(points+k*n).astype(int) for k in (2,-2)]
            valid=((inside>=0)&(outside>=0)&(inside<owners.shape[::-1])&(outside<owners.shape[::-1])).all(1)
            i,o=inside[valid],outside[valid]
            if not len(o):
                continue
            visible=(owners[i[:,1],i[:,0]]==f["id"]) & (owners[o[:,1],o[:,0]]!=f["id"])
            # Exclude rim samples whose opening side is occluded by closer geometry.
            direction=np.column_stack([o+.5,np.ones(len(o))])@rays[:,2]
            plane_depth=(corners[edge,2]-eye[2])/direction
            visible &= (owners[o[:,1],o[:,0]]==0) | (depth[o[:,1],o[:,0]]>=plane_depth-.02)
            angle=np.degrees(np.arctan2(d[1],d[0]))%180
            results[holes[target]].extend([*point,angle] for point in points[valid][visible])
    return results


def run(case,args):
    key=case["id"]
    path=Path(case["variants"]["original"]["image"])
    if digest(path)!=case["rgb_sha256"]:
        raise ValueError(path)
    cv2.setNumThreads(1)
    rgb=np.asarray(Image.open(path).convert("RGB"))
    gray=cv2.cvtColor(rgb,cv2.COLOR_RGB2GRAY)
    fields={"classical":cv2.createLineSegmentDetector(cv2.LSD_REFINE_STD).detect(gray)[0].reshape(-1,2,2)}
    for m,folders in [("native",[args.native,args.local/"control-native"]),
                      ("hawp",[args.local/"segments",args.local/"control-segments"]),("hawp768",[args.local/"highres"])]:
        blob=next(folder/(key+".npz") for folder in folders if (folder/(key+".npz")).is_file())
        with np.load(blob) as f:
            fields[m]=f["xy"][f["score"]>.05] if m.startswith("hawp") else f["xy"]
    scores={}
    for kind,coords in window_samples(case).items():
        p=np.asarray(coords).reshape(-1,3)
        scores[kind]={"total":len(p),**{m:int(point_hits(lines,p[:,:2],p[:,2]).sum()) for m,lines in fields.items()}}
    return dict(id=key,scores=scores)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ("fixture","local","native","out"):
        p.add_argument(arg,type=Path)
    args=p.parse_args()
    with ProcessPoolExecutor(4) as pool:
        rows=list(pool.map(run,read(args.fixture)["cases"],repeat(args)))
    args.out.write_text(json.dumps(rows,separators=(",",":")))
    for kind in ("open","recess"):
        print(kind,{k:sum(r["scores"][kind][k] for r in rows) for k in rows[0]["scores"][kind]})


if __name__=="__main__":
    main()
