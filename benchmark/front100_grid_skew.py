"""Reference-only wall perspective replay on frozen Expanded Split-Border chart packets."""
import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_score_validation import _native_owners
from benchmark.expanded_wall_rulers import jacobian, reference_chart, resample
from benchmark.floating_cloud_replay import check_handoff
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import border_filter, native_mask
from benchmark.floating_selective_replay import assemble_arm
from benchmark.mask_blocks import decoded_pack
from engine.floating_sky import sky_support
from engine.geometry import project


def chart_support(chart, native):
    """Source mask intersected with the original chart's eligible export footprint."""
    cells = chart.get("export_uv", [(c["u"], c["v"]) for c in chart["cells"]])
    allowed = set(map(tuple, cells))
    y, x = np.where(native)
    uv = np.floor(project(np.linalg.inv(chart["H"]), np.column_stack((x, y)) + .5)).astype(int)
    inside = np.fromiter((tuple(p) in allowed for p in uv), bool, count=len(uv))
    mask = np.zeros_like(native)
    mask[y[inside], x[inside]] = True
    return mask


def source_anchor(support):
    y, x = np.where(support)
    xy = np.column_stack((x, y)) + .5
    return xy[np.argmin(np.sum((xy - np.median(xy, axis=0)) ** 2, axis=1))]


def warps(H, gold, anchor):
    """Impose the two gold vanishing directions with the source axis lengths at anchor."""
    uv = project(np.linalg.inv(H), anchor)
    target = project(np.linalg.inv(gold), anchor)
    source_j, gold_j = jacobian(H, uv), jacobian(gold, target)
    source_lengths = np.linalg.norm(source_j, axis=0)
    gold_lengths = np.linalg.norm(gold_j, axis=0)
    cosine = (source_j / source_lengths).T @ (gold_j / gold_lengths)
    order = [0, 1] if np.abs(cosine).trace() >= np.abs(cosine[:, ::-1]).trace() else [1, 0]
    permutation = np.zeros((2, 2))
    permutation[order, np.arange(2)] = np.sign(cosine[np.arange(2), order])
    scale = source_lengths / gold_lengths[order]
    skew = np.eye(3)
    skew[:2, :2] = permutation @ np.diag(scale)
    skew[:2, 2] = target - skew[:2, :2] @ uv
    exact = np.eye(3)
    exact[:2, :2] = permutation
    exact[:2, 2] = np.rint(target - permutation @ uv)
    skew_h, exact_h = gold @ skew, gold @ exact
    np.testing.assert_allclose(project(skew_h, uv), anchor, atol=1e-8)
    np.testing.assert_allclose(np.linalg.norm(jacobian(skew_h, uv), axis=0), source_lengths, atol=1e-8)
    # In homogeneous coordinates centered at the anchor, each tangent column is its
    # own scaled vanishing point. Replacing one column preserves the other family's
    # vanishing point and both local lengths. The common denominator can still
    # move intersections along either line family away from the anchor.
    shift = np.eye(3)
    shift[:2, 2] = uv
    source_local = H @ shift
    source_local /= source_local[2, 2]
    gold_local = skew_h @ shift
    gold_local /= gold_local[2, 2]
    transforms = dict(identity=H, skew=skew_h, exact=exact_h)
    for axis, name in enumerate(("skew-u", "skew-v")):
        one = source_local.copy()
        one[:, axis] = gold_local[:, axis]
        single = one @ np.linalg.inv(shift)
        np.testing.assert_allclose(project(single, uv), anchor, atol=1e-8)
        np.testing.assert_allclose(np.linalg.norm(jacobian(single, uv), axis=0), source_lengths, atol=1e-8)
        transforms[name] = single
    # In centered coordinates h(t) = anchor + Jt / (1 + c.t), where the two
    # columns of J are the tangent vectors at the anchor, and c is the projective
    # denominator per source-grid coordinate. These two arms isolate those terms.
    for name, tangent, denominator in (
        ("center-tilt", jacobian(skew_h, uv), source_local[2, :2]),
        ("convergence", source_j, gold_local[2, :2]),
    ):
        local = source_local.copy()
        local[:2, :2] = tangent + np.outer(anchor, denominator)
        local[2, :2] = denominator
        warp = local @ np.linalg.inv(shift)
        np.testing.assert_allclose(project(warp, uv), anchor, atol=1e-8)
        np.testing.assert_allclose(jacobian(warp, uv), tangent, atol=1e-8)
        transforms[name] = warp
    return transforms, dict(
        pixel=anchor.tolist(), source_uv=uv.tolist(), source_axis_px=source_lengths.tolist(),
        golden_axis_px=gold_lengths[order].tolist(), retained_pitch_ratio=scale.tolist(),
        source_axis_angle_errors_deg=np.degrees(np.arccos(np.clip(abs(cosine[np.arange(2), order]), 0, 1))).tolist(),
        exact_phase_at_anchor_uv=(project(np.linalg.inv(exact_h), anchor) - uv).tolist(),
        source_denominator_per_cell=source_local[2, :2].tolist(),
        gold_skew_denominator_per_cell=gold_local[2, :2].tolist())


