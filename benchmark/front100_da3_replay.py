"""Replay the frozen depth handoff while preserving the normal field and all consumers."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import os
import shutil
import time
from unittest.mock import patch

import cv2
import numpy as np
from benchmark import floating_expanded_run as runner
from benchmark.expanded_baseline import digest, read, save
from engine import surface_fields
from engine.floating_fields import verify_fields


def run_one(job):
    entry, root, donor, pred_root, candidate, checkpoint = job
    start = time.perf_counter()
    marker = entry["id"]
    source_sha = entry["rgb_sha256"]
    original = verify_fields(donor / "original" / marker / "fields", source_sha)
    cache = root / "archive" / source_sha
    cache.mkdir(parents=True, exist_ok=True)
    source_receipt = read(original / "receipt.json")
    models = dict(surface_fields.MODELS)
    settings = dict(surface_fields.SETTINGS)
    shutil.copyfile(original / "normal.npz", cache / "normal.npz")
    if candidate:
        prediction = pred_root / (marker + ".npz")
        record = next(r for r in read(pred_root / "manifest.json")["cases"] if r["id"] == marker)
        if digest(prediction) != record["sha256"] or record["source_sha256"] != source_sha:
            raise ValueError("DA3 source or field digest mismatch")
        with np.load(original / "depth.npz") as data:
            shape = data["value"].shape
        with np.load(prediction) as data:
            depth = cv2.resize(data["value"], shape[::-1], interpolation=cv2.INTER_LINEAR)
        np.savez_compressed(cache / "depth.npz", value=depth)
        models["depth"] = ("DA3_MONO_CHECKPOINT", "DA3MONO-LARGE", checkpoint)
        settings.update(depth_size=504, depth_resize="DA3 upper_bound_resize, reciprocal, bilinear to V2 lattice")
    else:
        shutil.copyfile(original / "depth.npz", cache / "depth.npz")
    fields = {k: digest(cache / (k + ".npz")) for k in models}
    assert fields["normal"] == source_receipt["fields_sha256"]["normal"]
    save(cache / "receipt.json", dict(source_sha256=source_sha, model_sha256={k:v[2] for k,v in models.items()},
                                     preprocessing=settings, fields_sha256=fields))
    with patch.object(surface_fields, "MODELS", models), patch.object(surface_fields, "SETTINGS", settings):
        result = runner.run_case((entry, root, root / "archive"))
    return result, time.perf_counter() - start


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("fixtures", "donor", "predictions", "atlas", "out"):
        p.add_argument(name, type=Path)
    p.add_argument("--noop", action="store_true")
    p.add_argument("--workers", type=int, default=3)
    args = p.parse_args()
    os.environ["MCIR_PREPARED_ATLAS_26_3"] = str(args.atlas.resolve())
    entries = read(args.fixtures)["cases"]
    args.out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(args.fixtures, args.out / "fixtures.json")
    checkpoint = read(args.predictions / "manifest.json")["weights_sha256"]
    jobs = [(e, args.out.resolve(), args.donor.resolve(), args.predictions.resolve(), not args.noop, checkpoint)
            for e in entries]
    start = time.perf_counter()
    with ProcessPoolExecutor(args.workers) as pool:
        output = list(pool.map(run_one, jobs))
    rows = [row for row, seconds in output]
    save(args.out / "summary.json", dict(all_arms=runner.summarize(rows), seconds=time.perf_counter()-start,
         timings={row["id"]:seconds for row, seconds in output}, by_split={s:runner.summarize(
         [r for r in rows if r["split"]==s]) for s in ("train","validation","test")}))


if __name__ == "__main__":
    main()
