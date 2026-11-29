"""Measure line-supported block intersections and interest points on identical observed walls."""
import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from functools import partial
from pathlib import Path

import cv2
import numpy as np
import benchmark
from benchmark.expanded_baseline import digest, read, save
from benchmark.hawp_structural_score import angle_errors, point_hits


def vertices(faces, owners):
    """Four full wall faces on the same plane must own their adjacent native pixels."""
    groups = defaultdict(list)
    quad = np.array([f["corners_px"] for f in faces])
    if not len(quad):
        return np.empty((0, 2)), np.empty((0, 2))
    d = quad.mean(1)[:, None] - quad
    p = np.floor(quad + d / np.maximum(1e-7, np.linalg.norm(d, axis=2))[:, :, None] * 2.5).astype(int)
    valid = ((p >= 0) & (p < owners.shape[::-1])).all(2)
    p = p.clip(0, np.array(owners.shape[::-1])-1)
    valid &= owners[p[:, :, 1], p[:, :, 0]] == np.array([f["id"] for f in faces])[:, None]
    lengths = np.linalg.norm(quad - np.roll(quad, 1, axis=1), axis=2)
    valid &= (lengths >= 8) & (np.roll(lengths, -1, axis=1) >= 8)
    for i, j in np.argwhere(valid):
        f = faces[i]
        groups[tuple(f["corners_world"][j]), tuple(f["normal_world"])].append((i, j))
    site, angles = [], []
    for members in groups.values():
        if len(members) != 4:
            continue
        i, j = members[0]
        q = quad[i]
        edges = q[[(j+1)%4, (j-1)%4]] - q[j]
        a = np.degrees(np.arctan2(edges[:,1], edges[:,0])) % 180
        if abs((a[0]-a[1]+90)%180-90) < 15:
            continue
        site.append(q[j])
        angles.append(a)
    return np.array(site).reshape(-1,2), np.array(angles).reshape(-1,2)


def nearby(points, targets, radius=2):
    # A sparse native-coordinate spatial hash avoids quantizing subpixel coordinates.
    bins = defaultdict(list)
    for p, key in zip(points, np.floor(points / 4).astype(int)):
        bins[tuple(key)].append(p)
    distances = []
    for t, (x,y) in zip(targets, np.floor(targets / 4).astype(int)):
        neighbors = [p for dx in (-1,0,1) for dy in (-1,0,1) for p in bins.get((x+dx,y+dy), ())]
        distances.append(bool(neighbors) and np.min(np.sum((np.asarray(neighbors)-t)**2,axis=1)) <= radius**2)
    return np.asarray(distances, dtype=bool)


def score(case, args, fields, native, historical):
    cv2.setNumThreads(1)
    benchmark.__path__.append(str(args.prior.resolve() / "benchmark"))
    from benchmark.floating_native_line_test import axes
    from benchmark.floating_close_wall_depth import frame_planes
    key = case["id"]
    source = Path(case["variants"]["original"]["image"])
    assert digest(source) == case["rgb_sha256"]
    image = cv2.imread(str(source), cv2.IMREAD_GRAYSCALE)
    classical = cv2.createLineSegmentDetector(cv2.LSD_REFINE_STD).detect(image)[0].reshape(-1,2,2)
    methods = {"classical": classical}
    for name, (path, row) in [("scale", (args.fields, fields[key])), ("native", native[key])]:
        path = path / (key + ".npz")
        if row["source_sha256"] != case["rgb_sha256"] or digest(path) != row["sha256"]:
            raise ValueError(path)
        with np.load(path) as arr:
            methods[name] = arr["xy"]
            if name == "scale":
                methods[name] = methods[name][arr["votes"] > 10]
                points = arr["points"] + .5  # Pixel indices to native pixel-center coordinates.
    vp = axes(methods["scale"], image.shape[::-1])
    labels, owners, _, _, _ = frame_planes(case)
    full = {b["id"] for b in labels["blocks"] if b.get("geometry_kind","full_cube") == "full_cube"}
    walls = [f for f in labels["faces"] if f["block"] in full and f["normal_world"][1] == 0]
    site, directions = vertices(walls, owners)
    quads = np.asarray([f["corners_px"] for f in walls
                        if np.linalg.norm(np.subtract(f["corners_px"][1],f["corners_px"][0])) >= 8])
    both = {}
    for name, segments in methods.items():
        hits = point_hits(segments, np.repeat(site,2,axis=0), directions.ravel()).reshape(-1,2)
        both[name] = hits.all(1)
    both["point"] = nearby(points, site)
    both["classical_or_scale"] = both["classical"] | both["scale"]
    both["classical_or_point"] = both["classical"] | both["point"]
    # Also evaluate whether detector points on these wall faces land at four-face intersections.
    xy = np.floor(points).astype(int)
    inside_wall = np.isin(owners[xy[:,1],xy[:,0]], [f["id"] for f in walls])
    close = nearby(site, points[inside_wall])
    if key == "front-014-vault-full-noon":
        folder = args.out.parent / "labeled"
        folder.mkdir(exist_ok=True)
        rgb = cv2.cvtColor(image,cv2.COLOR_GRAY2BGR)
        for pt, found in zip(site,both["point"]):
            cv2.circle(rgb,tuple(np.rint(pt).astype(int)),3,(38,220,72) if found else (50,65,230),1)
        cv2.rectangle(rgb,(0,0),(850,36),(0,0,0),-1)
        cv2.putText(rgb,"Vault 014 | Four-face intersections | green: SuperPoint within 2 px; red: missed",
                    (10,24),cv2.FONT_HERSHEY_SIMPLEX,.6,(255,255,255),1,cv2.LINE_AA)
        cv2.imwrite(str(folder/"front-014-vault-block-intersections.jpg"),rgb)
    errors = {"scale":angle_errors(vp,quads)}
    for name in ["classical","native"]:
        errors[name] = np.asarray(historical[key][name])
    return dict(id=key,split=case["split"],family=case["family"],rgb=case["rgb_sha256"],
                target=len(site),matched={n:int(v.sum()) for n,v in both.items()},
                point_on_wall=int(inside_wall.sum()),point_is_vertex=int(close.sum()),eligible=len(quads),
                direction={n:dict(measured=len(v),within2=int((v<=2).sum()),
                                  usable=bool(len(v) and np.mean(v<=2)>=.90),
                                  p90=float(np.percentile(v,90)) if len(v) else None) for n,v in errors.items()})


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("fixture","fields","prior","hawp","out"):
        p.add_argument(name,type=Path)
    p.add_argument("--workers",type=int,default=4)
    args=p.parse_args()
    fixture=read(args.fixture)
    fields={r["id"]:r for r in read(args.fields/"manifest.json")["cases"]}
    native={}
    for folder in (args.prior/"runs/local-cues/segments", args.hawp/"runs/hawp/control-native"):
        for r in read(folder/"manifest.json")["cases"]:
            native.setdefault(r["id"],(folder,r))
    historical={}
    for folder in ("scores","control-scores"):
        for path in (args.hawp/"runs/hawp"/folder).glob("*.npz"):
            with np.load(path) as data:
                historical[path.stem]={k:data[k].tolist() for k in ("classical","native")}
    args.out.parent.mkdir(parents=True,exist_ok=True)
    work=partial(score,args=args,fields=fields,native=native,historical=historical)
    with ProcessPoolExecutor(args.workers) as pool:
        rows=list(pool.map(work,fixture["cases"],chunksize=8))
    save(args.out,rows)


if __name__=="__main__":
    main()
