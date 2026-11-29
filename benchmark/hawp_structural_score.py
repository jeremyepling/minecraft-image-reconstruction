"""Score frozen line fields against observed first-hit geometry and existing chart directions."""
import argparse
from collections import defaultdict
import gzip
import hashlib
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
import benchmark


def point_hits(lines, points, angles):
    """Exact finite-segment metric, with a radius shortlist from samples at most 2px apart."""
    points = np.asarray(points).reshape(-1, 2)
    angles = np.asarray(angles)
    hits = np.zeros(len(points), bool)
    delta = lines[:, 1] - lines[:, 0]
    length = np.linalg.norm(delta, axis=1)
    keep = length >= 8
    if not len(points) or not np.any(keep):
        return hits
    start, delta, length = lines[keep, 0], delta[keep], length[keep]
    line_angle = np.degrees(np.arctan2(delta[:, 1], delta[:, 0])) % 180
    counts = np.ceil(length / 2).astype(int) + 1
    ids = np.repeat(np.arange(len(length)), counts)
    offset = np.repeat(np.cumsum(counts) - counts, counts)
    t = (np.arange(len(ids)) - offset) / (counts[ids] - 1)
    samples = start[ids] + t[:, None] * delta[ids]
    tile = 16
    cells = np.floor(samples / tile).astype(int)
    entries = np.unique(np.column_stack([cells, ids]), axis=0)
    bins = defaultdict(list)
    for x, y, index in entries:
        bins[x, y].append(index)
    targets = defaultdict(list)
    for i, xy in enumerate(np.floor(points / tile).astype(int)):
        targets[tuple(xy)].append(i)
    for (x, y), i in targets.items():
        j = sorted({k for xx in range(x-1, x+2) for yy in range(y-1, y+2) for k in bins.get((xx, yy), [])})
        if not j:
            continue
        r = points[i, None, :] - start[j]
        nearest = np.clip(np.einsum("ijk,jk->ij", r, delta[j]) / length[j]**2, 0, 1)
        good = np.abs((line_angle[j] - angles[i, None] + 90) % 180 - 90) <= 3
        hits[i] = (good & (np.linalg.norm(r - nearest[:, :, None] * delta[j], axis=2) <= 2)).any(1)
    return hits


def structural_targets(faces, blocks, owners):
    """Five native samples per observed unit edge, attributed to one physical edge."""
    foreground = owners != 0
    _, sky = cv2.connectedComponents((~foreground).astype(np.uint8), connectivity=4)
    exterior = np.unique(np.concatenate([sky[0], sky[-1], sky[:, 0], sky[:, -1]]))
    h, w = owners.shape
    edge_faces = defaultdict(list)
    by_id = {face["id"]: face for face in faces}
    for face in faces:
        corners = np.asarray(face["corners_world"])
        for i, a in enumerate(corners):
            key = tuple(sorted((tuple(a), tuple(corners[(i + 1) % 4]))))
            edge_faces[key].append((face["id"], i))
    results = defaultdict(list)
    vertices = defaultdict(list)
    for key, sides in edge_faces.items():
        side_ids = {s[0] for s in sides}
        fid, edge = sides[0]
        face = by_id[fid]
        quad = np.asarray(face["corners_px"])
        a, b = quad[edge], quad[(edge + 1) % 4]
        delta = b - a
        length = np.linalg.norm(delta)
        if length < 8:
            continue
        angle = np.degrees(np.arctan2(delta[1], delta[0])) % 180
        normal = np.array([-delta[1], delta[0]]) / length
        end = min(.15, 2.5 / length)
        samples = a + np.r_[end,np.linspace(.18, .82, 5),1-end][:, None] * delta
        p, q = [(samples + s * normal).astype(int) for s in (-2, 2)]
        valid = ((p >= 0) & (q >= 0) & (p < [w, h]) & (q < [w, h])).all(1)
        if not valid.any():
            continue
        left = owners[p[valid, 1], p[valid, 0]]
        right = owners[q[valid, 1], q[valid, 0]]
        for idx, point, u, v, xy, xq in zip(np.flatnonzero(valid),samples[valid], left, right, p[valid], q[valid]):
            if u == v:
                continue
            if u == 0:
                u, v, xy, xq = v, u, xq, xy
            if u not in side_ids:
                continue
            first = by_id[u]
            vertical = key[0][1] != key[1][1]
            kinds = []
            if v == 0:
                background = sky[xq[1], xq[0]]
                if background not in exterior:
                    kinds.append("enclosed_opening")
                elif not vertical and first["normal_world"][1] == 0 and key[0][1] == max(
                        corner[1] for corner in first["corners_world"]):
                    kinds.append("roof_sky")
                elif vertical:
                    kinds.append("side_sky")
            elif v in side_ids:
                second = by_id[v]
                normals = first["normal_world"], second["normal_world"]
                if np.dot(*normals) == 0:
                    if vertical:
                        kinds.append("vertical_corner")
                    elif max(normals[0][1], normals[1][1]) == 1:
                        kinds.append("roof_corner")
                if normals[0] == normals[1] and (("glass" in blocks[first["block"]]["block_id"]) !=
                                               ("glass" in blocks[second["block"]]["block_id"])):
                    kinds.append("glass_rim")
            if idx in (0,6) and kinds:
                c = edge if idx==0 else (edge+1)%4
                corner = tuple(face["corners_world"][c])
                vertices[corner].append((quad[c], angle))
            elif idx not in (0,6):
                for kind in kinds:
                    results[kind].append((*point, angle))
    junctions = []
    for arms in vertices.values():
        angles = np.array([v[1] for v in arms])
        divergence = np.abs((angles[:,None]-angles+90)%180-90)
        if divergence.max() >= 15:
            junctions.append((arms[0][0], angles))
    return results, junctions


