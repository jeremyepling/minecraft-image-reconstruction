"""Audit source-only retention of observed cells when a candidate replaces a ruler."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import math

import cv2
import numpy as np

from benchmark.expanded_baseline import read, save
from benchmark.floating_dense_grid_data import fixtures
from benchmark.floating_dense_grid_replay import current_rebuild
from benchmark.mask_blocks import decoded_pack
from benchmark.typed_structures import pooled_scores
from engine.geometry import UNIT, project


def cell_sites(chart, *, trusted=False):
    allowed = set(map(tuple, chart["export_uv"])) if "export_uv" in chart else None
    for cell in chart["cells"]:
        site = cell["u"], cell["v"]
        if allowed is not None and site not in allowed:
            continue
        if trusted and (cell.get("fallback") or cell.get("confidence", 0) < .50
                        or cell.get("mask_coverage", 0) < .90):
            continue
        yield site


def preserved_footprints(original, proposed):
    """Count prior supported cells with a unique, similar projected candidate cell."""
    sites = list(cell_sites(original, trusted=True))
    if not sites or proposed is None:
        return len(sites), 0
    homography = np.asarray(proposed["H"])
    source = np.asarray(sites)
    prior = np.asarray(original["H"])
    quads = project(prior, source[:, None, :] + UNIT)
    centers = project(prior, source + .5)
    try:
        positions = project(np.linalg.inv(homography), centers)
    except np.linalg.LinAlgError:
        return len(sites), 0
    if not np.isfinite(positions).all():
        return len(sites), 0
    available = set(cell_sites(proposed))
    matched = set()
    for quad, (u, v) in zip(quads.astype("float32"), positions, strict=True):
        site = math.floor(u), math.floor(v)
        if site in matched or site not in available:
            continue
        other = project(homography, np.asarray(site) + UNIT).astype("float32")
        if not np.isfinite(other).all() or not np.isfinite(quad).all():
            continue
        overlap, _ = cv2.intersectConvexConvex(quad, other)
        union = cv2.contourArea(quad) + cv2.contourArea(other) - overlap
        if union > 0 and overlap >= .55 * union:
            matched.add(site)
    return len(sites), len(matched)


def audit(original, proposed, baseline, candidate, applied):
    """Read only source charts and the ordinary assembly outputs."""
    before, after = baseline["selected_origins"], candidate["selected_origins"]
    neighbors = before.keys() - applied
    missing = sorted(neighbors - after.keys())
    offsets = {tuple(b - a for a, b in zip(before[cid], after[cid], strict=True))
               for cid in neighbors & after.keys()}
    old_charts = {chart["id"]: chart for chart in original}
    new_charts = {chart["id"]: chart for chart in proposed}
    parts = {}
    for cid in sorted(applied & before.keys()):
        count, kept = preserved_footprints(old_charts[cid], new_charts.get(cid) if cid in after else None)
        parts[cid] = dict(baseline_supported=count, similar_footprints=kept,
                          retained=count < 4 or kept >= .75 * count)
    neighbors_retained = not missing and len(offsets) <= 1
    return dict(missing_neighbors=missing, relative_origins_retained=len(offsets) <= 1,
                parts=parts, neighbors_retained=neighbors_retained,
                all_retained=neighbors_retained and all(p["retained"] for p in parts.values()))


def pooled(rows, method):
    scores, rejected, paired = [], [], Counter()
    for row in rows:
        decision = row.get("source_retention", {}).get("network", {})
        allow = method == "unrestricted" or (method != "baseline" and decision.get(method, True))
        scores.append(row["candidate"]["network"] if allow else row["baseline"])
        if allow:
            evidence = row["paired"].get("network", {})
            paired.update({k: evidence.get(k, 0) for k in ("gained", "lost", "extras_added", "extras_removed")})
        if method not in ("baseline", "unrestricted") and not allow:
            rejected.append(row["case"])
    return dict(geometry=pooled_scores([s["geometry"] for s in scores]),
                scores=pooled_scores([s["scores"] for s in scores]), rejected_cases=rejected, paired_changes=dict(paired))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bank", type=Path)
    parser.add_argument("paired_run", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    entries = {c["id"]: c for _, _, c, _ in fixtures(args.bank)}
    prior = {row["case"]: row for row in read(args.paired_run / "decoded.json.gz")}
    rows = read(args.paired_run / "choices.json.gz")
    jobs = [(args.bank, args.out, dict(row, retention_audit=True), entries[row["case"]],
             prior[row["case"]]["baseline"]) for row in rows]
    with ProcessPoolExecutor(args.workers) as pool:
        results = list(pool.map(current_rebuild, jobs))
    for result in results:
        expected = prior[result["case"]]
        for arm in ("gradient", "network"):
            actual = result["candidate"][arm]
            assert all(value == actual[key] for key, value in expected["candidate"][arm].items()
                       if key != "pack_sha256"), (result["case"], arm)
            path = Path("phase-packs") / result["case"] / arm / "reconstruction.zip"
            previous = args.paired_run / path
            if previous.is_file():
                assert decoded_pack(previous) == decoded_pack(args.out / path), (result["case"], arm)
    save(args.out / "retention-receipts.json.gz", results)
    summary = {}
    groups = {row["split"] for row in results} | {row["cohort"] for row in results}
    for group in sorted(groups):
        selected = [row for row in results if group in (row["split"], row["cohort"])]
        summary[group] = dict(views=len(selected), **{mode: pooled(selected, mode)
            for mode in ("baseline", "unrestricted", "neighbors_retained", "all_retained")})
    save(args.out / "summary.json", summary)
    print({key: len(row["all_retained"]["rejected_cases"]) for key, row in summary.items()}, flush=True)


if __name__ == "__main__":
    main()
