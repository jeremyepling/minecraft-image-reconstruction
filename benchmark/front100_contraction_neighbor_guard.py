"""Check whether an extreme wall contraction has a supporting neighboring tile."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import os
from pathlib import Path
from unittest.mock import patch

import numpy as np

from benchmark import floating_expanded_run as replay, floating_v1_expanded as expanded
from benchmark.expanded_baseline import read, save
from benchmark.front100_depth_stage_isolation import depth_settings
from engine import surface_fields
from engine.geometry import project


MINIMUM_PITCH_RATIO = 4.0
NEIGHBOR_CORRELATION = 0.70


def pitch_ratios(quad, grown_homography):
    points = np.asarray(quad, dtype=float)
    center = project(np.linalg.inv(grown_homography), points.mean(axis=0))
    half_steps = np.eye(2) / 2
    old = np.linalg.norm(
        project(grown_homography, center + half_steps)
        - project(grown_homography, center - half_steps), axis=1,
    )
    side_lengths = np.linalg.norm(points - np.roll(points, 1, axis=0), axis=1)
    new = (side_lengths[:2] + side_lengths[2:]) / 2
    return np.sort(new) / np.maximum(np.sort(old), 1.e-8)


def run_case(job):
    entry, root, archive, method = job
    preserve = expanded.preserve_and_rank
    offers = expanded.source_offers
    grown = None
    audit = []

    def remember(seed, sampled, rgb, mask):
        nonlocal grown
        chart = preserve(seed, sampled, rgb, mask)
        if seed["cells"]:
            grown = chart
        return chart

    def corroborate(rgb, mask, normal, linear):
        options = offers(rgb, mask, normal, linear)
        best = max((option for option in options if option["accept"]), key=lambda option: option["score"], default=None)
        if best is None:
            return options
        ratios = pitch_ratios(best["quad"], np.asarray(grown["H"]))
        neighbors = sum(score >= NEIGHBOR_CORRELATION for score in best["neighbors"])
        blocked = bool(np.isfinite(ratios).all() and ratios.min() >= MINIMUM_PITCH_RATIO and neighbors == 0)
        audit.append({
            "chart": grown["id"], "grown_cells": len(grown["cells"]), "pitch_ratios": ratios.tolist(),
            "supporting_neighbors": neighbors, "offer": best, "blocked": blocked,
        })
        if blocked:
            return [dict(option, accept=False) for option in options]
        return options

    with (
        patch.multiple(surface_fields, **depth_settings(method)),
        patch.object(expanded, "preserve_and_rank", remember),
        patch.object(expanded, "source_offers", corroborate),
    ):
        row = replay.run_case((entry, root, archive))
    row["contraction_neighbor_guard"] = audit
    save(root / "original" / entry["id"] / "case.json", row)
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("fixtures", "v2_archive", "da3_archive", "atlas", "out"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--method", choices=("v2", "da3"), action="append")
    parser.add_argument("--workers", type=int, default=5)
    args = parser.parse_args()

    entries = read(args.fixtures)["cases"]
    args.out.mkdir(parents=True)
    os.environ["MCIR_PREPARED_ATLAS_26_3"] = str(args.atlas.resolve())
    archives = {"v2": args.v2_archive, "da3": args.da3_archive}
    methods = list(dict.fromkeys(args.method or archives))
    jobs = []
    for method in methods:
        root = args.out / method
        save(root / "fixtures.json", {"cases": entries})
        jobs.extend((entry, root, archives[method].resolve(), method) for entry in entries)
    with ProcessPoolExecutor(args.workers) as pool:
        rows = list(pool.map(run_case, jobs))
    grouped = {
        method: rows[index * len(entries):(index + 1) * len(entries)]
        for index, method in enumerate(methods)
    }
    save(args.out / "summary.json", {name: replay.summarize(cases) for name, cases in grouped.items()})


if __name__ == "__main__":
    main()
