"""Test a frozen, confidence-gated half-cell phase correction on the production chart packets."""
import argparse
import gzip
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read
from benchmark.mask_blocks import decoded_pack
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import border_filter, native_mask
from benchmark.floating_selective_replay import assemble_arm
from benchmark.texture_grid_support import empirical_cells
from benchmark.typed_structures import pooled_scores
from engine.floating_appearance_grid import _fit_chart
from engine.floating_sky import sky_support


def source_file(bank, cohort, case):
    from benchmark.floating_seam_options import handoff
    return handoff(bank, cohort, case["id"])


def propose(bank, out, weights, scan, front_noon):
    import torch
    from benchmark.floating_learned_seams import SeamNet, cases, digest, write_json
    from benchmark.floating_seam_options import image_evidence, scan_phase

    model = SeamNet()
    model.load_state_dict(torch.load(weights, weights_only=True))
    model.eval()
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model.to(device)
    changes = []
    for cohort, split, case, _ in cases(bank):
        if front_noon:
            if cohort != "noon":
                continue
        else:
            if split=="train":
                continue
            if scan and (split,cohort) not in (("test","noon"),("transfer","new-layouts")):
                continue
        folder = bank/("guard-"+cohort)/"appearance/original"/case["id"]
        route = folder/"charts.json"
        assert digest(route) == read(folder/"case.json")["charts_sha256"]
        packet = read(route)
        source = source_file(bank,cohort,case)
        assert digest(source) == packet["surfaces_sha256"]
        planes = {p["id"]:p for p in read(source)["planes"]}
        path = Path(case["variants"]["original"]["image"])
        assert digest(path) == case["rgb_sha256"] == packet["source_sha256"]
        rgb = np.array(Image.open(path).convert("RGB"))
        sky = sky_support(Image.fromarray(rgb))
        actions = []
        for chart in packet["charts"]:
            if chart["method"] not in ("independent-texture-fold","local-texture-anchors"):
                continue
            key=chart["id"]
            mask = native_mask(planes[key], rgb.shape[1::-1]) & ~sky
            if scan:
                cues,shifts=scan_phase(model,device,rgb,mask,chart)
                actions.append(dict(chart=key,cues=cues,shifts=shifts))
                continue
            cues = image_evidence(model, device, rgb, mask.astype(np.uint8),
                                  [dict(name="current",H=chart["H"])]).get("current",{})
            shifts={"network":[0.,0.], "gradient":[0.,0.]}
            for index,(axis,count) in enumerate(cues.get("axis_pairs",[])):
                if count >= 8:
                    # Frozen before reading production phase replay reference scores.
                    for method, threshold in [("network", .2), ("gradient", .03)]:
                        if cues[method][index] < -threshold:
                            shifts[method][axis]=.5
            actions.append(dict(chart=key, cues=cues, shifts=shifts))
        changes.append(dict(case=case["id"], cohort=cohort, split=split, family=case["family"],
                            chart_sha256=digest(route), source_sha256=case["rgb_sha256"],
                            handoff=str(source), handoff_sha256=digest(source), model_sha256=digest(weights), actions=actions))
    write_json(out/"phase-choices.json",changes)


def prior_scores(archive, verification):
    scores={}
    for group in read(archive)["exports"].values():
        for case in group["cases"]:
            for s in [case["baseline"]] + [trial["score"] for trial in case["trials"].values()]:
                scores[case["id"], s["pack_sha256"]]=s
    return {r["id"]:scores[r["id"],r["pack_sha256"]] for r in read(verification)["frozen"]}


