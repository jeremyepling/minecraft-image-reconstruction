"""Score the same photographed wall sites under each frozen grid prediction."""
import argparse
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
import torch

from benchmark.expanded_baseline import read,save
from benchmark.floating_dense_grid_data import fixtures,sha,SEED
from benchmark.floating_package_rechecks import native_mask
from benchmark.floating_seam_options import handoff,choose as dense_choose
from benchmark.floating_wide_grid_options import choose
from benchmark.floating_wide_grid_reader import chips,face_homography,geometry,native_metrics,RulerReader
from engine.floating_sky import sky_support


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("bank",type=Path)
    p.add_argument("wide",type=Path)
    p.add_argument("dense",type=Path)
    a=p.parse_args()
    keys=lambda rows:{(r["case"],r["plane"]):r for r in rows}
    source=keys(read(a.wide/"source.json.gz")["records"])
    rectified=keys(read(a.wide/"rectified/source.json.gz")["records"])
    dense=keys(read(a.dense/"source-options.json")["records"])
    assert set(source)==set(rectified)==set(dense)
    wide_rule=read(a.wide/"options.json")["tuned"]
    rect_rule=read(a.wide/"rectified/options.json")["tuned"]
    dense_rule=read(a.dense/"option-metrics.json")["network_alone"]
    reader=RulerReader().cuda().eval()
    reader.load_state_dict(torch.load(a.wide/"ruler.pt",weights_only=True))
    all_values=defaultdict(lambda:defaultdict(list))
    rows=[]
    for g,s,case,_ in fixtures(a.bank):
        subset=[r for k,r in source.items() if k[0]==case["id"]]
        if not subset:
            continue
        frame=Path(case["frame"])
        image=Path(case["variants"]["original"]["image"])
        assert sha(image)==case["rgb_sha256"]
        rgb=np.asarray(Image.open(image).convert("RGB"))
        sky=sky_support(Image.fromarray(rgb))
        hand=handoff(a.bank,g,case["id"])
        planes={p["id"]:p for p in read(hand)["planes"]}
        offers_file=a.bank/g/"original"/case["id"]/"prediction-options.json"
        offered=read(offers_file)
        assert sha(hand)==offered["hand_sha256"]
        # Generate each result from RGB, source masks, and frozen options before scoring.
        predictions=[]
        for r in subset:
            key=r["case"],r["plane"]
            cid=r["plane"]
            assert sha(offers_file)==r["offers_sha256"]==dense[key]["offers_sha256"]==rectified[key]["offers_sha256"]
            mask=native_mask(planes[cid],rgb.shape[1::-1]) & ~sky
            y,x=np.nonzero(cv2.erode(mask.astype(np.uint8),np.ones((5,5),np.uint8))[::2,::2])
            rng=np.random.default_rng(SEED)
            pick=rng.choice(len(x),min(128,len(x)),replace=False)
            loc=np.column_stack([2*x[pick]+.5,2*y[pick]+.5])
            options={o["name"]:np.asarray(o["H"]) for o in offered["planes"][cid]["options"]}
            selected=dict(atlas=r["base"],dense=dense_choose(dense[key],"network",dense_rule["weight"],dense_rule["margin"]),
                          wide=choose(r,wide_rule),rectified=choose(rectified[key],rect_rule))
            predictions_at={k:geometry(options[n],loc) for k,n in selected.items()}
            predictions_at["synthesized"]=geometry(np.array(r["generated"]["H"]),loc)
            with torch.inference_mode():
                predictions_at["raw_field"]=reader(torch.from_numpy(chips(rgb,loc,np.ones(len(loc)))).cuda()).cpu().numpy()
            predictions.append((cid,loc,predictions_at))
        for name in ("labels.json","labels.npz"):
            assert sha(frame/name)==case["reference_sha256"][name]
        faces={f["id"]:f for f in read(frame/"labels.json")["faces"] if f["direction"] not in ("up","down")}
        with np.load(frame/"labels.npz") as data:
            ids=data["face_id"]
        for cid,loc,predictions_at in predictions:
            x,y=loc.astype(int).T
            owner=ids[y,x]
            valid=np.isin(owner,list(faces))
            if not valid.any():
                continue
            truth=np.zeros((len(loc),8),np.float32)
            for fid in set(owner[valid].tolist()):
                ix=owner==fid
                truth[ix]=geometry(face_homography(faces[fid]),loc[ix],world_order=True)
            predictions_at["target"]=truth
            for k,v in predictions_at.items():
                all_values[s][k].append(v[valid])
            rows.append(dict(case=case["id"],chart=cid,group=s,sites=int(valid.sum()),sampled=len(valid)))
    summary={}
    for s,arrays in all_values.items():
        truth=np.concatenate(arrays.pop("target"))
        summary[s]={k:native_metrics(np.concatenate(v),truth) for k,v in arrays.items()}
    save(a.wide/"native-offers.json.gz",dict(splits=summary,rows=rows))
    print({s:{k:v["pitch_median_abs_octaves"] for k,v in g.items()} for s,g in summary.items()})


if __name__=="__main__":
    main()
