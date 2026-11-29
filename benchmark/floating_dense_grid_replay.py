"""Read eight source-only phases from dense native fields and decode the resulting Java packs."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import partial
from pathlib import Path
import time
from unittest.mock import patch

import cv2
import numpy as np
from PIL import Image
import torch

from benchmark.expanded_baseline import read, save
from benchmark.floating_dense_grid_data import fixtures, sha, SEED
from benchmark.floating_dense_grid_reader import GridReader, feed
from benchmark.floating_package_rechecks import native_mask
from benchmark.floating_seam_phase_replay import prior_scores, rebuild, source_file
from benchmark.floating_selective_replay import assemble_arm
from benchmark.typed_structures import pooled_scores
from engine.floating_sky import sky_support


PHASES = np.arange(-3, 5, dtype=np.float32) / 8
ZERO = 3


def native_fields(model, rgb):
    # Rows/columns start at even coordinates to preserve the pool alignment.
    padded = np.pad(rgb, ((20, 20), (20, 20), (0, 0)), mode="edge")
    h, w = rgb.shape[:2]
    result = np.empty((h,w,4), np.float32)
    with torch.inference_mode(), torch.autocast(device_type="cuda", dtype=torch.float16):
        for y in range(0, h, 384):
            for x in range(0, w, 384):
                hh, ww = min(h-y,384), min(w-x,384)
                tile = padded[y:y+hh+40, x:x+ww+40]
                if hh % 2 or ww % 2:
                    tile = np.pad(tile, ((0, hh%2), (0, ww%2), (0,0)), mode="edge")
                logits = model(feed(torch.from_numpy(tile[None]).cuda())).sigmoid()[0]
                result[y:y+hh,x:x+ww] = logits[:,20:20+hh,20:20+ww].permute(1,2,0).float().cpu().numpy()
    padded = np.pad(rgb.astype(np.float32), ((1,1),(1,1),(0,0)), mode="edge")
    horizontal = abs(padded[2:,1:-1]-padded[:-2,1:-1]).mean(2)/255
    vertical = abs(padded[1:-1,2:]-padded[1:-1,:-2]).mean(2)/255
    return result, np.stack([horizontal,vertical], axis=-1)


def propose_chart(chart, mask, reader, gradient):
    cells = np.array([(c["u"],c["v"]) for c in chart["cells"]], np.float32)
    shifts = {m:[0.,0.] for m in ("network","gradient")}
    traces = []
    if not len(cells):
        return traces, shifts
    np.random.default_rng(SEED).shuffle(cells)
    H = np.asarray(chart["H"], np.float64)
    for axis in range(2):
        sites = cells[:96,None,None,:] + np.zeros((1,len(PHASES),12,2), np.float32)
        sites[...,axis] += PHASES[None,:,None]
        sites[...,1-axis] += np.linspace(.12,.88,12)[None,None,:]
        xy = cv2.perspectiveTransform(sites.reshape(-1,1,2), H).reshape(sites.shape) - .5
        # Choose the screen-oriented head corresponding to the proposed tangent.
        tangent = xy[:,ZERO,-1] - xy[:,ZERO,0]
        head = (abs(tangent[:,1]) > abs(tangent[:,0])).astype(int)
        ix, iy = np.rint(xy).astype(int).transpose(3,0,1,2)
        interior = (ix >= 0) & (iy >= 0) & (ix < mask.shape[1]) & (iy < mask.shape[0])
        ix = np.clip(ix, 0, mask.shape[1]-1)
        iy = np.clip(iy, 0, mask.shape[0]-1)
        keep = (interior & mask[iy,ix]).all((1,2))
        for name, field, gain, margin in (("network",reader,.10,.025), ("gradient",gradient,.03,.01)):
            eligible = keep.copy()
            if name == "network":
                eligible &= (reader[iy,ix,3] > .6).mean((1,2)) >= .8
            count = int(eligible.sum())
            if count < 8:
                continue
            scores = field[iy,ix,head[:,None,None]][eligible].mean(axis=(0,2))
            order = np.argsort(scores)
            best = order[-1]
            if scores[best]-scores[ZERO] > gain and scores[best]-scores[order[-2]] > margin:
                shifts[name][axis] = float(PHASES[best])
            traces.append(dict(axis=axis,method=name,sites=count,scores=scores.tolist()))
    return traces, shifts


def propose(bank, model_path, selected):
    model = GridReader().cuda()
    model.load_state_dict(torch.load(model_path,weights_only=True))
    model.eval()
    rows = []
    for cohort, split, case in selected:
        folder = bank/("guard-"+cohort)/"appearance/original"/case["id"]
        route = folder/"charts.json"
        packet = read(route)
        assert sha(route) == read(folder/"case.json")["charts_sha256"]
        source = source_file(bank,cohort,case)
        rgb_path = Path(case["variants"]["original"]["image"])
        assert sha(source) == packet["surfaces_sha256"]
        assert sha(rgb_path) == case["rgb_sha256"] == packet["source_sha256"]
        eligible = [chart for chart in packet["charts"] if chart["method"] in
                    ("independent-texture-fold","local-texture-anchors")]
        actions = []
        if eligible:
            rgb = np.array(Image.open(rgb_path).convert("RGB"))
            fields = native_fields(model,rgb)
            sky = sky_support(Image.fromarray(rgb))
            planes = {p["id"]:p for p in read(source)["planes"]}
            for chart in eligible:
                mask = native_mask(planes[chart["id"]], rgb.shape[1::-1]) & ~sky
                trace, shifts = propose_chart(chart,mask,*fields)
                actions.append(dict(chart=chart["id"], cues=trace, shifts=shifts))
        rows.append(dict(case=case["id"],cohort=cohort,split=split,family=case["family"],
                         chart_sha256=sha(route),source_sha256=case["rgb_sha256"],handoff=str(source),
                         handoff_sha256=sha(source),model_sha256=sha(model_path),actions=actions))
    return rows


def current_rebuild(job):
    # The frozen historical scorer and native resampler are shared with the strip experiment.
    with patch("benchmark.floating_seam_phase_replay.assemble_arm", partial(assemble_arm,selected_orientation=True)):
        return rebuild(job)


def offer_proposals(bank, selected, options, pure):
    from benchmark.floating_seam_options import choose

    tuned = read(options/"option-metrics.json")
    observations = {}
    for rec in read(options/"source-options.json")["records"]:
        observations.setdefault(rec["case"], []).append(rec)
    result = []
    for cohort,split,case in selected:
        route = bank/("guard-"+cohort)/"appearance/original"/case["id"]/"charts.json"
        packet = read(route)
        assert sha(route) == read(route.parent/"case.json")["charts_sha256"]
        source = source_file(bank,cohort,case)
        assert sha(source) == packet["surfaces_sha256"] and packet["source_sha256"] == case["rgb_sha256"]
        offered_path = bank/cohort/"original"/case["id"]/"prediction-options.json"
        offered = read(offered_path)
        charts = {c["id"]:c for c in packet["charts"]}
        actions = []
        for rec in observations.get(case["id"], []):
            assert rec["offers_sha256"] == sha(offered_path)
            cid = rec["plane"]
            if cid not in charts or charts[cid]["method"] not in ("independent-texture-fold","local-texture-anchors"):
                continue
            eligible = {o["name"]:o for o in offered["planes"][cid]["options"]}
            H = np.asarray(charts[cid]["H"])
            incumbent = np.asarray(eligible[rec["base"]]["H"])
            if not np.allclose(H/H[2,2],incumbent/incumbent[2,2],rtol=1e-6,atol=1e-5):
                continue
            shifts = {}
            for method in ("network","gradient"):
                rule = tuned[method+"_alone" if pure else method]
                pick = choose(rec,method,rule["weight"],rule["margin"])
                shifts[method] = ([0,0] if pick == rec["base"] else dict(name=pick,H=eligible[pick]["H"]))
            actions.append(dict(chart=cid,shifts=shifts))
        result.append(dict(case=case["id"],cohort=cohort,split=split,family=case["family"],actions=actions,
                           source_sha256=case["rgb_sha256"],chart_sha256=sha(route),handoff=str(source),
                           handoff_sha256=sha(source)))
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bank", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("weights", type=Path)
    p.add_argument("archive", type=Path)
    p.add_argument("--all-noon", action="store_true")
    p.add_argument("--heldout-panels",action="store_true",help="Use all validation, test-lighting and transfer views.")
    p.add_argument("--cases",nargs="+",help="Recheck specific saved comparisons.")
    p.add_argument("--options",type=Path,help="Replay the validation-selected full-grid offer rules.")
    p.add_argument("--pure",action="store_true",help="Use the field-dominated option ranking.")
    p.add_argument("--preserve-cell-count",action="store_true",
                   help="Keep the existing chart if fewer observed cells survive candidate resampling.")
    p.add_argument("--workers",type=int,default=4)
    a = p.parse_args()
    a.out.mkdir(exist_ok=True, parents=True)
    cv2.setNumThreads(1)
    if a.cases:
        selected = [(g,s,c) for g,s,c,_ in fixtures(a.bank) if c["id"] in a.cases]
        if {c["id"] for _,_,c in selected} != set(a.cases):
            raise ValueError("Requested case is outside the available family manifests")
    elif a.heldout_panels:
        selected = [(g,s,c) for g,s,c,_ in fixtures(a.bank) if s != "train"]
    else:
        selected = [(g,s,c) for g,s,c,_ in fixtures(a.bank)
                    if (g == "noon" and (a.all_noon or s == "test")) or g == "new-layouts"]
    entries = {c["id"]:c for _,_,c in selected}
    began = time.perf_counter()
    rows = offer_proposals(a.bank,selected,a.options,a.pure) if a.options else propose(a.bank,a.weights,selected)
    if a.preserve_cell_count:
        for row in rows:
            row["preserve_cell_count"] = True
    inference = time.perf_counter()-began
    save(a.out/"choices.json.gz",rows)
    print("proposed",len(rows),"views",inference,"seconds",flush=True)
    archive_root = Path(__file__).parent/"reviews"
    baselines = prior_scores(a.archive,archive_root/"floating-projected-atlas-materials/verification.json.gz")
    updated = read(archive_root/"floating-selected-wall-orientation/verification.json.gz")
    for cohort in updated["full_guard"].values():
        for changed in cohort["changed"]:
            key = changed["id"]
            if key in entries:
                original = baselines[key]
                assert original["geometry"] == changed["baseline"]["geometry"]
                baselines[key] = dict(changed["score"],pack_sha256=original["pack_sha256"])
    jobs = [(a.bank,a.out,r,entries[r["case"]],baselines[r["case"]]) for r in rows]
    with ProcessPoolExecutor(a.workers) as pool:
        result = list(pool.map(current_rebuild,jobs))
    save(a.out/"decoded.json.gz",result)
    metrics = {}
    groups = {label for r in result for label in (r["cohort"],r["split"],r["split"]+"/"+r["cohort"])}
    for group in sorted(groups):
        subset = [r for r in result if group in (r["cohort"],r["split"],r["split"]+"/"+r["cohort"])]
        values = {}
        for method in ("baseline","gradient","network"):
            scores = [r["baseline"] if method == "baseline" else r["candidate"][method] for r in subset]
            values[method] = {k:pooled_scores([s[k] for s in scores]) for k in ("geometry","scores")}
            if method != "baseline":
                values[method]["changed_charts"] = sum(len(r["changes"][method]) for r in subset)
                values[method]["changed_frames"] = sum(bool(r["changes"][method]) for r in subset)
                values[method]["pack_changes"] = sum(not r["paired"].get(method,{}).get("same_decoded_pack",True) for r in subset)
        metrics[group] = dict(cases=len(subset), **values)
    save(a.out/"metrics.json",dict(inference_seconds=inference,total_seconds=time.perf_counter()-began,cohorts=metrics))
    for key, totals in metrics.items():
        print(key,totals["network"]["geometry"]["strict"], flush=True)


if __name__ == "__main__":
    main()