def golden_plane(frame, chart, support):
    labels, pose = read(frame / "labels.json"), read(frame / "camera.json")
    with np.load(frame / "labels.npz") as raster:
        owners = raster["face_id"]
        _native_owners(labels, owners, raster["depth_z"], pose)
    counts = np.bincount(owners[support], minlength=len(labels["faces"]) + 1)
    planes = defaultdict(list)
    for face in labels["faces"]:
        normal_axis = np.flatnonzero(face["normal_world"]).item()
        key = (face["direction"], face["corners_world"][0][normal_axis])
        planes[key].append(face)
    ranks = sorted(((int(sum(counts[f["id"]] for f in faces)), key) for key, faces in planes.items()), reverse=True)
    pixels, key = ranks[0]
    faces = planes[key]
    kinds = {row["id"]: row.get("geometry_kind", "full_cube") for row in labels["blocks"]}
    result = reference_chart(faces, kinds, np.asarray(labels["camera"]["world_to_pixel_homogeneous"]))
    if result is None:
        raise ValueError(f"Dominant plane {key} is ineligible for the full-block wall ruler")
    gold, error = result
    audit = dict(chart=chart["id"], source_support_px=int(support.sum()), background_px=int(counts[0]),
                 dominant_plane=list(key), dominant_plane_px=pixels, reference_max_corner_error_px=error,
                 top_planes=[dict(plane=list(k), pixels=n) for n, k in ranks[:5]])
    return gold, owners, [f for f in faces if counts[f["id"]]], audit


def visible_features(exact_h, owners, faces, support):
    """Use two distinct first-hit owners across a seam, three around a corner."""
    valid = np.isin(owners, [f["id"] for f in faces]) & support
    def lookup(uv):
        xy = np.floor(project(exact_h, uv)).astype(int)
        h, w = valid.shape
        inside = (xy[..., 0] >= 0) & (xy[..., 0] < w) & (xy[..., 1] >= 0) & (xy[..., 1] < h)
        x, y = xy[..., 0].clip(0, w-1), xy[..., 1].clip(0, h-1)
        return np.where(inside & valid[y, x], owners[y, x], 0)

    quad_uv = project(np.linalg.inv(exact_h), np.array([f["corners_px"] for f in faces]))
    rounded = np.rint(quad_uv)
    np.testing.assert_allclose(rounded, quad_uv, atol=1e-7)
    corners = np.unique(rounded.reshape(-1, 2), axis=0)
    groups = lookup(corners[:, None] + np.array([[-1, -1], [-1, 1], [1, -1], [1, 1]]) * .12)
    corners = corners[[len(set(g) - {0}) >= 3 for g in groups]]
    seams = []
    for axis in (0, 1):
        # On vertical grid lines u stays constant, on horizontal lines v stays constant.
        vector = np.eye(2)[1-axis]
        edges = np.minimum(rounded, np.roll(rounded, -1, axis=1))
        parallel = (abs(rounded - np.roll(rounded, -1, axis=1)) == vector).all(-1)
        starts = np.unique(edges[parallel], axis=0)
        uv = starts[:, None] + np.linspace(.15, .85, 7)[None, :, None] * vector
        across = .12 * np.eye(2)[axis]
        left, right = lookup(uv - across), lookup(uv + across)
        ok = (left > 0) & (right > 0) & (left != right)
        seams.append((uv[ok], int(ok.any(1).sum())))
    return corners, seams


