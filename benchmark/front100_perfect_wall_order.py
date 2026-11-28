"""Replay a sign-only intervention at the ordinary pre-grid wall separator.

First run noop to freeze its source proposals, sample sites and DA3 predictions.
Grade those sites offline, then replay da3/exact with the original magnitudes.
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
from hashlib import sha256
import os
from pathlib import Path
import shutil
from unittest.mock import patch

import cv2
import numpy as np
from PIL import Image, ImageFilter

from benchmark import floating_expanded_run as runner
from benchmark.expanded_baseline import digest, read, save
from engine import surface_wall_split as wall
from engine.mask_first import _image_depth
from engine.surface_depth_split import SETTINGS as EDGE_SETTINGS


def sign(value):
    return int(np.sign(value))


def sample_sites(side, mask):
    """Exact coordinates and validity tests from surface_depth_split._edge_vote."""
    soft = Image.fromarray(np.uint8(255 * side)).filter(ImageFilter.GaussianBlur(2))
    dy, dx = np.gradient(np.asarray(soft, np.float32))
    other = np.pad(mask & ~side, 1)
    y, x = np.where(side & mask & (other[1:-1, :-2] | other[1:-1, 2:] |
                                    other[:-2, 1:-1] | other[2:, 1:-1]))
    normal = np.column_stack((dx[y, x], dy[y, x]))
    normal /= np.maximum(1., np.linalg.norm(normal, axis=1))[:, None]
    center = np.column_stack((x, y)) - .5 * normal
    valid = np.ones(len(x), bool)
    sites = []
    radius = EDGE_SETTINGS["sample_radius"]
    for distance in (radius, -radius, 2*radius, -2*radius, 2, -2):
        x, y = np.rint(center + normal * distance).astype(int).T
        valid &= (x >= 0) & (x < mask.shape[1]) & (y >= 0) & (y < mask.shape[0])
        x, y = x.clip(0, mask.shape[1]-1), y.clip(0, mask.shape[0]-1)
        valid &= mask[y, x] & (side[y, x] == (distance > 0))
        sites.append(np.column_stack((x, y)))
    return np.stack(sites, axis=1)[valid]


def jumps(z, sites):
    values = z[sites[:, :, 1], sites[:, :, 0]]
    return 2 * (values[:, 0] - values[:, 1]) - (values[:, 2] - values[:, 3])


def freeze_hash(values):
    return sha256(np.ascontiguousarray(values).tobytes()).hexdigest()


def run_case(job):
    entry, opt = job
    marker, source_hash = entry["id"], entry["rgb_sha256"]
    output = opt.out / opt.arm
    plan_path = opt.out / "plans" / (marker + ".json.gz")
    truth_path = opt.out / "truth" / (marker + ".json.gz")
    prior = read(plan_path) if opt.arm != "noop" else None
    corrections = read(truth_path)["offers"] if opt.arm in ("exact", "reverse-exact") else {}
    prediction = opt.predictions / (marker + ".npz")
    frozen = next(r for r in read(opt.predictions / "manifest.json")["cases"] if r["id"] == marker)
    if digest(prediction) != frozen["sha256"] or frozen["source_sha256"] != source_hash:
        raise ValueError("DA3 field does not match source receipt")
    cache = opt.archive / source_hash
    with np.load(cache / "depth.npz") as v2, np.load(prediction) as da3:
        # Same lattice as the full-field challenger, followed by the wall separator's resizing.
        da3_lattice = cv2.resize(da3["value"], v2["value"].shape[::-1])
    original_partition, original_vote, original_score = wall._partition, wall._edge_vote, wall._score
    proposals, inputs, offers, applied = [], [], {}, []
    context = {}
    cv2.setNumThreads(1)

    def partition(part, mask, box, z, rgb, rects):
        context.update(part=part, box=box)
        context["dist"] = _image_depth(da3_lattice, tuple(part["support"]["size"]))[box]
        inputs.append([part["id"], list(mask.shape), freeze_hash(mask), freeze_hash(z)])
        return original_partition(part, mask, box, z, rgb, rects)

    def score(mask, side, residual, z, rgb):
        chart = context["part"]["id"]
        proposals.append([chart, freeze_hash(side) if side is not None else None])
        return original_score(mask, side, residual, z, rgb)

    def vote(side, mask, rgb, z):
        result = original_vote(side, mask, rgb, z)
        part = context["part"]
        if result is None or abs(part["normal_camera"][1]) >= .67:
            return result
        value, support = result
        box = context["box"]
        sites = sample_sites(side, mask)
        expected = float(np.median(jumps(z, sites)))
        if not np.isclose(expected, value, rtol=1e-6, atol=1e-8):
            raise ValueError("Local sites failed to reproduce ordinary vote")
        key = part["id"] + "/" + freeze_hash(side) + "/" + str(len(proposals))
        v2 = sign(value)
        da3 = sign(np.median(jumps(context["dist"], sites))) or v2
        absolute = sites[:, :4] + np.array([box[1].start, box[0].start])
        row = dict(part=part["id"], grid_size=part["support"]["size"], magnitude=abs(value),
                   confidence=support, v2=v2, da3=da3, sites_xy=absolute.tolist())
        offers[key] = row
        selected = v2
        if prior and row != prior["offers"][key]:
            raise ValueError("Source proposal or DA3 vote changed")
        if opt.arm == "da3":
            selected = da3
        elif opt.arm in ("exact", "reverse-exact") and corrections[key]["eligible"]:
            selected = corrections[key]["sign"]
            if opt.arm == "reverse-exact":
                selected = -selected
        if selected != v2:
            applied.append(key)
        return selected * abs(value), support

    with ExitStack() as stack:
        stack.enter_context(patch.object(wall, "_partition", partition))
        stack.enter_context(patch.object(wall, "_score", score))
        stack.enter_context(patch.object(wall, "_edge_vote", vote))
        row = runner.run_case((entry, output, opt.archive))
    plan = dict(id=marker, source_sha256=source_hash, da3_sha256=frozen["sha256"],
                fields_sha256=row["field_sha256"], partition_inputs=inputs,
                cut_proposals=proposals, offers=offers)
    if prior is None:
        save(plan_path, plan)
    elif prior != plan:
        raise ValueError("Foreground, V2 field, candidate cut or eligible vote changed")
    save(output / "original" / marker / "intervention.json",
         dict(arm=opt.arm, source_plan_sha256=digest(plan_path), flips=applied, votes=len(offers)))
    return marker, len(offers), len(applied)


def grade(entry, opt):
    marker = entry["id"]
    path = opt.out / "plans" / (marker + ".json.gz")
    plan = read(path)
    frame = Path(entry["frame"])
    for filename in ("labels.npz", "labels.json"):
        if digest(frame/filename) != entry["reference_sha256"][filename]:
            raise ValueError("First-hit reference hash mismatch")
    faces = read(frame / "labels.json")["faces"]
    with np.load(frame / "labels.npz") as raw:
        ids, depth = raw["face_id"], raw["depth_z"]
    # The world face plane is constant x or z; disconnected pieces may share a plane.
    owner = np.zeros(len(faces)+1, int)
    direction = np.full(len(faces)+1, -1, int)
    plane = np.zeros(len(faces)+1, int)
    for f in faces:
        k = f["id"]
        owner[k] = f["surface_id"]
        if f["direction"] in ("east", "west", "south", "north"):
            direction[k] = ("east", "west", "south", "north").index(f["direction"])
            axis = 0 if direction[k] < 2 else 2
            plane[k] = int(f["corners_world"][0][axis])
    graded = {}
    for key, offer in plan["offers"].items():
        xy = np.asarray(offer["sites_xy"])
        scale = np.array(ids.shape[::-1]) / offer["grid_size"]
        points = np.floor((xy + .5) * scale).astype(int)
        face = ids[points[:, :, 1], points[:, :, 0]]
        z = depth[points[:, :, 1], points[:, :, 0]]
        # Every bracket lies on one pair of distinct, parallel first-hit wall planes.
        a, b, a2, b2 = face.T
        valid = ((direction[a] >= 0) & (direction[a] == direction[b]) &
                 (plane[a] != plane[b]) & (owner[a] == owner[a2]) & (owner[b] == owner[b2]))
        gap = z[:, 1] - z[:, 0]  # positive means side=1 is closer to camera
        valid &= np.isfinite(gap) & (np.abs(gap) >= .5)
        keys = np.column_stack((owner[a], owner[b], np.sign(np.nan_to_num(gap)).astype(int)))
        pairs, counts = np.unique(keys[valid], axis=0, return_counts=True)
        winner = int(np.argmax(counts)) if len(counts) else None
        best = int(counts[winner]) if winner is not None else 0
        eligible = best >= max(4, .70 * len(xy))
        first = None
        if winner is not None:
            idx = np.where(valid & np.all(keys == pairs[winner], axis=1))[0][0]
            first = dict(native_xy=points[idx].tolist(), face_ids=face[idx].tolist(),
                         world_cells=[faces[int(k)-1]["xyz_world"] for k in face[idx]],
                         depth_z=z[idx].tolist(), direction=faces[int(a[idx])-1]["direction"],
                         plane_coordinates=[int(plane[a[idx]]), int(plane[b[idx]])])
        graded[key] = dict(samples=len(xy), valid=int(valid.sum()), agreeing=best, eligible=bool(eligible),
                           surface_ids=pairs[winner, :2].tolist() if winner is not None else [],
                           sign=int(pairs[winner, 2]) if winner is not None else None, witness=first)
    save(opt.out / "truth" / (marker + ".json.gz"),
         dict(id=marker, source_plan_sha256=digest(path), offers=graded))


def summarize(entries, opt):
    """Record counts, downstream identity checks and exact first-hit witnesses."""
    arms = ("noop", "da3", "exact", "reverse-exact")
    rows = {arm: [] for arm in arms}
    details = []
    for e in entries:
        marker = e["id"]
        plan = read(opt.out / "plans" / (marker + ".json.gz"))
        truth = read(opt.out / "truth" / (marker + ".json.gz"))
        ordinary = opt.out / "noop/original" / marker
        source_shape = read(ordinary / "source-handoff/surfaces.json")
        base_charts = read(ordinary / "charts.json")["charts"]
        base_assembly = read(ordinary / "assembly.json")
        base_map = read(ordinary / "aligned-placements.json.gz")
        votes = []
        for key, row in plan["offers"].items():
            votes.append(dict(key=key, v2=row["v2"], da3=row["da3"],
                              magnitude=row["magnitude"], confidence=row["confidence"],
                              **truth["offers"][key]))
        audit = dict(id=marker, split=e["split"], source_sha256=e["rgb_sha256"],
                     inputs=len(plan["partition_inputs"]), cuts=len(plan["cut_proposals"]),
                     votes=votes, arms={})
        for arm in arms:
            folder = opt.out / arm / "original" / marker
            row = read(folder / "case.json")
            rows[arm].append(row)
            audit["arms"][arm] = dict(
                **read(folder / "intervention.json"),
                same_surfaces=read(folder / "source-handoff/surfaces.json") == source_shape,
                same_chart_contents=read(folder / "charts.json")["charts"] == base_charts,
                same_assembly=read(folder / "assembly.json") == base_assembly,
                same_aligned_map=read(folder / "aligned-placements.json.gz") == base_map)
        details.append(audit)
    save(opt.out / "sign-summary.json", dict(fixture_sha256=digest(opt.fixtures),
         arms={arm:runner.summarize(data) for arm, data in rows.items()}, cases=details))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("fixtures", "archive", "predictions", "atlas", "out"):
        parser.add_argument(name, type=Path)
    parser.add_argument("arm", choices=("noop", "grade", "da3", "exact", "reverse-exact", "summarize"))
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--case", action="append")
    opt = parser.parse_args()
    entries = read(opt.fixtures)["cases"]
    if opt.case:
        entries = [e for e in entries if e["id"] in opt.case]
    priority = ("front-081", "front-055", "front-070")
    entries.sort(key=lambda e: next((i for i, p in enumerate(priority) if e["id"].startswith(p)), 3))
    os.environ["MCIR_PREPARED_ATLAS_26_3"] = str(opt.atlas.resolve())
    if opt.arm == "summarize":
        summarize(entries, opt)
        return
    if opt.arm == "grade":
        for e in entries:
            grade(e, opt)
        return
    (opt.out / opt.arm).mkdir(parents=True, exist_ok=True)
    shutil.copyfile(opt.fixtures, opt.out / opt.arm / "fixtures.json")
    with ProcessPoolExecutor(opt.workers) as pool:
        for result in pool.map(run_case, [(e, opt) for e in entries]):
            print(*result, flush=True)


if __name__ == "__main__":
    main()
