"""Cross the cached V2 and DA3 depth inputs at their two ordinary Floating consumers."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from itertools import product
import os
from pathlib import Path
from unittest.mock import patch

from benchmark import floating_expanded_run as replay
from benchmark.expanded_baseline import read, save
from engine import floating, surface_fields
from engine.floating_fields import verify_fields


DA3_SHA256 = "7a799a7f95eb8d4c404c2ca8be3dc3276b350a417ddc4420db72ba850cc0e960"
ARMS = tuple(product(("v2", "da3"), repeat=2))


def depth_settings(method):
    models = dict(surface_fields.MODELS)
    settings = dict(surface_fields.SETTINGS)
    if method == "da3":
        models["depth"] = ("DA3_MONO_CHECKPOINT", "DA3MONO-LARGE", DA3_SHA256)
        settings.update(depth_size=504, depth_resize="DA3 upper_bound_resize, reciprocal, bilinear to V2 lattice")
    return dict(MODELS=models, SETTINGS=settings)


def run_case(job):
    entry, output, v2, da3, early, late = job
    marker = entry["id"]
    source_sha = entry["rgb_sha256"]
    roots = {"v2": v2, "da3": da3}
    caches = {method: root / source_sha for method, root in roots.items()}
    configurations = {method: depth_settings(method) for method in roots}
    receipts = {}
    for method, cache in caches.items():
        with patch.multiple(surface_fields, **configurations[method]):
            verify_fields(cache, source_sha)
        receipts[method] = read(cache / "receipt.json")["fields_sha256"]
    if receipts["v2"]["normal"] != receipts["da3"]["normal"]:
        raise ValueError(f"Depth comparison would change the normal field for {marker}")

    ordinary_handoff = floating.build_handoff

    def handoff(source, late_cache, destination):
        if late_cache != caches[late]:
            raise ValueError(f"Unexpected later field cache for {marker}")
        with patch.multiple(surface_fields, **configurations[early]):
            ordinary_handoff(source, caches[early], destination)

    with (
        patch.multiple(surface_fields, **configurations[late]),
        patch.object(floating, "build_handoff", handoff),
    ):
        row = replay.run_case((entry, output, roots[late]))
    row["depth_inputs"] = {
        "source_handoff_through_counts": {"method": early, "sha256": receipts[early]["depth"]},
        "split_border_chart_partition": {"method": late, "sha256": receipts[late]["depth"]},
    }
    save(output / "original" / marker / "case.json", row)
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("fixtures", "v2_archive", "da3_archive", "atlas", "out"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--case", action="append", required=True)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()

    entries = [entry for entry in read(args.fixtures)["cases"] if entry["id"] in args.case]
    if {entry["id"] for entry in entries} != set(args.case):
        parser.error("Every requested frame must belong to the frozen fixture")
    args.out.mkdir(parents=True)
    os.environ["MCIR_PREPARED_ATLAS_26_3"] = str(args.atlas.resolve())
    jobs = []
    names = []
    for early, late in ARMS:
        name = f"{early}-{late}"
        arm = args.out / name
        save(arm / "fixtures.json", {"cases": entries})
        jobs.extend((entry, arm, args.v2_archive.resolve(), args.da3_archive.resolve(), early, late) for entry in entries)
        names.append(name)
    with ProcessPoolExecutor(args.workers) as pool:
        rows = list(pool.map(run_case, jobs))
    grouped = {
        name: rows[index * len(entries):(index + 1) * len(entries)]
        for index, name in enumerate(names)
    }
    save(args.out / "summary.json", {name: replay.summarize(cases) for name, cases in grouped.items()})


if __name__ == "__main__":
    main()