def stats(values):
    if len(values) == 0:
        return None
    return dict(n=len(values), mean=float(np.mean(values)), median=float(np.median(values)),
                p90=float(np.quantile(values, .9)))


def alignment(H, exact_h, corners, seams):
    inverse = np.linalg.inv(H)
    corner_xy = project(exact_h, corners)
    uv = project(inverse, corner_xy)
    neighbours = np.floor(uv)[:, None] + [[0, 0], [0, 1], [1, 0], [1, 1]]
    distances = np.linalg.norm(project(H, neighbours) - corner_xy[:, None], axis=-1).min(1)
    row = dict(corner_nearest_px=stats(distances),
               corner_numbered_px=stats(np.linalg.norm(project(H, corners) - corner_xy, axis=-1)), seam=[])
    for axis, (points, n_edges) in enumerate(seams):
        xy = project(exact_h, points)
        index = project(inverse, xy)[:, axis]
        def residual(indices):
            line = np.zeros((len(xy), 3))
            line[:, axis], line[:, 2] = 1., -indices
            native = line @ inverse
            return abs((xy * native[:, :2]).sum(1) + native[:, 2]) / np.linalg.norm(native[:, :2], axis=1)
        nearest = np.minimum(residual(np.floor(index)), residual(np.ceil(index)))
        row["seam"].append(dict(axis=axis, distinct_edges=n_edges, nearest_px=stats(nearest),
                                numbered_px=stats(residual(points[:, axis]))))
    return row


def revised(chart, H, support, rgb, sky):
    seed = {k: v for k, v in chart.items() if k != "export_uv"}
    points = np.column_stack(np.where(support)[::-1]) + .5
    changed = resample(seed, H, support, rgb, points)
    return border_filter([changed], sky)[0][0]


def run(job):
    cv2.setNumThreads(1)
    args, entry = job
    src = args.baseline / "original" / entry["id"]
    base = read(src / "case.json")
    image_path = Path(entry["variants"]["original"]["image"])
    assert digest(image_path) == base["source_sha256"] == entry["rgb_sha256"]
    frame = Path(entry["frame"])
    for file, expected in entry["reference_sha256"].items():
        assert digest(frame / file) == expected
    for name in ("charts", "assembly", "oriented-charts"):
        assert digest(src / (name + ".json")) == base[name.replace("-", "_") + "_sha256"]
    assert digest(src / "reconstruction.zip") == base["score"]["pack_sha256"]
    packet, baseline_assembly = read(src / "charts.json"), read(src / "assembly.json")
    check_handoff(packet, src / "source-handoff", entry["rgb_sha256"])
    planes = read(src / "source-handoff/surfaces.json")["planes"]
    candidates = [c for c in packet["charts"] if c["id"] in baseline_assembly["selected"]
                  and c["method"] == "local-atlas-window" and abs(c["normal_camera"][1]) < .67]
    chart = (next(c for c in candidates if c["id"] == args.chart) if args.chart else
             max(candidates, key=lambda c: len(c.get("export_uv", c["cells"]))))
    assert chart["id"] in baseline_assembly["selected"]
    # A retained depth fragment has its own UV footprint on its parent's native mask.
    plane = next(p for p in planes if p["id"] == chart["id"].split("~p")[0])
    image = Image.open(image_path).convert("RGB")
    rgb = np.asarray(image)
    sky = sky_support(image)
    support = chart_support(chart, native_mask(plane, image.size))
    anchor = source_anchor(support)
    gold, owners, faces, details = golden_plane(frame, chart, support)
    transforms, anchor_details = warps(np.asarray(chart["H"]), gold, anchor)
    corners, seams = visible_features(transforms["exact"], owners, faces, support)
    metrics = {name: alignment(H, transforms["exact"], corners, seams) for name, H in transforms.items()}
    evidence = dict(id=entry["id"], source_sha256=entry["rgb_sha256"], reference_sha256=entry["reference_sha256"],
                    baseline_packet_sha256=base["charts_sha256"], baseline_pack_sha256=base["score"]["pack_sha256"],
                    **details, anchor=anchor_details, warps={k: v.tolist() for k, v in transforms.items()},
                    alignment=metrics)
    save(args.out / "measure" / (entry["id"] + ".json"), evidence)
    for arm in args.arm or ():
        proposal = packet
        if arm != "noop":
            changed = revised(chart, transforms[arm], support, rgb, sky)
            proposal = dict(packet, charts=[changed if c["id"] == chart["id"] else c for c in packet["charts"]])
        output = args.out / arm / "original" / entry["id"]
        replay(arm, entry, src, base, baseline_assembly, proposal, planes, rgb, output)


