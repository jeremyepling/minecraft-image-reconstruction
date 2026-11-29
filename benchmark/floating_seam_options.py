"""Score the frozen source-only wall-grid offers with learned image seam evidence."""
import argparse
import json
import time
from pathlib import Path

import cv2
import numpy as np
import torch
from PIL import Image
from engine.floating_sky import sky_support
from engine.surface_perimeter import _native_alpha

from benchmark.floating_learned_seams import (
    SEED, SIZE, STRIP, SeamNet, cases, digest, gradient, predicted, project, read_strip, write_json)


def option_patches(rgb, mask, anchors, H):
    """Sample supported internal edges in both directions using only an offered homography."""
    inverse = np.linalg.inv(H)
    uv = project(inverse, anchors.reshape(-1, 1, 2)).reshape(-1, 2)
    cells = np.unique(np.floor(uv).astype(int), axis=0)
    rng = np.random.default_rng(SEED)
    rng.shuffle(cells)
    cells = cells[:80]
    patches = []
    for transposed in (False, True):
        accepted = []
        for x, y in cells:
            pair = []
            for shift in (0, .5):
                strip = STRIP + np.float32([shift, 0])
                if transposed:
                    strip = strip[:, :, ::-1]
                xy = project(H, strip + np.float32([x, y]))
                ix, iy = np.floor(xy[::4, ::4]).astype(int).transpose(2, 0, 1)
                if (ix.min() < 0 or iy.min() < 0 or ix.max() >= mask.shape[1] or iy.max() >= mask.shape[0]
                        or mask[iy, ix].mean() < .97):
                    break
                pair.append(read_strip(rgb, xy))
            if len(pair) == 2:
                accepted.extend(pair)
            if len(accepted) == 24:
                break
        patches.append(accepted)
    return patches


