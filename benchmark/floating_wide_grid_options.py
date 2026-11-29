"""Read source-only two-axis pitch, slant and phase on the archived ruler proposals."""
import argparse
from pathlib import Path
import time

import cv2
import numpy as np
from PIL import Image
import torch

from benchmark.expanded_baseline import read, save
from benchmark.floating_dense_grid_data import fixtures, sha, SEED
from benchmark.floating_package_rechecks import native_mask
from benchmark.floating_seam_options import handoff, scores, stats
from benchmark.floating_wide_grid_reader import chips, geometry, RulerReader
from engine.floating_sky import sky_support


def field_score(H, sites, prediction):
    estimate = geometry(H, sites)
    pitch = np.abs(prediction[:, :2] - estimate[:, :2]).clip(0, 1.5)
    slant = np.abs(prediction[:, 2:4] - estimate[:, 2:4]).clip(0, .5)
    phase = prediction[:, 4:6]*estimate[:, 4:6] + prediction[:, 6:]*estimate[:, 6:]
    # Low-amplitude circular outputs express phase uncertainty. Pitch units are octaves.
    loss = pitch + .7*slant - .35*phase
    return float(loss.mean())


def direct_candidate(H, sites, prediction):
    # Fit a screenshot-only local change of basis while preserving the
    # incumbent's projective denominator in its original chart coordinates.
    center = np.median(sites,axis=0)
    inverse = np.linalg.inv(H)
    q = inverse @ np.r_[center,1.]
    origin = q[:2]/q[2]
    jac = (inverse[:2,:2] - origin[:,None]*inverse[2,:2])/q[2]
    spacing = 1/np.linalg.norm(jac,axis=1)
    h, v = np.argsort(-np.abs(jac[:,0])*spacing)
    sign = np.sign([jac[h,0], jac[v,1]])
    expected = geometry(H,sites)
    pitch_residual = np.median(prediction[:,:2]-expected[:,:2],axis=0).clip(-1,1)
    angle_residual = np.median(prediction[:,2:4]-expected[:,2:4],axis=0).clip(-.09,.09)
    # Only use model slant adjustments where all four spatial quadrants agree.
    for axis in range(2):
        residual = prediction[:,2+axis]-expected[:,2+axis]
        for group in (sites[:,0]<center[0],sites[:,0]>=center[0],sites[:,1]<center[1],sites[:,1]>=center[1]):
            if not group.any() or np.sign(np.median(residual[group]))!=np.sign(angle_residual[axis]):
                angle_residual[axis] = 0
                break
    angles = geometry(H,center[None])[0,2:4]+angle_residual
    new_jac = jac.copy()
    new_jac[h] = sign[0]*np.array([np.cos(angles[0]),np.sin(angles[0])])/(spacing[h]*2**pitch_residual[0])
    new_jac[v] = sign[1]*np.array([-np.sin(angles[1]),np.cos(angles[1])])/(spacing[v]*2**pitch_residual[1])
    if np.linalg.cond(new_jac) > 12:
        return H
    A = jac @ np.linalg.inv(new_jac)
    T = np.eye(3)
    T[:2,:2] = A
    T[:2,2] = origin - A @ origin
    changed = H @ T
    phase = geometry(changed,sites)
    exp_phase = phase[:,4:6] + 1j*phase[:,6:]
    pred_phase = prediction[:,4:6] + 1j*prediction[:,6:]
    residual = (pred_phase * exp_phase.conj()).mean(axis=0)
    # Only phase-lock an axis when measurements agree across the supported pixels.
    delta = np.where(abs(residual)>.15, np.angle(residual)/(2*np.pi),0)
    offset = np.zeros(2)
    offset[[h,v]] = -sign*delta
    T[:2,2] += A @ offset
    return H @ T


