"""Rank source grid rotations, pitches and origins against their native dense seam and corner maps."""
import argparse
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
import torch

from benchmark.expanded_baseline import read, save
from benchmark.floating_dense_grid_data import fixtures, sha, SEED
from benchmark.floating_dense_grid_reader import GridReader
from benchmark.floating_dense_grid_replay import native_fields
from benchmark.floating_package_rechecks import native_mask
from benchmark.floating_seam_options import evaluate, handoff
from engine.floating_sky import sky_support


def agreement_chart(xy, H, fields):
    inverse = np.linalg.inv(H)
    p = xy + .5
    coords = np.concatenate([p,p+[1,0],p+[0,1]]).astype(np.float32)[:,None,:]
    uv, ux, uy = np.split(cv2.perspectiveTransform(coords,inverse)[:,0],3)
    dx, dy = ux-uv, uy-uv
    norm = np.maximum(.0001, np.sqrt(dx*dx+dy*dy))
    distance = abs(uv-uv.round())/norm
    heads = (abs(dx)>abs(dy)).astype(int)
    predicted = distance <= 1.0
    corners = (distance*distance).sum(1) <= 4.0
    answer = {}
    for name, (actual, valid) in fields.items():
        if valid.sum() < 128:
            continue
        def f1(a,b):
            return 2*(a & b & valid).sum()/max(1, (a & valid).sum()+(b & valid).sum())
        score = []
        for i in range(2):
            # The channel follows the local line tangent even under perspective.
            horizontal = actual[:,0]
            vertical = actual[:,1]
            outcome = f1(predicted[:,i],np.where(heads[:,i]==0, horizontal, vertical))
            corner = f1(corners,actual[:,2])
            score.append(float(.8*outcome+.2*corner))
        answer[name] = score
    return answer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bank",type=Path)
    parser.add_argument("out",type=Path)
    parser.add_argument("model",type=Path)
    parser.add_argument("thresholds",type=Path)
    parser.add_argument("--include-train",action="store_true",help="Also cache full-noon source offers for trend scoring.")
    a = parser.parse_args()
    cv2.setNumThreads(1)
    model = GridReader().cuda()
    model.load_state_dict(torch.load(a.model,weights_only=True))
    model.eval()
    thresholds = read(a.thresholds)["validation_thresholds"]
    records = []
    for cohort,split,case,_ in fixtures(a.bank):
        if split == "train" and not a.include_train:
            continue
        route = a.bank/cohort/"original"/case["id"]
        offered = read(route/"prediction-options.json")
        chart_path = route/"charts.json"
        packet = read(chart_path)
        assert offered["source_sha256"] == packet["source_sha256"] == case["rgb_sha256"]
        source = handoff(a.bank,cohort,case["id"])
        assert sha(source) == offered["hand_sha256"]
        present = {c["id"] for c in packet["charts"]}
        eligible = [(cid, rec) for cid,rec in offered["planes"].items() if cid in present and
                    len(rec["options"])>=2 and (rec["selected"] or "incumbent") in {o["name"] for o in rec["options"]}]
        if not eligible:
            continue
        rgb_path = Path(case["variants"]["original"]["image"])
        assert sha(rgb_path) == case["rgb_sha256"]
        rgb = np.array(Image.open(rgb_path).convert("RGB"))
        dense, grad = native_fields(model,rgb)
        sky = sky_support(Image.fromarray(rgb))
        planes = {plane["id"]:plane for plane in read(source)["planes"]}
        for cid, rec in eligible:
            mask = native_mask(planes[cid],rgb.shape[1::-1]) & ~sky
            interior = cv2.erode(mask.astype(np.uint8),np.ones((5,5),np.uint8)).astype(bool)
            ys,xs = np.nonzero(interior)
            if not len(xs):
                continue
            rng = np.random.default_rng(SEED)
            ids = rng.choice(len(xs),size=min(len(xs),16000),replace=False)
            x,y = xs[ids],ys[ids]
            prediction = dense[y,x,:3]
            gradient = np.column_stack([grad[y,x],grad[y,x].min(1)])
            get_cut = lambda method: np.array([thresholds[method][h] for h in ("horizontal","vertical","corner")])
            fields = dict(network=(prediction>=get_cut("reader"),dense[y,x,3]>.6),
                          gradient=(gradient>=get_cut("gradient"),np.ones(len(x),bool)))
            xy = np.column_stack([x,y])
            options = {o["name"]:dict(score=o["score"],evidence=agreement_chart(xy,np.asarray(o["H"]),fields))
                       for o in rec["options"]}
            records.append(dict(case=case["id"],cohort=cohort,split=split,family=case["family"],plane=cid,
                                base=rec["selected"] or "incumbent",options=options,source_sha256=sha(rgb_path),
                                offers_sha256=sha(route/"prediction-options.json"),chart_sha256=sha(chart_path)))
    a.out.mkdir(parents=True,exist_ok=True)
    save(a.out/"source-options.json",dict(records=records,model=sha(a.model)))
    evaluate(a.bank,a.out)


if __name__ == "__main__":
    main()