def replay(arm, entry, src, base, baseline_assembly, proposal, planes, rgb, output):
    output.parent.mkdir(parents=True, exist_ok=True)
    # Serializing canonicalizes tuples used internally by the solver.
    with TemporaryDirectory(dir=output.parent) as temporary:
        product = Path(temporary) / "build"
        assemble_arm(proposal, planes, rgb, {}, 2.5, product, save_trace=True)
        output.mkdir(exist_ok=True)
        for path in product.iterdir():
            path.replace(output / path.name)
    assembly = read(output / "assembly.json")
    save(output / "charts.json", proposal)
    if arm == "noop":
        assert assembly == baseline_assembly
        assert decoded_pack(output / "reconstruction.zip") == decoded_pack(src / "reconstruction.zip")
    score, aligned = score_export(entry, output / "reconstruction.zip", assembly)
    save(output / "aligned-placements.json.gz", [[*xyz, block] for xyz, block in sorted(aligned.items())])
    record = dict(base, arm=arm, score=score, stages=dict(base["stages"], selected_charts=len(assembly["selected"]),
                  recorded_joins=len(assembly["joins"]), oriented_charts=len(read(output/"oriented-charts.json")["charts"])),
                  charts_sha256=digest(output/"charts.json"), assembly_sha256=digest(output/"assembly.json"),
                  oriented_charts_sha256=digest(output/"oriented-charts.json"), baseline_charts_sha256=base["charts_sha256"])
    save(output / "case.json", record)
    print(entry["id"], arm, score["geometry"], flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--baseline", required=True, type=Path)
    p.add_argument("--out", required=True, type=Path)
    selection = p.add_mutually_exclusive_group(required=True)
    selection.add_argument("--case")
    selection.add_argument("--fixtures", type=Path, help="Frozen cohort manifest from the earlier perfect-stage replay")
    p.add_argument("--chart", help="Optional selected chart override for a single case")
    p.add_argument("--arm", nargs="+", choices=("identity", "skew", "skew-u", "skew-v",
                                               "center-tilt", "convergence", "exact", "noop"))
    p.add_argument("--workers", type=int, default=1)
    args = p.parse_args()
    by_id = {e["id"]: e for e in read(args.baseline / "fixtures.json")["cases"]}
    entries = read(args.fixtures)["cases"] if args.fixtures else [by_id[args.case]]
    for entry in entries:
        if entry != by_id[entry["id"]]:
            raise ValueError("Frozen fixture mismatch: " + entry["id"])
    if args.chart and args.fixtures:
        p.error("--chart selects a single frame's chart")
    jobs = [(args, e) for e in entries]
    if args.workers == 1:
        for job in jobs:
            run(job)
    else:
        with ProcessPoolExecutor(args.workers) as pool:
            list(pool.map(run, jobs))
    # Permit additional single-case/axis replays in the same run root.
    for arm in args.arm or ():
        cases = sorted(p.parent.name for p in (args.out / arm / "original").glob("*/case.json"))
        save(args.out / arm / "fixtures.json", dict(cases=[by_id[c] for c in cases]))