def make_predictions(bank, weights, out):
    model = RulerReader().cuda().eval()
    model.load_state_dict(torch.load(weights,weights_only=True))
    began = time.perf_counter()
    records = []
    for cohort,split,case,_ in fixtures(bank):
        if split=="train":
            continue
        route = bank/cohort/"original"/case["id"]
        offered_path = route/"prediction-options.json"
        offers = read(offered_path)
        chart_file = route/"charts.json"
        packet = read(chart_file)
        source = handoff(bank,cohort,case["id"])
        assert sha(source)==offers["hand_sha256"]
        path = Path(case["variants"]["original"]["image"])
        assert sha(path)==offers["source_sha256"]==packet["source_sha256"]==case["rgb_sha256"]
        rgb = np.asarray(Image.open(path).convert("RGB"))
        sky = sky_support(Image.fromarray(rgb))
        planes = {p["id"]:p for p in read(source)["planes"]}
        charts = {c["id"]:c for c in packet["charts"]}
        for cid, rec in offers["planes"].items():
            base = rec["selected"] or "incumbent"
            options = {o["name"]:o for o in rec["options"]}
            if cid not in charts or base not in options or len(options)<2:
                continue
            mask = native_mask(planes[cid],rgb.shape[1::-1]) & ~sky
            inside = cv2.erode(mask.astype(np.uint8), np.ones((5,5),np.uint8))
            ys,xs=np.nonzero(inside[::2,::2])
            if len(xs)<6:
                continue
            rng = np.random.default_rng(SEED)
            pick = rng.choice(len(xs),min(128,len(xs)),replace=False)
            sites=np.column_stack([2*xs[pick]+.5,2*ys[pick]+.5])
            x=torch.from_numpy(chips(rgb,sites,np.ones(len(sites)))).cuda()
            with torch.inference_mode():
                prediction=model(x).cpu().numpy()
            incumbent=np.array(options[base]["H"])
            generated=direct_candidate(incumbent,sites,prediction)
            record=dict(case=case["id"],plane=cid,family=case["family"],split=split,cohort=cohort,
                        base=base,sites=len(sites),source_sha256=sha(path),offers_sha256=sha(offered_path),
                        chart_sha256=sha(chart_file),options={name:dict(atlas=o["score"],
                        loss=field_score(np.array(o["H"]),sites,prediction)) for name,o in options.items()},
                        generated=dict(H=generated.tolist(),loss=field_score(generated,sites,prediction)))
            records.append(record)
    save(out/"source.json.gz",dict(records=records,model=sha(weights),seconds=time.perf_counter()-began))
    return records


def choose(row,rule):
    base = row["base"]
    options=row["options"]
    scores={k:rule["atlas"]*v["atlas"]-v["loss"] for k,v in options.items()}
    best=max(scores,key=scores.get)
    return best if scores[best]>scores[base]+rule["margin"] else base


def option_metrics(bank,records,out):
    truth = scores(bank,records)
    def measure(rows,rule):
        decisions=[]
        for r in rows:
            ref=truth[r["case"],r["plane"]]
            selected=choose(r,rule)
            base=r["base"]
            decisions.append(dict(selected=selected,base=base,matched=ref[selected],base_matches=ref[base],
                                  oracle=max(ref.values()),delta=ref[selected]-ref[base]))
        return stats(decisions)
    dev=[r for r in records if r["split"]=="validation"]
    rules=[dict(atlas=a,margin=m) for a in (0,.25,1,3,10) for m in (.02,.05,.12)]
    # The incumbent is always available, including when validation favors abstention.
    rules.append(dict(atlas=0,margin=1e6))
    def ranking(rule):
        s=measure(dev,rule)
        return s["matches"],-s["changed"]
    selected=max(rules,key=ranking)
    fixed=dict(atlas=0,margin=.025)
    metrics={}
    for split in ("validation","test","transfer"):
        subset=[r for r in records if r["split"]==split]
        metrics[split]={name:measure(subset,rule) for name,rule in (("tuned",selected),("field",fixed))}
    save(out/"options.json",dict(tuned=selected,field=fixed,metrics=metrics))
    print(metrics,flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("bank",type=Path)
    p.add_argument("out",type=Path)
    a=p.parse_args()
    cv2.setNumThreads(1)
    rows=make_predictions(a.bank,a.out/"ruler.pt",a.out)
    option_metrics(a.bank,rows,a.out)
