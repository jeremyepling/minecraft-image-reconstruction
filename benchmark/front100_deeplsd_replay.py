"""Test a single-axis half-block phase correction on existing source-supported wall charts."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from shutil import copyfile, copytree

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_wall_rulers import resample
from benchmark.floating_cloud_replay import check_handoff
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import border_filter, native_mask
from benchmark.floating_selective_replay import assemble_arm
from benchmark.mask_blocks import decoded_pack
from benchmark.mobile_surface_evidence import build_expanded
from engine.floating_sky import sky_support
from engine.geometry import project
from runtime.mode import image_only


def choose_axis(chart, distance):
    cells = {(c["u"], c["v"]) for c in chart["cells"]}
    if "export_uv" in chart:
        cells &= set(map(tuple, chart["export_uv"]))
    h, w = distance.shape
    offers = []
    for axis in [0, 1]:
        direction = np.eye(2, dtype=int)[axis]
        cross = direction[::-1]
        # Each incumbent evidence strip has a visibly supported cell on both sides.
        uv = np.array([p for p in sorted(cells) if tuple(p - direction) in cells])
        if len(uv) < 24:
            continue
        line = uv[:, None, :] + np.linspace(.2, .8, 7)[None, :, None] * cross
        old = project(np.array(chart["H"]), line)
        new = project(np.array(chart["H"]), line + .5 * direction)
        ox, oy = np.floor(old).astype(int).transpose(2, 0, 1)
        nx, ny = np.floor(new).astype(int).transpose(2, 0, 1)
        valid = ((np.linalg.norm(old - new, axis=2) >= 4) &
                 (ox >= 0) & (ox < w) & (nx >= 0) & (nx < w) &
                 (oy >= 0) & (oy < h) & (ny >= 0) & (ny < h)).all(1)
        if valid.sum() < 24:
            continue
        gain = (distance[oy[valid], ox[valid]] - distance[ny[valid], nx[valid]]).mean(1)
        offers.append(dict(axis=axis, comparisons=int(valid.sum()), mean_gain=float(gain.mean()),
                           fraction_improved=float((gain > .1).mean())))
    eligible = [o for o in offers if o["mean_gain"] >= .5 and o["fraction_improved"] >= .60]
    return max(eligible, key=lambda o: o["mean_gain"], default=None), offers


def refit(chart, axis, plane, rgb, sky, offset):
    mask = native_mask(plane, rgb.shape[1::-1])
    y, x = np.nonzero(mask)
    points = np.column_stack((x, y)) + .5
    old = np.array(chart["H"])
    uv = np.floor(project(np.linalg.inv(old), points)).astype(np.int64)
    allowed = np.array(chart.get("export_uv", [(c["u"], c["v"]) for c in chart["cells"]]), dtype=np.int64)
    # The previous chart and sky veto delimit the observable source domain of this intervention.
    packed = np.dtype((np.void, 2 * uv.dtype.itemsize))
    keep = np.isin(np.ascontiguousarray(uv).view(packed).ravel(), np.ascontiguousarray(allowed).view(packed))
    supported = np.zeros_like(mask)
    supported[y[keep], x[keep]] = True
    shift = np.eye(3)
    shift[axis, 2] = offset
    seed = {key: value for key, value in chart.items() if key != "export_uv"}
    updated = resample(seed, old @ shift, supported, rgb, points[keep])
    return border_filter([updated], sky)[0][0]


def run(job):
    entry, baseline, out, fields, offset = job
    cv2.setNumThreads(1)
    cid = entry["id"]
    src = baseline / "original" / cid
    dst = out / "original" / cid
    dst.mkdir(parents=True, exist_ok=True)
    row = read(src / "case.json")
    image_path = Path(entry["variants"]["original"]["image"])
    if digest(image_path) != entry["rgb_sha256"] or digest(src / "charts.json") != row["charts_sha256"]:
        raise ValueError(cid)
    packet = read(src / "charts.json")
    check_handoff(packet, src / "source-handoff", entry["rgb_sha256"])
    planes = read(src / "source-handoff/surfaces.json")["planes"]
    by_id = {p["id"]: p for p in planes}
    with image_only():
        image = Image.open(image_path).convert("RGB")
        rgb = np.asarray(image)
        sky = sky_support(image)
        provenance = read(fields / "manifest.json")["fields"][cid]
        field_file = fields / provenance["file"]
        if provenance["source_sha256"] != entry["rgb_sha256"] or digest(field_file) != provenance["sha256"]:
            raise ValueError("DeepLSD field does not match its source or hash")
        distance = np.load(field_file)["distance"].astype(np.float32)
        revised, audits = [], {}
        for chart in packet["charts"]:
            chosen = None
            if (chart["id"] in by_id and chart["method"] == "local-atlas-window"
                    and abs(chart["normal_camera"][1]) < .67 and len(chart["cells"]) >= 24):
                chosen, offers = choose_axis(chart, distance)
                audits[chart["id"]] = dict(offers=offers, chosen=chosen)
            revised.append(refit(chart, chosen["axis"], by_id[chart["id"]], rgb, sky, offset) if chosen else chart)
        noop_path = dst / "noop"
        if not noop_path.is_dir():
            assemble_arm(packet, planes, rgb, {}, 2.5, noop_path, save_trace=True)
        if (read(noop_path / "assembly.json") != read(src / "assembly.json")
                or decoded_pack(noop_path / "reconstruction.zip") != decoded_pack(src / "reconstruction.zip")):
            raise ValueError("No-op parity failed for " + cid)
        proposal = dict(packet, charts=revised)
        save(dst / "charts.json", proposal)
        if revised != packet["charts"]:
            candidate = dst / "candidate"
            assemble_arm(proposal, planes, rgb, {}, 2.5, candidate, save_trace=True)
        else:
            candidate = noop_path
        for name in ["assembly.json", "oriented-charts.json", "reconstruction.zip"]:
            copyfile(candidate / name, dst / name)
    assembly = read(dst / "assembly.json")
    score, aligned = score_export(entry, dst / "reconstruction.zip", assembly)
    save(dst / "aligned-placements.json.gz", [[*p, material] for p, material in sorted(aligned.items())])
    save(dst / "evidence.json", audits)
    changes = [name for name, a in audits.items() if a["chosen"]]
    stages = dict(row["stages"], selected_charts=len(assembly["selected"]), recorded_joins=len(assembly["joins"]),
                  oriented_charts=len(read(dst / "oriented-charts.json")["charts"]))
    save(dst / "case.json", dict(row, stages=stages, score=score, changed=changes, noop_parity=True,
                                 charts_sha256=digest(dst / "charts.json"), assembly_sha256=digest(dst / "assembly.json"),
                                 oriented_charts_sha256=digest(dst / "oriented-charts.json")))
    print(cid, changes, flush=True)


def portable(job):
    entry, baseline, out = job
    src = baseline / "original" / entry["id"]
    dst = out / "original" / entry["id"]
    copytree(src / "source-handoff", dst / "source-handoff", dirs_exist_ok=True)
    build_expanded(dst, Path(entry["variants"]["original"]["image"]), read(dst / "case.json"),
                   read(dst / "assembly.json"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ["fixtures", "fields", "baseline", "out"]:
        parser.add_argument("--" + key, required=True, type=Path)
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--portable", action="store_true")
    parser.add_argument("--identity-resample", action="store_true",
                        help="Resample the same selected chart at its original phase to isolate resampling effects.")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    copyfile(args.fixtures, args.out / "fixtures.json")
    with ProcessPoolExecutor(args.workers) as pool:
        if args.portable:
            list(pool.map(portable, [(e, args.baseline, args.out) for e in read(args.fixtures)["cases"]]))
            return
        offset = 0. if args.identity_resample else .5
        list(pool.map(run, [(e, args.baseline, args.out, args.fields, offset) for e in read(args.fixtures)["cases"]]))


if __name__ == "__main__":
    main()
