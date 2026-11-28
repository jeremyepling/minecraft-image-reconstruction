"""Restrict DA3 to the wall separator's full depth input with V2 in every other stage."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
from unittest.mock import patch

import cv2
import numpy as np

from benchmark import floating_expanded_run as runner
from benchmark.expanded_baseline import digest, read, save
from engine import surface_wall_split as wall


def numeric(value):
    return value.tolist() if isinstance(value, (np.generic, np.ndarray)) else str(value)


def fingerprint(value):
    encoded = json.dumps(value, sort_keys=True, separators=(",", ":"), default=numeric, allow_nan=False)
    return sha256(encoded.encode("utf-8")).hexdigest()


def run_case(job):
    entry, opt = job
    marker, source_sha = entry["id"], entry["rgb_sha256"]
    out = opt.out / opt.arm
    case_out = out / "original" / marker
    manifest = read(opt.predictions / "manifest.json")
    model = next(r for r in manifest["cases"] if r["id"] == marker)
    prediction = opt.predictions / (marker + ".npz")
    if model["source_sha256"] != source_sha or model["sha256"] != digest(prediction):
        raise ValueError("Pinned DA3 field or RGB source hash differs")
    original = wall.refine
    original_score = wall._score
    original_partition = wall._partition
    cutoff = {}
    proposed = []
    receipts = []

    def partition(part, mask, box, z, rgb, rects):
        cutoff["id"] = part["id"]
        return original_partition(part, mask, box, z, rgb, rects)

    def score(mask, side, residual, z, rgb):
        # Some depth-based partitions can disappear. Identical cut supports have the same digest.
        token = None if side is None else sha256(np.ascontiguousarray(side & mask).tobytes()).hexdigest()
        proposed.append([cutoff["id"], token])
        return original_score(mask, side, residual, z, rgb)

    def refine(image, parts, depth, rectangles):
        inputs = dict(rgb_sha256=source_sha, image_size=list(image.size), parents=len(parts), rectangles=len(rectangles),
                      parents_sha256=fingerprint(parts), rectangles_sha256=fingerprint(rectangles),
                      v2_input_shape=list(depth.shape), v2_input_sha256=sha256(depth.tobytes()).hexdigest())
        field = depth
        if opt.arm == "da3":
            with np.load(prediction) as data:
                field = cv2.resize(data["value"], depth.shape[::-1], interpolation=cv2.INTER_LINEAR)
        output = original(image, parts, field, rectangles)
        support = [[p["id"], p["support"]] for p in output]
        cuts = [dict(id=p["id"], parent=p["parent_id"], pixels=p["support_area"], evidence=p["wall_split"])
                for p in output if p.get("wall_split")]
        receipts.append(dict(inputs=inputs, da3_field_sha256=model["sha256"] if opt.arm == "da3" else None,
                             da3_weights_sha256=manifest["weights_sha256"] if opt.arm == "da3" else None,
                             supplied_lattice_sha256=sha256(field.tobytes()).hexdigest(),
                             actual_proposals=proposed, outgoing_count=len(output),
                             all_output_sha256=fingerprint(output), supports_sha256=fingerprint(support), cuts=cuts))
        return output

    cv2.setNumThreads(1)
    with patch.object(wall, "refine", refine), patch.object(wall, "_partition", partition), patch.object(wall, "_score", score):
        row = runner.run_case((entry, out, opt.archive))
    if len(receipts) != 1:
        raise ValueError("Expected one ordinary wall separator invocation")
    save(case_out / "partition-receipt.json", dict(arm=opt.arm, id=marker, **receipts[0]))
    return row


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    for name in ("fixtures", "archive", "predictions", "atlas", "out"):
        cli.add_argument(name, type=Path)
    cli.add_argument("arm", choices=("noop", "da3"))
    cli.add_argument("--workers", type=int, default=3)
    opt = cli.parse_args()
    os.environ["MCIR_PREPARED_ATLAS_26_3"] = str(opt.atlas.resolve())
    entries = read(opt.fixtures)["cases"]
    out = opt.out / opt.arm
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(opt.fixtures, out / "fixtures.json")
    priority = ("front-081", "front-055", "front-070", "front-040")
    entries.sort(key=lambda e: next((i for i,p in enumerate(priority) if e["id"].startswith(p)), len(priority)))
    with ProcessPoolExecutor(opt.workers) as pool:
        rows = list(pool.map(run_case, [(e, opt) for e in entries]))
    save(out / "summary.json", dict(arm=opt.arm, tested=len(rows), fixtures_sha256=digest(opt.fixtures),
                                   all_arms=runner.summarize(rows),
                                   by_split={s:runner.summarize([r for r in rows if r["split"] == s])
                                             for s in ("train", "validation", "test")}))


if __name__ == "__main__":
    main()