def scan_phase(model, device, rgb, mask, chart):
    """Compare all eight periodic phases at the same observed cell strips."""
    H = np.asarray(chart["H"])
    bins = np.asarray([(c["u"],c["v"]) for c in chart["cells"]])
    rng = np.random.default_rng(SEED)
    rng.shuffle(bins)
    phases = np.arange(-3,5)/8
    zero = 3
    shifts = {m:[0.,0.] for m in ("network","gradient")}
    trace = []
    for axis in range(2):
        accepted = []
        for cell in bins[:120]:
            site=[]
            for offset in phases:
                strip=STRIP+np.float32([offset,0])
                if axis==1:
                    strip=strip[...,::-1]
                xy=project(H,strip+cell)
                ix,iy=np.floor(xy[::4,::4]).astype(int).transpose(2,0,1)
                if (ix.min()<0 or iy.min()<0 or ix.max()>=mask.shape[1] or iy.max()>=mask.shape[0]
                        or mask[iy,ix].mean()<.97):
                    break
                site.append(read_strip(rgb,xy))
            if len(site)==len(phases):
                accepted.extend(site)
            if len(accepted)==16*len(phases):
                break
        if len(accepted)<8*len(phases):
            continue
        patches=np.asarray(accepted)
        net=predicted(model,patches,device)
        logits=1/(1+np.exp(-np.clip(net,-35,35)))
        for name,values,delta,margin in [("network",logits,.2,.08),("gradient",gradient(patches)/255,.03,.01)]:
            means=values.reshape(-1,len(phases)).mean(0)
            order=np.argsort(means)
            best=order[-1]
            if (means[best]-means[zero] > delta and means[best]-means[order[-2]] > margin):
                shifts[name][axis]=float(phases[best])
            trace.append(dict(method=name,axis=axis,pairs=len(accepted)//len(phases),means=means.tolist()))
    return trace,shifts


def image_evidence(model, device, rgb, mask, offers):
    ys, xs = np.nonzero(mask[::4, ::4])
    if not len(xs):
        return {}
    rng = np.random.default_rng(SEED)
    ii = rng.choice(len(xs), min(1600, len(xs)), replace=False)
    anchors = np.float32(np.stack([xs[ii]*4+.5, ys[ii]*4+.5], axis=-1))
    evidence, collected, ranges = {}, [], []
    for op in offers:
        pairsets = option_patches(rgb, mask, anchors, np.asarray(op["H"], np.float64))
        for direction, pairs in enumerate(pairsets):
            if len(pairs) < 6:
                continue
            start = len(collected)
            collected.extend(pairs)
            ranges.append((op["name"], direction, start, len(collected)))
    if not collected:
        return {}
    array = np.asarray(collected)
    logits = predicted(model, array, device)
    probabilities = 1 / (1 + np.exp(-np.clip(logits, -35, 35)))
    normalized_grad = gradient(array)/255
    for name, axis, start, end in ranges:
        record = evidence.setdefault(name, {})
        for method, values in [("network", probabilities), ("gradient", normalized_grad)]:
            pairs = values[start:end].reshape(-1, 2)
            record.setdefault(method, []).append(float(np.mean(pairs[:, 0]-pairs[:, 1])))
        record.setdefault("axis_pairs", []).append((axis, (end-start)//2))
    return evidence


def compute(bank, out, model_file):
    weights_hash = digest(model_file)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = SeamNet().to(device)
    model.load_state_dict(torch.load(model_file, map_location=device, weights_only=True))
    model.eval()
    records = []
    start = time.perf_counter()
    for cohort, split, case, _ in cases(bank):
        if split == "train":
            continue
        route = bank/cohort/"original"/case["id"]
        if digest(Path(case["variants"]["original"]["image"])) != case["rgb_sha256"]:
            raise ValueError(case["id"])
        packet = json.loads((route/"charts.json").read_bytes())
        offered = json.loads((route/"prediction-options.json").read_bytes())
        assert packet["source_sha256"] == offered["source_sha256"] == case["rgb_sha256"]
        selected = {p["id"]:p for p in packet["charts"]}
        image = cv2.cvtColor(cv2.imread(case["variants"]["original"]["image"]), cv2.COLOR_BGR2RGB)
        source = handoff(bank, cohort, case["id"])
        if digest(source) != offered["hand_sha256"]:
            raise ValueError(f"Plane inputs differ on {case['id']}")
        planes = {p["id"]: p for p in json.loads(source.read_bytes())["planes"]}
        sky = sky_support(Image.fromarray(image))
        for plane, rec in offered["planes"].items():
            base = rec["selected"] or "incumbent"
            options = {o["name"]:o for o in rec["options"]}
            if plane not in selected or base not in options or len(options) < 2:
                continue
            alpha, (x,y,right,bottom) = _native_alpha(planes[plane]["support"], image.shape[1::-1])
            mask = np.zeros(image.shape[:2], dtype=np.uint8)
            mask[y:bottom,x:right] = np.asarray(alpha) > 0
            mask[sky] = 0
            evidence = image_evidence(model, device, image, mask, rec["options"])
            records.append(dict(cohort=cohort, split=split, family=case["family"], case=case["id"], plane=plane,
                                base=base, options={name: dict(score=o["score"], evidence=evidence.get(name, {}))
                                                    for name,o in options.items()},
                                source_sha256=case["rgb_sha256"], offers_sha256=digest(route/"prediction-options.json"),
                                chart_sha256=digest(route/"charts.json")))
        if len(records) and len(records) % 10 == 0:
            print(case["id"], len(records), flush=True)
    write_json(out/"source-options.json", dict(records=records, seconds=time.perf_counter()-start, model=weights_hash))


def handoff(bank, cohort, case):
    runs = bank.parent.parent
    if cohort == "noon":
        base = runs/"front100-expanded-split-border-20261128"
    elif cohort in ("morning-full", "afternoon-full"):
        base = runs/"front100-lighting-material-round"/(cohort.split("-")[0]+"-baseline")
    else:
        base = bank.parent/"baseline"/cohort
    return base/"original"/case/"source-handoff"/"surfaces.json"


def scores(bank, records):
    result = {}
    for r in records:
        reference = bank/r["cohort"]/"original"/r["case"]/"option-overlap.json"
        entry = json.loads(reference.read_bytes())["planes"][r["plane"]]
        assert set(r["options"]) == {o["name"] for o in entry["options"]}
        result[r["case"],r["plane"]] = {o["name"]:o["native"]["distinct80"] for o in entry["options"]}
    return result


def choose(r, method, weight, margin):
    base = r["base"]
    opts = r["options"]
    def value(op):
        axis = op["evidence"].get(method, [])
        if len(axis) != 2:
            return None
        return op["score"] + weight * min(axis)
    prev = value(opts[base])
    if prev is None:
        return base
    eligible = [(v,n) for n,op in opts.items() if (v:=value(op)) is not None]
    best, name = max(eligible)
    return name if best > prev + margin else base


def stats(rows):
    return dict(walls=len(rows), changed=sum(r["selected"] != r["base"] for r in rows),
                wins=sum(r["delta"]>0 for r in rows), losses=sum(r["delta"]<0 for r in rows),
                gained=sum(max(0,r["delta"]) for r in rows), lost=sum(max(0,-r["delta"]) for r in rows),
                matches=sum(r["matched"] for r in rows), base_matches=sum(r["base_matches"] for r in rows),
                oracle=sum(r["oracle"] for r in rows))


def evaluate(bank, out):
    records = json.loads((out/"source-options.json").read_bytes())["records"]
    truth = scores(bank, records)
    def apply(rows, method, weight, margin):
        result=[]
        for r in rows:
            matches=truth[r["case"],r["plane"]]
            top=choose(r,method,weight,margin)
            base=r["base"]
            result.append(dict(case=r["case"],plane=r["plane"],cohort=r["cohort"],family=r["family"],
                               base=base,selected=top,matched=matches[top],base_matches=matches[base],
                               oracle=max(matches.values()),delta=matches[top]-matches[base]))
        return result
    # Only validation families select weight and margin. Ties favor fewer changed walls.
    dev=[r for r in records if r["split"]=="validation"]
    final, predictions = {}, {}
    for label,method,weights,margins in [
            ("network","network",[0,.1,.25,.5,1,2],[0,.02,.05,.1]),
            ("gradient","gradient",[0,1,3,10,30,100],[0,.02,.05,.1]),
            ("network_nonzero","network",[.1,.25,.5,1,2],[0,.02,.05,.1]),
            ("gradient_nonzero","gradient",[1,3,10,30,100],[0,.02,.05,.1]),
            ("network_alone","network",[1000000],[0]),
            ("gradient_alone","gradient",[1000000],[0])]:
        choices=[]
        for weight in weights:
            for margin in margins:
                m=stats(apply(dev,method,weight,margin))
                choices.append((m["matches"],-m["changed"],-weight,-margin))
        _,_,w,m=max(choices)
        w,m=-w,-m
        final[label]=dict(weight=w,margin=m)
        predictions[label]=[]
        for split in ["validation","test","transfer"]:
            rows=apply([r for r in records if r["split"]==split],method,w,m)
            final[label][split]=stats(rows)
            for cohort in sorted({r["cohort"] for r in rows}):
                final[label][f"{split}/{cohort}"]=stats([r for r in rows if r["cohort"]==cohort])
            predictions[label].extend(rows)
    write_json(out/"option-metrics.json",final)
    write_json(out/"decisions.json",predictions)
    print(json.dumps(final,indent=1))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bank",type=Path)
    parser.add_argument("out",type=Path)
    parser.add_argument("--evaluate-only",action="store_true")
    args=parser.parse_args()
    cv2.setNumThreads(1)
    torch.set_num_threads(2)
    if not args.evaluate_only:
        compute(args.bank,args.out,args.out/"seam-net.pt")
    evaluate(args.bank,args.out)


if __name__=="__main__":
    main()