def rebuild(args):
    bank, out, row, case, prior = args
    cv2.setNumThreads(1)
    methods = ["gradient", "network"]
    changes = {m: {a["chart"]: a["shifts"][m] for a in row["actions"] if any(a["shifts"][m])}
               for m in methods}
    result = dict(case=row["case"], cohort=row["cohort"], split=row["split"], family=row["family"],
                  changes=changes, baseline=prior, candidate={}, noop={}, paired={}, trace={})
    assert prior["source_sha256"] == row["source_sha256"]
    if not any(changes.values()):
        result["candidate"] = {m:prior for m in methods}
        return result
    case_root=out/"phase-packs"/row["case"]
    case_root.mkdir(exist_ok=True,parents=True)
    packet = read(bank/("guard-"+row["cohort"])/"appearance/original"/row["case"]/"charts.json")
    rgb = np.asarray(Image.open(case["variants"]["original"]["image"]).convert("RGB"))
    planes = read(Path(row["handoff"]))["planes"]
    plane_map = {p["id"]:p for p in planes}
    sky = sky_support(Image.fromarray(rgb))
    with TemporaryDirectory(dir=case_root) as scratch:
        raw=Path(scratch)/"baseline"
        assembly=assemble_arm(packet,planes,rgb,{},2.5,raw,save_trace=True,appearance_join=True,
                              coplanar_placement=True,projected_material=True)
        base, aligned=score_export(case,raw/"reconstruction.zip",assembly)
        originally_selected=set(assembly["selected"])
        original_assembly = assembly
        result["selected_before"] = sorted(originally_selected)
        result["selected_after"] = {}
        routes = [
            bank/("guard-"+row["cohort"])/"appearance/original"/row["case"]/"reconstruction.zip",
            bank.parent.parent/"floating-appearance-grid-promotion/anchored-replay-integrity"/row["cohort"]/row["case"]/"reconstruction.zip",
            *(bank.parent.parent/"floating-grid-depth-next-round/atlas").glob("*/projected-consensus/"+row["case"]+"/reconstruction.zip"),
        ]
        frozen = next(p for p in routes if p.is_file() and digest(p)==prior["pack_sha256"])
        if (decoded_pack(raw/"reconstruction.zip") != decoded_pack(frozen)
                or any(base[k] != v for k,v in prior.items() if k != "pack_sha256")):
            raise ValueError(f"Production packet failed to reproduce the published placements and IDs on {row['case']}")
        for method in methods:
            changed=changes[method]
            if not changed:
                result["candidate"][method]=prior
                continue
            after=[]
            trace=result["trace"][method]={}
            for chart in packet["charts"]:
                cid=chart["id"]
                if cid not in changed:
                    after.append(chart)
                    continue
                plane=plane_map[cid]
                mask=native_mask(plane,rgb.shape[1::-1]) & ~sky
                phases={}
                for name,shift in [("noop",[0,0]),("candidate",changed[cid])]:
                    if isinstance(shift, dict):
                        H=np.asarray(shift["H"], dtype=np.float64)
                    else:
                        H=np.asarray(chart["H"])@np.float64([[1,0,shift[0]],[0,1,shift[1]],[0,0,1]])
                    sampled=_fit_chart(plane,chart,dict(H=H),chart["method"],mask,rgb)
                    sampled=border_filter([sampled],sky)[0][0]
                    cells=empirical_cells(sampled,rgb)
                    phases[name]=dict(sampled,cells=[c for c in sampled["cells"] if (c["u"],c["v"]) in cells])
                coords=lambda c: {(v["u"],v["v"],v["block_id"]) for v in c["cells"]}
                if coords(phases["noop"])!=coords(chart):
                    raise ValueError(f"No-op resampling changed {row['case']} {cid}")
                result["noop"][cid]=len(chart["cells"])
                candidate_cells = len(phases["candidate"]["cells"])
                minimum = len(chart["cells"]) if row.get("preserve_cell_count") else 1
                apply = candidate_cells >= max(1,minimum)
                trace[cid]=dict(original=len(chart["cells"]), shifted=candidate_cells,
                                selected_before=cid in originally_selected, applied=apply)
                if method in row.get("footprint_guard", []):
                    from benchmark.floating_wide_grid_guard import supported_cells
                    support = supported_cells(chart, phases["candidate"])
                    apply = apply and support["preserved"] == support["original"]
                    trace[cid].update(footprints=support, applied=apply)
                after.append(phases["candidate"] if apply else chart)
            arm=case_root/method
            with TemporaryDirectory(dir=case_root) as tmp:
                actual=Path(tmp)/"export"
                assembly=assemble_arm(dict(packet,charts=after),planes,rgb,{},2.5,actual,save_trace=True,
                                      appearance_join=True,coplanar_placement=True,projected_material=True)
                if method in row.get("footprint_guard", []) or method in row.get("neighbor_guard", []):
                    from benchmark.floating_wide_grid_guard import stable_assembly
                    modified = {cid for cid, item in trace.items() if item["applied"]}
                    report = stable_assembly(original_assembly, assembly, originally_selected-modified)
                    if method in row.get("neighbor_guard", []):
                        # Reranking may replace the detailed edges on the same selected wall.
                        report = {k:v for k,v in report.items() if k!="joins_retained"}
                    result.setdefault("assembly_guard", {})[method] = report
                    if not all(report.values()):
                        (actual/"reconstruction.zip").write_bytes((raw/"reconstruction.zip").read_bytes())
                        assembly = original_assembly
                score, candidate=score_export(case,actual/"reconstruction.zip",assembly)
                result["selected_after"][method] = sorted(assembly["selected"])
                for cid,item in trace.items():
                    item["selected_after"]=cid in assembly["selected"]
                result["paired"].setdefault(method,{})["same_decoded_pack"]=decoded_pack(raw/"reconstruction.zip")==decoded_pack(actual/"reconstruction.zip")
                arm.mkdir(exist_ok=True)
                (arm/"reconstruction.zip").write_bytes((actual/"reconstruction.zip").read_bytes())
            from benchmark.expanded_scores import load_reference
            ref=load_reference(case)
            added=candidate.keys()-aligned.keys()
            removed=aligned.keys()-candidate.keys()
            result["paired"][method].update(gained=len(added & ref.truth.keys()),lost=len(removed & ref.truth.keys()),
                                            extras_added=len(added-ref.truth.keys()),extras_removed=len(removed-ref.truth.keys()))
            result["candidate"][method]=score
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("bank",type=Path)
    p.add_argument("out",type=Path)
    p.add_argument("--reference-archive",type=Path,required=True)
    p.add_argument("--workers",type=int,default=3)
    p.add_argument("--model",type=Path,help="Override weights for a frozen comparative arm.")
    p.add_argument("--scan",action="store_true",help="Scan eight phases on the two single-view held-out panels.")
    p.add_argument("--front-noon",action="store_true",help="Run the standard 100-image noon scorecard, including trained families.")
    p.add_argument("--reuse-proposals",action="store_true")
    a=p.parse_args()
    a.out.mkdir(exist_ok=True,parents=True)
    if not a.reuse_proposals:
        propose(a.bank,a.out,a.model or a.out/"seam-net.pt",a.scan,a.front_noon)
    from benchmark.floating_learned_seams import cases, write_json
    entries={c["id"]:c for _,_,c,_ in cases(a.bank)}
    prior=prior_scores(a.reference_archive,Path(__file__).parent/"reviews/floating-projected-atlas-materials/verification.json.gz")
    rows=read(a.out/"phase-choices.json")
    print("Changed", {m:sum(any(any(c["shifts"][m]) for c in r["actions"]) for r in rows)
                      for m in ["gradient","network"]}, flush=True)
    jobs=[(a.bank,a.out,r,entries[r["case"]],prior[r["case"]]) for r in rows]
    with ProcessPoolExecutor(a.workers) as pool:
        measured=list(pool.map(rebuild,jobs))
    with gzip.open(a.out/"phase-replay.json.gz","wt",encoding="utf8") as f:
        json.dump(measured,f)
    totals={}
    for group in sorted({r["split"] for r in rows}|{r["cohort"] for r in rows}|{"test/noon"}):
        subset=[r for r in measured if group in (r["cohort"],r["split"],r["split"]+"/"+r["cohort"])]
        summary={}
        for method in ["baseline","gradient","network"]:
            scores=[r["baseline"] if method=="baseline" else r["candidate"][method] for r in subset]
            summary[method]={k:pooled_scores([s[k] for s in scores]) for k in ("geometry","scores")}
            if method != "baseline":
                summary[method]["changed_frames"]=sum(bool(r["changes"][method]) for r in subset)
                summary[method]["changed_charts"]=sum(len(r["changes"][method]) for r in subset)
                summary[method]["paired"]={k:sum(r["paired"].get(method,{}).get(k,0) for r in subset)
                                           for k in ("gained","lost","extras_added","extras_removed")}
        totals[group]=dict(cases=len(subset), **summary)
    write_json(a.out/"phase-metrics.json",totals)
    for label in ("test","transfer","noon"):
        if label in totals:
            print(label,totals[label]["network"]["geometry"])


if __name__=="__main__":
    main()
