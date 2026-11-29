"""Learn a visible-cell pruning rule from saved Appearance Grid photos."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference
from benchmark.floating_dense_grid_data import fixtures
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import native_mask
from benchmark.floating_seam_phase_replay import prior_scores, source_file
from benchmark.floating_selective_replay import assemble_arm
from benchmark.front100_grid_match_provenance import face_overlap, owner_counts
from benchmark.mask_blocks import decoded_pack
from benchmark.typed_structures import pooled_scores
from engine.geometry import UNIT, project


def load_input(bank, group, entry):
    packet_file = bank / ("guard-" + group) / "appearance/original" / entry["id"] / "charts.json"
    packet = read(packet_file)
    image = Path(entry["variants"]["original"]["image"])
    source = source_file(bank, group, entry)
    assert digest(image) == packet["source_sha256"] == entry["rgb_sha256"]
    assert digest(source) == packet["surfaces_sha256"]
    assert digest(packet_file) == read(packet_file.parent / "case.json")["charts_sha256"]
    return packet, read(source)["planes"], np.asarray(Image.open(image).convert("RGB"))


def sample(array, homography, sites):
    height, width = array.shape[:2]
    position = np.floor(project(homography, sites)).astype(int)
    x = position[..., 0].clip(0, width - 1)
    y = position[..., 1].clip(0, height - 1)
    return array[y, x]


def features(chart, plane, rgb):
    cells = chart["cells"]
    homography = np.asarray(chart["H"], dtype=float)
    source = np.asarray([(c["u"], c["v"]) for c in cells])
    quads = project(homography, source[:, None] + UNIT)
    edges = np.linalg.norm(quads - np.roll(quads, 1, axis=1), axis=2)
    uv = source[:, None] + np.array([(u, v) for u in (.16, .5, .84) for v in (.16, .5, .84)])
    pixels = sample(rgb, homography, uv).astype(np.float32) / 255
    interior = sample(native_mask(plane, rgb.shape[1::-1]), homography, uv).mean(1) if plane else np.full(len(cells), -1.)
    tangents = (.22, .50, .78)
    def border(previous, next_):
        a = sample(rgb, homography, source[:, None] + np.asarray(previous)).astype(float)
        b = sample(rgb, homography, source[:, None] + np.asarray(next_)).astype(float)
        return np.abs(a - b).mean((1, 2))/255
    seams_u = border([(-.08, y) for y in tangents], [(.08, y) for y in tangents])
    seams_v = border([(x, -.08) for x in tangents], [(x, .08) for x in tangents])
    center_u = border([(.42, y) for y in tangents], [(.58, y) for y in tangents])
    center_v = border([(x, .42) for x in tangents], [(x, .58) for x in tangents])
    values = np.column_stack((
        [c.get("confidence",0) for c in cells], [c.get("mask_coverage",-1) for c in cells],
        [bool(c.get("fallback")) for c in cells], interior,
        np.log1p(edges[:, ::2].mean(1)), np.log1p(edges[:, 1::2].mean(1)),
        pixels.std(1).mean(1), seams_u, seams_v, center_u, center_v,
        np.full(len(cells), chart.get("confidence",0)), np.full(len(cells), np.log1p(len(cells)))))
    return values, quads


def cache_case(job):
    bank, out, group, split, entry = job
    cv2.setNumThreads(1)
    path = out / (entry["id"] + ".npz")
    packet, planes, rgb = load_input(bank, group, entry)
    plane_map = {p["id"]: p for p in planes}
    frame = Path(entry["frame"])
    assert all(digest(frame / f) == h for f,h in entry["reference_sha256"].items())
    labels = read(frame / "labels.json")
    ids = {f["id"]: f for f in labels["faces"] if not f["normal_world"][1]}
    with np.load(frame / "labels.npz") as array:
        owners = array["face_id"]
    x, y, indices = [], [], []
    for i, chart in enumerate(packet["charts"]):
        normal = chart.get("normal_camera")
        if not chart["cells"] or normal is None or abs(normal[1]) >= .67:
            continue
        values, quads = features(chart, plane_map.get(chart["id"]), rgb)
        for quad in quads:
            counts = owner_counts(quad, owners)
            owner = max(counts, key=counts.get, default=0)
            y.append(owner in ids and 2 * counts[owner] > sum(counts.values())
                     and face_overlap(quad, ids[owner])[0] >= .50)
        indices.append([i, len(values)])
        x.extend(values)
    np.savez_compressed(path, x=np.asarray(x).reshape(-1,13),
                        y=np.asarray(y,dtype=bool), charts=np.asarray(indices).reshape(-1,2))
    return group, split, entry, path


def sigmoid(values):
    return 1 / (1 + np.exp(-values.clip(-40,40)))


def fit(x,y):
    mean = x.mean(0)
    scale = x.std(0).clip(.001)
    X = np.column_stack((np.ones(len(x)), (x-mean)/scale))
    beta = np.zeros(X.shape[1])
    for _ in range(12):
        error = sigmoid(X@beta)
        gradient = X.T @ (error-y) + beta
        curvature = (X.T * (error*(1-error))) @ X + np.eye(X.shape[1])
        change = np.linalg.solve(curvature,gradient)
        beta -= change
        if np.linalg.norm(change) < 1e-6:
            break
    return mean,scale,beta


def predict(model,x):
    mean,scale,beta=model
    return sigmoid(beta[0]+((x-mean)/scale)@beta[1:])


def replay(job):
    bank, out, group, split, entry, path, keep_mask, baseline = job
    cv2.setNumThreads(1)
    packet, planes, rgb = load_input(bank, group, entry)
    with np.load(path) as data:
        indices=data["charts"]
    modified=list(packet["charts"])
    start=0
    for i,size in indices:
        chart=modified[i]
        cells=[cell for cell, keep in zip(chart["cells"], keep_mask[start:start+size], strict=True) if keep]
        modified[i]=dict(chart,cells=cells)
        start+=size
    assert start==len(keep_mask)
    marker=entry["id"]
    row=dict(id=marker, cohort=group, split=split, baseline=baseline, candidate=baseline)
    if keep_mask.all():
        return row
    with TemporaryDirectory(dir=out) as tmp:
        base=Path(tmp)/"base"
        candidate=Path(tmp)/"candidate"
        options=dict(appearance_join=True,coplanar_placement=True,projected_material=True,selected_orientation=True)
        original=assemble_arm(packet,planes,rgb,{},2.5,base,**options)
        actual,before=score_export(entry,base/"reconstruction.zip",original)
        for k,v in baseline.items():
            assert k=="pack_sha256" or actual[k]==v,(marker,k)
        choices=[bank/("guard-"+group)/"appearance/original"/marker/"reconstruction.zip",
                 bank.parent.parent/"floating-appearance-grid-promotion/anchored-replay-integrity"/group/marker/"reconstruction.zip"]
        choices.extend((bank.parent.parent/"floating-grid-depth-next-round/atlas").glob(
            "*/projected-consensus/"+marker+"/reconstruction.zip"))
        frozen=next(p for p in choices if p.is_file() and digest(p)==baseline["pack_sha256"])
        assert decoded_pack(base/"reconstruction.zip")==decoded_pack(frozen),marker
        pruned=dict(packet,charts=[chart for chart in modified if chart["cells"]])
        new=assemble_arm(pruned,planes,rgb,{},2.5,candidate,**options)
        reference=load_reference(entry)
        score,after=score_export(entry,candidate/"reconstruction.zip",new,reference=reference)
        added=after.keys()-before.keys()
        removed=before.keys()-after.keys()
        truth=reference.truth.keys()
        row.update(candidate=score, selected_before=original["selected"], selected_after=new["selected"],
                   dropped_cells=int(np.count_nonzero(~keep_mask)),
                   paired=dict(gained=len(added&truth),lost=len(removed&truth),
                               extras_added=len(added-truth),extras_removed=len(removed-truth)))
    return row


def select(model, x, threshold, protect_atlas):
    result=predict(model,x)>=threshold
    if protect_atlas:
        result|=(x[:,0]>=.50)&(x[:,1]>=.90)&(x[:,2]==0)
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("bank",type=Path)
    p.add_argument("archive",type=Path)
    p.add_argument("out",type=Path)
    p.add_argument("--workers",type=int,default=6)
    p.add_argument("--protect-atlas",action="store_true",
                   help="Preserve cells that have the incumbent's strong atlas support.")
    a=p.parse_args()
    cache=a.out/"features"
    cache.mkdir(parents=True,exist_ok=True)
    with ProcessPoolExecutor(a.workers) as pool:
        jobs=[(a.bank,cache,g,s,c) for g,s,c,_ in fixtures(a.bank) if g=="noon" or s=="transfer"]
        rows=list(pool.map(cache_case,jobs))
    print("Cached",len(rows),"matched photos",flush=True)
    data={}
    for _,s,_,path in rows:
        with np.load(path) as payload:
            data.setdefault(s,[]).append((payload["x"],payload["y"]))
    x,y=(np.concatenate(arrays) for arrays in zip(*data["train"],strict=True))
    model=fit(x,y)
    x,y=(np.concatenate(arrays) for arrays in zip(*data["validation"],strict=True))
    threshold=float(np.quantile(predict(model,x)[y],.03))
    out=dict(model=[x.tolist() for x in model], threshold=threshold, protect_atlas=a.protect_atlas, panels={})
    for s,entries in data.items():
        x,y=(np.concatenate(arrays) for arrays in zip(*entries,strict=True))
        keep=select(model,x,threshold,a.protect_atlas)
        out["panels"][s]=dict(cells=len(y), supported=int(y.sum()),
                             cells_kept=int(keep.sum()), supported_kept=int((y&keep).sum()))
    save(a.out/"cell-summary.json",out)
    review=Path(__file__).parent/"reviews"
    baselines=prior_scores(a.archive,review/"floating-projected-atlas-materials/verification.json.gz")
    for cohort in read(review/"floating-selected-wall-orientation/verification.json.gz")["full_guard"].values():
        for changed in cohort["changed"]:
            key=changed["id"]
            base=baselines[key]
            baselines[key]=dict(changed["score"],pack_sha256=base["pack_sha256"])
    jobs=[]
    for g,s,c,path in rows:
        if s=="train":
            continue
        with np.load(path) as payload:
            keep=select(model,payload["x"],threshold,a.protect_atlas)
        jobs.append((a.bank,a.out,g,s,c,path,keep,baselines[c["id"]]))
    with ProcessPoolExecutor(a.workers) as pool:
        result=list(pool.map(replay,jobs))
    save(a.out/"decoded.json.gz",result)
    scored={}
    for split in ("validation","test","transfer"):
        selected=[row for row in result if row["split"]==split]
        scored[split]=dict(views=len(selected),**{arm:{kind:pooled_scores([r[arm][kind] for r in selected])
                           for kind in ("geometry","scores")} for arm in ("baseline","candidate")})
    save(a.out/"decoded-summary.json",scored)
    print(scored,flush=True)


if __name__=="__main__":
    main()
