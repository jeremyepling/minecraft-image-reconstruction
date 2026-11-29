"""Trace the writer's actual chart cells to native face owners on one scored source build."""
from argparse import ArgumentParser
from pathlib import Path

import numpy as np

from benchmark.expanded_baseline import digest, read, save
from benchmark.front100_grid_match_provenance import attribution, audit_cells, chart_stats
from benchmark.mobile_surface_evidence import export_support, parent
from benchmark.relative_face_scoring import _yaw


def trace(frame, folder):
    receipt = read(folder / "material/score.json")
    if digest(frame / "rgb.png") != receipt["source_build"]["source_sha256"]:
        raise ValueError("Source image changed")
    labels = read(frame / "labels.json")
    with np.load(frame / "labels.npz", allow_pickle=False) as rasters:
        ids = rasters["face_id"]
    faces = {f["id"]: f for f in labels["faces"]}
    blocks = {b["id"]: b for b in labels["blocks"]}
    truth = {tuple(b["xyz_world"]) for b in labels["blocks"]}
    charts = read(folder / "oriented-charts.json")["charts"]
    assembly = read(folder / "assembly.json")
    surfaces = {parent(c["id"]): dict(exports={}, decisions=[]) for c in charts}
    export_support(surfaces, charts, "ordinary", dict(assembly, folder=folder))
    cells = [c for s in surfaces.values() for c in s["exports"]["ordinary"]["cells"]]
    audited, by_chart = audit_cells(cells, ids, faces, blocks)
    score = receipt["scores"]["ordinary"]
    registered = {tuple(a+b for a, b in zip(_yaw(c["xyz"], score["yaw_quarters"]), score["translation"])): c
                  for c in cells}
    matched = registered.keys() & truth
    return dict(id=receipt["id"], source_sha256=receipt["source_build"]["source_sha256"],
                pack_sha256=score["pack_sha256"], placement=score["geometry"], exported=len(cells),
                stats=chart_stats(list(audited.values())), by_chart={k: chart_stats(v) for k, v in by_chart.items()},
                source_support_at_registered_matches=attribution(matched, registered, audited, faces, blocks))


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("frame", "folder", "out"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    save(args.out, trace(args.frame, args.folder))


if __name__ == "__main__":
    main()