def junction_hits(lines, junctions):
    """Two distinct directions terminate within three pixels/three degrees of a visible vertex."""
    d = lines[:,1] - lines[:,0]
    length = np.linalg.norm(d, axis=1)
    lines, d = lines[length>=8], d[length>=8]
    angle = np.degrees(np.arctan2(d[:,1],d[:,0])) % 180
    count = 0
    for point, directions in junctions:
        near = ((lines-point)**2).sum(2).min(1) <= 9
        if near.sum()<2:
            continue
        diff = np.abs((directions[:,None] - angle[near] + 90)%180-90)
        found = directions[(diff<=3).any(1)]
        if len(found)>=2 and np.abs((found[:,None]-found+90)%180-90).max()>=15:
            count += 1
    return count


def angle_errors(vps, quads):
    """Best distinct assignment for the two true unit face directions."""
    from itertools import permutations
    vps = np.asarray(vps)
    if len(vps) < 2 or not len(quads):
        return np.array([])
    rays = vps[None, :, :2] - vps[None, :, 2:] * quads[:, 0, None, :]
    angles = []
    for j in (1, 3):
        d = quads[:, j] - quads[:, 0]
        cross = abs(rays[:, :, 0] * d[:, None, 1] - rays[:, :, 1] * d[:, None, 0])
        denom = np.linalg.norm(rays, axis=2) * np.linalg.norm(d, axis=1)[:, None]
        angles.append(np.degrees(np.arcsin(np.clip(cross / np.maximum(denom, 1e-9), 0, 1))))
    a, b = np.array(list(permutations(range(len(vps)), 2))).T
    u, v = angles[0][:, a], angles[1][:, b]
    idx = (u + v).argmin(1)
    return np.maximum(u, v)[np.arange(len(quads)), idx]


def chart_directions(packet, owners, faces):
    """Existing photographed cell footprints determine the chart used at each face center."""
    choice = np.zeros_like(owners, dtype=np.int32)
    charts = packet["charts"]
    for index in sorted(range(len(charts)), key=lambda i: charts[i].get("confidence", 0)):
        chart = charts[index]
        h = np.array(chart["H"])
        uv = np.array([[c["u"], c["v"]] for c in chart["cells"]])
        if not len(uv):
            continue
        corners = uv[:, None] + [[0, 0], [1, 0], [1, 1], [0, 1]]
        xyz = corners @ h[:, :2].T + h[:, 2]
        polygons = np.rint(xyz[:, :, :2] / xyz[:, :, 2:]).astype(np.int32)
        for poly in polygons:
            cv2.fillConvexPoly(choice, poly, index + 1)
    xy = np.asarray([f["corners_px"] for f in faces]).mean(axis=1).astype(int)
    inside = ((xy >= 0) & (xy < choice.shape[::-1])).all(1)
    selected = np.zeros(len(xy), int)
    selected[inside] = choice[xy[inside, 1], xy[inside, 0]]
    covered = selected > 0
    error = np.full(len(faces), np.nan)
    qa = np.array([f["corners_px"] for f in faces])
    for i, chart in enumerate(charts):
        use = selected == i + 1
        if use.any():
            error[use] = angle_errors(np.array(chart["H"]).T[:2], qa[use])
    return covered, error


