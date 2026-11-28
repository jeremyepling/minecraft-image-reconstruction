"""Measure Crane's chart material IDs against first-hit owners before 3D assembly."""
import argparse
from collections import Counter
from pathlib import Path

import numpy as np

from benchmark.expanded_baseline import digest, read, save
from engine.geometry import project


def compare(chart, face_ids, face_materials, wall_ids):
    allowed = set(map(tuple, chart["export_uv"])) if "export_uv" in chart else None
    cells = [c for c in chart["cells"] if allowed is None or (c["u"], c["v"]) in allowed]
    cell_uv = np.array([[c["u"], c["v"]] for c in cells])
    minimum, maximum = cell_uv.min(axis=0), cell_uv.max(axis=0)
    table = np.full(maximum - minimum + 1, -1, dtype=int)
    table[tuple((cell_uv-minimum).T)] = np.arange(len(cells))
    # Assign every native pixel center to the projected chart cell which contains it.
    y, x = np.indices(face_ids.shape)
    tile = np.floor(project(np.linalg.inv(chart["H"]), np.stack((x+.5, y+.5), axis=-1))).astype(np.int64)
    inside = ((tile >= minimum) & (tile <= maximum)).all(-1)
    tile_ids = table[tuple((tile[inside] - minimum).T)]
    kept = tile_ids >= 0
    tile_ids = tile_ids[kept]
    native = face_ids[inside][kept]
    n_faces = len(face_materials)
    keys, intersections = np.unique(tile_ids * n_faces + native, return_counts=True)
    native_cell, native_face = np.divmod(keys, n_faces)
    areas = np.bincount(tile_ids, minlength=len(cells))
    assert np.all(areas > 0)
    face_areas = np.bincount(face_ids.ravel(), minlength=n_faces)
    visible = native_face > 0
    c, f, intersection = native_cell[visible], native_face[visible], intersections[visible]
    predicted = np.array([row["block_id"].removeprefix("minecraft:") for row in cells])
    fallback = np.array([bool(row.get("fallback")) for row in cells])
    iou = intersection / (areas[c] + face_areas[f] - intersection)
    # Rank deterministically by overlap or IoU, then by smallest face ID.
    def best_by(values):
        order = np.lexsort((f, -values, c))
        first = order[np.r_[True, np.diff(c[order]) != 0]]
        return c[first], f[first], first
    observed, dominant, best = best_by(intersection)
    overlap_ratio = intersection[best] / areas[observed]
    correct = predicted[observed] == face_materials[dominant]
    def summarize(mask):
        return dict(cells=int(mask.sum()), correct_ids=int(correct[mask].sum()),
                    assigned=int((~fallback[observed][mask]).sum()))
    close_cell, close_face, close = best_by(iou)
    good = iou[close] >= .8
    high = close_cell[good]
    same = predicted[c] == face_materials[f]
    all_iou = np.zeros(len(cells))
    all_iou[close_cell] = iou[close]
    return dict(export_eligible_cells=len(cells), any_visible_owner=summarize(np.ones(len(observed), bool)),
                no_visible_owner=len(cells)-len(observed),
                majority_owner=summarize(overlap_ratio >= .5),
                majority_owner_on_measured_plane=summarize((overlap_ratio >= .5) & wall_ids[dominant]),
                iou_at_least_80=dict(cells=len(high), correct_ids=int((predicted[high] == face_materials[close_face[good]]).sum())),
                median_best_native_face_iou=float(np.median(all_iou)),
                visible_face_pixels=int(intersection.sum()), correct_id_pixels=int(intersection[same].sum()),
                background_pixels=int((native == 0).sum()), predicted_id_counts=dict(Counter(predicted.tolist())),
                reference_dominant_id_counts=dict(Counter(face_materials[dominant].tolist())))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("fixtures", "arms", "out"):
        p.add_argument("--" + name, type=Path, required=True)
    args = p.parse_args()
    case = "front-081-crane-full-noon"
    entry = next(e for e in read(args.fixtures)["cases"] if e["id"] == case)
    frame = Path(entry["frame"])
    evidence = read(args.arms / "measure" / (case + ".json"))
    for name, expected in entry["reference_sha256"].items():
        assert digest(frame / name) == expected
    labels = read(frame / "labels.json")
    with np.load(frame / "labels.npz") as raster:
        face_ids = raster["face_id"]
    blocks = {b["id"]: b["block_id"].removeprefix("minecraft:") for b in labels["blocks"]}
    materials = np.array([""] + [blocks[f["block"]] for f in labels["faces"]])
    axis = {"south": 2, "north": 2, "east": 0, "west": 0}
    plane, depth = evidence["dominant_plane"]
    wall_ids = np.array([False] + [f["direction"] == plane and f["corners_world"][0][axis[plane]] == depth
                                  for f in labels["faces"]])
    arms = {}
    for path in sorted(args.arms.glob("*/original/" + case + "/charts.json")):
        chart = next(c for c in read(path)["charts"] if c["id"] == evidence["chart"])
        arms[path.parents[2].name] = compare(chart, face_ids, materials, wall_ids)
    save(args.out, dict(id=case, chart=evidence["chart"], source_sha256=entry["rgb_sha256"],
                        reference_sha256=entry["reference_sha256"], arms=arms))
