"""Refit wall-chart directions from locally corroborated structural segments and verify the ruler on RGB."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from itertools import repeat
from pathlib import Path
import gzip
import json

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read
from benchmark.expanded_wall_rulers import jacobian, resample
from benchmark.floating_package_rechecks import native_mask, border_filter
from benchmark.full_block_lattice import verify_sprite
from engine.geometry import project, UNIT
from engine.floating_sky import sky_support


def fit_rim(chart, mask, segments):
    h = np.array(chart["H"])
    uv = np.array([[c["u"], c["v"]] for c in chart["cells"]])
    anchor = uv[np.linalg.norm(uv - np.median(uv, axis=0), axis=1).argmin()] + .5
    origin = project(h, anchor)
    derivative = jacobian(h, anchor)
    delta = segments[:, 1] - segments[:, 0]
    length = np.linalg.norm(delta, axis=1)
    mid = segments.mean(1)
    # Sample along each finite segment to avoid treating a long line through a
    # nearby wall as local based on one endpoint.
    points = segments[:, :1] + np.linspace(.1, .9, 9)[None, :, None] * delta[:, None, :]
    xy = points.astype(int).clip(0, np.array(mask.shape[::-1]) - 1)
    binary = mask.astype("B")
    near = cv2.dilate(binary, np.ones((17,17), "B"))
    inner = cv2.erode(binary, np.ones((17,17), "B"))
    on = near[xy[:,:,1], xy[:,:,0]].mean(1)
    rim = (near - inner)[xy[:,:,1], xy[:,:,0]].mean(1)
    local = (on >= .55) & (rim >= .22) & (length >= max(16, np.sqrt(mask.sum()) * .08))
    columns, supports = [], []
    scale = float(max(mask.shape))
    for axis in range(2):
        vp = h[:, axis]
        ray = vp[:2] - mid * vp[2]
        cos = abs((ray * delta).sum(1)) / np.maximum(1e-10, np.linalg.norm(ray, axis=1) * length)
        keep = local & (cos >= np.cos(np.deg2rad(12)))
        if keep.sum() < 3:
            return None
        coords = (segments[keep] - origin) / scale
        hom = np.pad(coords, ((0,0), (0,0), (0,1)), constant_values=1)
        equations = np.cross(hom[:,0], hom[:,1])
        equations /= np.linalg.norm(equations[:,:2], axis=1)[:,None]
        weight = length[keep].copy()
        for _ in range(3):
            _, _, vh = np.linalg.svd(equations * np.sqrt(weight[:,None]), full_matrices=False)
            p = vh[-1]
            rays = p[:2] - coords.mean(1) * p[2]
            residual = abs(equations @ p) / np.maximum(1e-8, np.linalg.norm(rays, axis=1))
            weight = length[keep] / np.maximum(1, residual / .025)**2
        if np.count_nonzero(residual < np.sin(np.deg2rad(3))) < 3:
            return None
        vp = np.r_[p[:2] * scale + origin * p[2], p[2]]
        direction = vp[:2] - origin * vp[2]
        sign = np.sign(direction @ derivative[:, axis])
        columns.append(vp * sign * np.linalg.norm(derivative[:,axis]) / np.linalg.norm(direction))
        supports.append(int(keep.sum()))
    local_h = np.column_stack([*columns, np.r_[origin, 1.]])
    shift = np.eye(3)
    shift[:2,2] = -anchor
    corrected = local_h @ shift
    # Reject grid horizons or unbounded scale change inside the current footprint.
    sites = uv[np.linspace(0, len(uv)-1, min(40, len(uv))).astype(int)] + .5
    target = project(h, sites)
    reprojected = project(corrected, sites)
    span = max(1, np.linalg.norm(np.ptp(target, axis=0)))
    if not np.isfinite(reprojected).all() or np.max(np.linalg.norm(target - reprojected, axis=1)) > .20 * span:
        return None
    return corrected, target, supports


def quality(h, sites, mask, rgb):
    # Fixed native site IDs for the candidate and incumbent.
    bins = np.floor(project(np.linalg.inv(h), sites))
    quads = project(h, bins[:,None,:] + UNIT)
    inner = .85 * quads + .15 * quads.mean(1)[:,None,:]
    valid = ((inner >= 0) & (inner < mask.shape[::-1])).all((1,2))
    sx,sy = inner.astype(int).clip(0,np.array(mask.shape[::-1])-1).transpose(2,0,1)
    valid &= mask[sy,sx].all(1)
    matches = [verify_sprite(rgb, q[[3,2,1,0]]) for q in quads[valid]]
    hits = [hit[2] for hit in matches if hit]
    return dict(hits=len(hits), score=float(np.square(hits).sum() / len(sites)))


def inputs(case, args):
    key = case["id"]
    src = Path(case["variants"]["original"]["image"])
    if digest(src) != case["rgb_sha256"]:
        raise ValueError(src)
    packet = read(args.fixture.parent / "original" / key / "charts.json")
    planes_path = args.runs / "front100-expanded-split-border-20261128/original" / key / "source-handoff/surfaces.json"
    if digest(planes_path) != packet["surfaces_sha256"] or packet["source_sha256"] != case["rgb_sha256"]:
        raise ValueError(planes_path)
    rgb = Image.open(src).convert("RGB")
    return packet, read(planes_path)["planes"], np.asarray(rgb), sky_support(rgb)


def propose(case, args):
    cv2.setNumThreads(1)
    key = case["id"]
    packet, planes, rgb, sky = inputs(case, args)
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    fields = dict(classical=cv2.createLineSegmentDetector(cv2.LSD_REFINE_STD).detect(gray)[0].reshape(-1,2,2))
    for method, folders in [("hawp", ("segments", "control-segments")), ("hawp768", ("highres",)),
                            ("native", ("native", "control-native"))]:
        file = next((p for folder in folders if (p := (args.local/folder/(key+".npz"))).is_file()), None)
        if file is None and method == "native":
            file = args.native / (key+".npz")
        with np.load(file) as data:
            fields[method] = data["xy"][data["score"] > .05] if method.startswith("hawp") else data["xy"]
    planes = {p["id"]:p for p in planes}
    choices = {}
    walls = sorted((c for c in packet["charts"] if c["id"] in planes and len(c["cells"]) >= 24
                    and not any(k in c for k in ("export_uv", "export_cells"))),
                   key=lambda c: -len(c["cells"]))[:3]
    for chart in walls:
        mask = native_mask(planes[chart["id"]], sky.shape[::-1]) & ~sky
        for method, field in fields.items():
            fit = fit_rim(chart, mask, field)
            if fit is None:
                continue
            h, sites, supports = fit
            base = quality(np.array(chart["H"]),sites,mask,rgb)
            alt = quality(h,sites,mask,rgb)
            passed = alt["hits"] >= base["hits"]+4 and alt["score"] >= base["score"]+.035
            option = dict(id=chart["id"], H=h.tolist(), support=supports, incumbent=base, candidate=alt,
                          delta=alt["score"] - base["score"], passed=passed)
            choices.setdefault(method, []).append(option)
    dest = args.out/key
    dest.mkdir(parents=True, exist_ok=True)
    (dest/"proposals.json").write_text(json.dumps(choices))
    print(key, {m:sum(c["passed"] for c in opts) for m,opts in choices.items()}, flush=True)


def replay(job, args):
    from benchmark.floating_selective_replay import assemble_arm
    from benchmark.floating_expanded_run import score_export
    from benchmark.expanded_scores import load_reference
    from benchmark.mask_blocks import decoded_pack
    cv2.setNumThreads(1)
    case, proposals, expected = job
    key = case["id"]
    packet, planes, rgb, sky = inputs(case,args)
    dest = args.out/key
    # All geometry and source-only choices are frozen before opening labels.
    cases = {"baseline":packet}
    witnesses = {}
    recipes = dict(proposals)
    for method, option in proposals.items():
        chart = next(c for c in packet["charts"] if c["id"] == option["id"])
        recipes["identity-"+method] = dict(option,H=chart["H"])
    for method, option in recipes.items():
        cid = option["id"]
        chart = next(c for c in packet["charts"] if c["id"]==cid)
        plane = next(p for p in planes if p["id"]==cid)
        mask = native_mask(plane, sky.shape[::-1]) & ~sky
        h = np.asarray(option["H"])
        replacement = resample(chart, h, mask, rgb, np.column_stack(np.nonzero(mask)[::-1])+.5)
        # Constrain updated read to the incumbent's observed native footprints.
        uv = np.array([[c["u"]+.5,c["v"]+.5] for c in replacement["cells"]]).reshape(-1,2)
        source_bins = np.floor(project(np.linalg.inv(np.asarray(chart["H"])) @ h, uv)).astype(int)
        existing = {(c["u"],c["v"]) for c in chart["cells"]}
        replacement["cells"] = [c for c,b in zip(replacement["cells"],source_bins) if tuple(b) in existing]
        replacement = border_filter([replacement], sky)[0][0]
        witnesses[method] = {"baseline":chart, method:replacement}
        cases[method] = dict(packet,charts=[replacement if c["id"]==cid else c for c in packet["charts"]])
    with gzip.open(dest/"chart-witnesses.json.gz","wt") as stream:
        json.dump(witnesses,stream)
    ref = load_reference(case)
    scores = {}
    for arm, fitted in cases.items():
        path = dest/arm
        if path.exists():
            assembly = read(path/"assembly.json")
        else:
            assembly = assemble_arm(fitted,planes,rgb,{},2.5,path,save_trace=True,appearance_join=True,
                                    coplanar_placement=True,projected_material=True)
        score, _ = score_export(case, path/"reconstruction.zip",assembly,reference=ref)
        if arm == "baseline":
            atlas = args.runs / "floating-grid-depth-next-round/atlas"
            guard = args.native.parents[3] / "floating-independent-depth-full-guard/runs/idguard-final/noon"
            archived = [atlas / cohort / "projected-consensus" / key / "reconstruction.zip"
                        for cohort in ("combined-noon", "fixed-noon")]
            archived.extend([guard / key / "coplanar-anchor-budget/reconstruction.zip",
                             args.runs / "floating-appearance-grid-promotion/anchored-replay-integrity/noon" /
                             key / "reconstruction.zip", args.fixture.parent / "original" / key / "reconstruction.zip"])
            target = next((p for p in archived if p.is_file() and digest(p) == expected), None)
            if target is None or decoded_pack(target) != decoded_pack(path/"reconstruction.zip"):
                raise ValueError("Integration no-op differs from archived coordinates/IDs: "+key)
        scores[arm] = {k:score[k] for k in ("geometry","scores","pack_sha256","translation")}
    (dest/"placement.json").write_text(json.dumps(scores))
    print(key, {k:v["geometry"]["strict"]["correct"] for k,v in scores.items()}, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("propose","replay"))
    for arg in ("fixture","runs","local","native","out"):
        parser.add_argument(arg, type=Path)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    cohort = read(args.fixture)["cases"]
    args.out.mkdir(parents=True,exist_ok=True)
    with ProcessPoolExecutor(args.workers) as pool:
        if args.stage == "propose":
            list(pool.map(propose,cohort,repeat(args)))
        else:
            with gzip.open("benchmark/reviews/floating-projected-atlas-materials/verification.json.gz","rt") as f:
                frozen = {r["id"]:r["pack_sha256"] for r in json.load(f)["frozen"] if r["cohort"]=="noon"}
            jobs = []
            for c in cohort:
                options = read(args.out/c["id"]/"proposals.json")
                chosen = {m:max(rows,key=lambda r:r["delta"]) for m,opts in options.items()
                          if (rows := [r for r in opts if r["passed"]])}
                if chosen:
                    jobs.append((c,chosen,frozen[c["id"]]))
            list(pool.map(replay,jobs,repeat(args)))


if __name__ == "__main__":
    main()