def evaluate(case, data, prior, fixture, out):
    from benchmark.floating_close_wall_depth import frame_planes, sha
    from benchmark.floating_native_line_test import axes, rim_targets
    key = case["id"]
    source = Path(case["variants"]["original"]["image"])
    rgb_hash = sha(source)
    if rgb_hash != case["rgb_sha256"]:
        raise ValueError(source)
    with Image.open(source) as img:
        gray = cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2GRAY)
    dims = gray.shape[::-1]
    lines = {"classical": cv2.createLineSegmentDetector(cv2.LSD_REFINE_STD).detect(gray)[0].reshape(-1, 2, 2)}
    for name, folder, meta, hash_key in data:
        blob = folder / (key + ".npz")
        if meta[hash_key] != rgb_hash or sha(blob) != meta["sha256"]:
            raise ValueError(blob)
        with np.load(blob) as f:
            lines[name] = f["xy"][f["score"] > .05] if name.startswith("hawp") else f["xy"]
    # Freeze raw detector estimates before consulting any scoring label.
    vps = {name: axes(field, dims) for name, field in lines.items()}
    labels, owners, _, _, _ = frame_planes(case)
    blocks = {b["id"]: b for b in labels["blocks"]}
    faces = [f for f in labels["faces"] if blocks[f["block"]].get("geometry_kind", "full_cube") == "full_cube"]
    walls = [f for f in faces if f["normal_world"][1] == 0]
    eligible = [f for f in walls if np.linalg.norm(np.subtract(f["corners_px"][1], f["corners_px"][0])) >= 8]
    quads = np.array([f["corners_px"] for f in eligible])
    targets, junctions = structural_targets(faces, blocks, owners)
    exterior, angles = rim_targets(walls, owners)
    targets["prior_outer"] = np.column_stack([exterior, angles])
    all_points = []
    spans = {}
    for name, rows in targets.items():
        start = len(all_points)
        all_points.extend(rows)
        spans[name] = (start, len(all_points))
    points = np.asarray(all_points).reshape(-1, 3)
    masks = {name: point_hits(field, points[:, :2], points[:, 2]) for name, field in lines.items()}
    masks["classical_or_hawp"] = masks["classical"] | masks["hawp"]
    masks["classical_or_native"] = masks["classical"] | masks["native"]
    counts = {name: {kind: int(mask[i:j].sum()) for kind, (i, j) in spans.items()} for name, mask in masks.items()}
    for name, field in lines.items():
        counts[name]["junction"] = junction_hits(field,junctions)
    pack = fixture.parent / "original" / key / "charts.json"
    charts = json.loads(pack.read_text())
    if charts["source_sha256"] != rgb_hash:
        raise ValueError(pack)
    covered, chart_error = chart_directions(charts, owners, eligible)
    errors = {name: angle_errors(vp, quads) for name, vp in vps.items()}
    if prior:
        for name in ["classical", "native"]:
            old = prior["measurements"][name]
            if counts[name]["prior_outer"] != old["rim_hits"] or not np.allclose(
                    np.sort(old["errors"]), np.sort(errors[name]), atol=1e-4):
                raise ValueError("Historical metric disagreement: " + key + " " + name)
    arrays = {**errors, "chart_error": chart_error, "chart_covered": covered}
    np.savez_compressed(out / (key + ".npz"), **arrays)
    return dict(id=key, family=case["family"], split=case["split"], rgb=rgb_hash, labels=case["reference_sha256"],
                segments={name: len(field) for name, field in lines.items()}, vp=vps, eligible=len(eligible),
                chart_sha256=sha(pack), counts=counts, targets=dict({k: j-i for k, (i,j) in spans.items()},junction=len(junctions)),
                error_sha256=sha(out / (key + ".npz")))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("fixture", "prior_repo", "hawp", "native", "out"):
        parser.add_argument(arg, type=Path)
    parser.add_argument("--highres", type=Path, required=True)
    args = parser.parse_args()
    if hashlib.sha256(args.fixture.read_bytes()).hexdigest() != "45a1ea6ff7e7ee3059a822201616e9acac8ccaf53e866c4fe09ec516d897440c":
        raise ValueError("Input is not the frozen 100-view noon fixture manifest")
    benchmark.__path__.append(str(args.prior_repo.resolve() / "benchmark"))
    archive = args.prior_repo / "benchmark/reviews/floating-local-line-depth-cues/line.json.gz"
    with gzip.open(archive, "rt") as f:
        prior = {r["id"]: r for r in json.load(f)["cases"]}
    targets = {}
    for name, folder, hash_key in [("hawp", args.hawp, "rgb"), ("native", args.native, "source_sha256"),
                                   ("hawp768", args.highres, "rgb")]:
        manifest = json.loads((folder / "manifest.json").read_text())
        for row in manifest["cases"]:
            targets.setdefault(row["id"], []).append((name, folder, row, hash_key))
    args.out.mkdir(parents=True, exist_ok=True)
    cv2.setNumThreads(1)
    for c in json.loads(args.fixture.read_text())["cases"]:
        key = c["id"]
        if len(targets.get(key, [])) != 3:
            continue
        receipt = args.out / (key + ".json")
        record = evaluate(c, targets[key], prior.get(key), args.fixture, args.out)
        receipt.write_text(json.dumps(record, separators=(",", ":")))
        print(key, record["targets"], flush=True)


if __name__ == "__main__":
    main()
