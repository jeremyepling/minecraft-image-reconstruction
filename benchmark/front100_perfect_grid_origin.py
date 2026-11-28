"""Benchmark-only single-axis phase measurements on the DeepLSD pilot's two changed charts."""
import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from shutil import copyfile, copytree
from tempfile import TemporaryDirectory

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_score_validation import _native_owners
from benchmark.floating_cloud_replay import check_handoff
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import border_filter, native_mask
from benchmark.floating_selective_replay import assemble_arm
from benchmark.mask_blocks import decoded_pack
from benchmark.full_block_lattice import verify_sprite
from benchmark.shared_corner_rows import sample
from benchmark.expanded_wall_rulers import SAMPLES
from benchmark.mobile_surface_evidence import build_expanded
from engine.floating_sky import sky_support
from benchmark.expanded_wall_rulers import jacobian, reference_chart, resample
from benchmark.front100_deeplsd_replay import choose_axis, refit
from engine.geometry import UNIT, project

CASES = {"front-014-vault-full-noon": "mask-0-wall-0", "front-055-windmill-full-noon": "mask-0"}


def chart_support(chart, mask):
    """Match refit's original native support, including its allowed UV footprint."""
    y, x = np.where(mask)
    cells = chart.get("export_uv", [(c["u"], c["v"]) for c in chart["cells"]])
    allowed = set(map(tuple, cells))
    uv = np.floor(project(np.linalg.inv(chart["H"]), np.column_stack((x, y)) + .5)).astype(int)
    ok = np.fromiter((tuple(p) in allowed for p in uv), bool, count=len(uv))
    support = np.zeros_like(mask)
    support[y[ok], x[ok]] = True
    return support


def number_summary(values):
    q = np.quantile(values, [.1, .5, .9])
    return {k: float(v) for k, v in zip(("p10", "median", "p90"), q, strict=True)}


def phase_measure(entry, chart, plane, axis, plane_key=None):
    frame = Path(entry["frame"])
    for name, expected in entry["reference_sha256"].items():
        if digest(frame / name) != expected:
            raise ValueError("Reference digest mismatch for " + name)
    labels = read(frame / "labels.json")
    pose = read(frame / "camera.json")
    with np.load(frame / "labels.npz") as arrays:
        face_ids = arrays["face_id"]
        _native_owners(labels, face_ids, arrays["depth_z"], pose)
    support = chart_support(chart, native_mask(plane, tuple(pose["image_size"])))
    counts = np.bincount(face_ids[support], minlength=len(labels["faces"])+1)
    planes = defaultdict(list)
    for f in labels["faces"]:
        normal_axis = np.flatnonzero(f["normal_world"]).item()
        depth = f["corners_world"][0][normal_axis]
        planes[(f["direction"], depth)].append(f)
    owners = sorted(((int(sum(counts[f["id"]] for f in faces)), key) for key, faces in planes.items()),
                    reverse=True)
    pixels, key = owners[0] if plane_key is None else next(row for row in owners if row[1] == plane_key)
    faces = planes[key]
    camera = np.array(labels["camera"]["world_to_pixel_homogeneous"])
    kinds = {b["id"]: b.get("geometry_kind", "full_cube") for b in labels["blocks"]}
    H = np.asarray(chart["H"])
    truth, corner_error = reference_chart(faces, kinds, camera)
    inv = np.linalg.inv(H)
    valid_ids = np.zeros(len(counts), dtype=bool)
    valid_ids[[f["id"] for f in faces]] = True
    y, x = np.where(support & valid_ids[face_ids])
    middle = np.array([np.median(x)+.5, np.median(y)+.5])
    chart_uv = project(inv, middle)
    true_uv = project(np.linalg.inv(truth), middle)
    world_to_chart = np.linalg.solve(jacobian(H, chart_uv), jacobian(truth, true_uv))
    # Match image tangent directions as a bijection, then use the chosen index for the entire chart.
    dirs = jacobian(H, chart_uv)
    true_dirs = jacobian(truth, true_uv)
    cosine = abs((dirs / np.linalg.norm(dirs, axis=0)).T @ (true_dirs / np.linalg.norm(true_dirs, axis=0)))
    order = [0, 1] if np.trace(cosine) >= np.trace(cosine[:, ::-1]) else [1, 0]
    across = order[axis]
    axis_world = (0 if faces[0]["normal_world"][2] else 2, 1)[across]
    h, w = face_ids.shape
    t = np.linspace(.15, .85, 9)[:, None]
    locations, heights, pitches, edge_keys = [], [], [], []
    seen = set()
    for f in faces:
        if not counts[f["id"]]:
            continue
        corners = np.asarray(f["corners_world"])
        for i in range(4):
            a, b, c = corners[i], corners[(i+1)%4], corners[(i-1)%4]
            edge_key = tuple(sorted([tuple(a), tuple(b)]))
            if edge_key in seen or a[axis_world] != b[axis_world]:
                continue
            world = a + t*(b-a)
            across_face = c-a

            def to_pixel(points):
                hom = points @ camera[:,:3].T + camera[:,3]
                return hom[:,:2] / hom[:,2,None]

            xy = to_pixel(world)
            inside = np.floor(to_pixel(world + .12*across_face)).astype(int)
            outside = np.floor(to_pixel(world - .12*across_face)).astype(int)
            within = ((inside >= 0) & (outside >= 0) & (inside < [w,h]) & (outside < [w,h])).all(1)
            if not within.any():
                continue
            ix, iy = inside[within].T
            ox, oy = outside[within].T
            ok = ((face_ids[iy,ix] == f["id"]) & valid_ids[face_ids[oy,ox]]
                  & (face_ids[iy,ix] != face_ids[oy,ox]) & support[iy,ix] & support[oy,ox])
            if not ok.any():
                continue
            points = xy[within][ok]
            locations.extend(points)
            heights.extend(world[within][ok,axis_world])
            now = project(inv, points)
            next_edge = project(inv, to_pixel(world + across_face)[within][ok])
            pitches.extend(abs(next_edge[:,axis]-now[:,axis]))
            edge_keys.append(dict(ends=[list(map(int, p)) for p in edge_key], samples=len(points)))
            seen.add(edge_key)
    if not locations:
        raise ValueError("No observed interior seam on chosen axis")
    locations = np.asarray(locations)
    transformed = project(inv, locations)
    def residual(offset, details=False, pitch=1.):
        shifted_line = np.rint((transformed[:,axis] - offset)/pitch)*pitch + offset
        # l_image = H^-T l_chart. Signed perpendicular native-pixel distance to each line.
        line = np.zeros((len(locations),3))
        line[:,axis] = 1.
        line[:,2] = -shifted_line
        image_line = line @ inv
        distance = abs(np.sum(locations*image_line[:,:2], axis=1) + image_line[:,2]) / np.linalg.norm(image_line[:,:2],axis=1)
        blocks = abs(transformed[:,axis]-shifted_line)/pitch
        if details:
            return dict(offset=float(offset), pixels=number_summary(distance), mean_pixels=float(distance.mean()),
                        blocks=number_summary(blocks), within_eighth=float((blocks <= .125).mean()))
        return float(distance.mean())
    # Search a complete period in 0.001-cell increments, independent of decoded placements.
    offsets = np.arange(-500, 500) / 1000.
    best = float(min(offsets, key=residual))
    pitch_summary = number_summary(pitches)
    origin = residual(best, True)
    coherent = (pixels >= .8*int(support.sum()) and .875 <= pitch_summary["p10"]
                and pitch_summary["p90"] <= 1.125 and origin["within_eighth"] >= .8)
    # Diagnostic with a different handoff: fit a common pitch to known, numbered
    # seams, never to a decoded score. Refit the origin on the resulting period.
    numbered = np.asarray(heights) - np.mean(heights)
    pitch = float(abs(np.dot(numbered, transformed[:,axis]-transformed[:,axis].mean()) /
                      np.dot(numbered, numbered)))
    pitch_offset = float(min(offsets*pitch, key=lambda v: residual(v, pitch=pitch)))
    combined = residual(pitch_offset, True, pitch)
    combined["pitch"] = pitch
    return dict(id=entry["id"], chart=chart["id"], axis=axis, pitch_and_phase=combined, true_axis_world="xyz"[axis_world],
                support_pixels=int(support.sum()), background_pixels=int(counts[0]),
                plane_pixels=pixels, plane=list(key), plane_occupancy=pixels/int(support.sum()),
                leading_planes=[dict(plane=list(k), pixels=n) for n,k in owners[:5]],
                surface_ids=sorted({f["surface_id"] for f in faces if counts[f["id"]]}),
                reference_corner_max_pixels=corner_error, chart_axis_cosines=cosine[np.arange(2),order].tolist(),
                chosen_axis_pitch_per_true_block=pitch_summary, center_world_to_chart=world_to_chart.tolist(),
                independent_edges=len(edge_keys), samples=len(locations), baseline=residual(0, True),
                deeplsd=residual(.5, True), best_reference_fit=origin, coherent_single_phase=bool(coherent),
                seam_edges=edge_keys)


def verify_control(folder, entry):
    row = read(folder / "case.json")
    if (row["id"] != entry["id"] or row["source_sha256"] != entry["rgb_sha256"]
            or row["score"]["reference_sha256"] != entry["reference_sha256"]):
        raise ValueError("Mismatched receipt for "+entry["id"])
    for name in ("charts", "assembly", "oriented-charts"):
        if digest(folder/(name+".json")) != row[name.replace("-", "_")+"_sha256"]:
            raise ValueError("Mismatched "+name+" receipt")
    if digest(folder/"reconstruction.zip") != row["score"]["pack_sha256"]:
        raise ValueError("Mismatched export receipt")
    return row


def exact_lattice(entry, chart, plane, measurement, rgb, sky, arm):
    """Replace one chart with the integer lattice of its dominant first-hit plane."""
    frame = Path(entry["frame"])
    labels = read(frame/"labels.json")
    with np.load(frame/"labels.npz") as evidence:
        owners = evidence["face_id"]
    kinds = {b["id"]: b.get("geometry_kind", "full_cube") for b in labels["blocks"]}
    direction, depth = measurement["plane"]
    faces = [f for f in labels["faces"] if f["direction"] == direction and
             f["corners_world"][0][np.flatnonzero(f["normal_world"]).item()] == depth]
    true_h, error = reference_chart(faces, kinds, np.asarray(labels["camera"]["world_to_pixel_homogeneous"]))
    native = native_mask(plane, rgb.shape[1::-1])
    support = chart_support(chart, native)
    selected = support & np.isin(owners, [f["id"] for f in faces])
    y, x = np.where(selected)
    anchor = np.array([np.median(x)+.5, np.median(y)+.5])
    source_h = np.asarray(chart["H"])
    source_uv = project(np.linalg.inv(source_h), anchor)
    true_uv = project(np.linalg.inv(true_h), anchor)
    source_j = jacobian(source_h, source_uv)
    true_j = jacobian(true_h, true_uv)
    cosine = (source_j / np.linalg.norm(source_j, axis=0)).T @ (true_j / np.linalg.norm(true_j, axis=0))
    order = [0,1] if np.trace(abs(cosine)) >= np.trace(abs(cosine[:,::-1])) else [1,0]
    # Signed permutation and integer translation keep the native lattice exact
    # while using the incumbent's axis directions and a nearby UV numbering.
    coordinate = np.zeros((3,3))
    for c, world in enumerate(order):
        coordinate[world,c] = np.sign(cosine[c,world])
    coordinate[2,2] = 1.
    coordinate[:2,2] = np.rint(true_uv - coordinate[:2,:2] @ source_uv)
    H = true_h @ coordinate
    original_plane_pixels = int(selected.sum())
    if arm == "lattice-whole-visible-wall":
        # Include only the connected recorded surface(s) actually intersecting
        # the dominant plane of this chart, never a hidden or unrelated coplanar wall.
        visible_surface_ids = measurement["surface_ids"]
        faces = [f for f in faces if f["surface_id"] in visible_surface_ids]
        selected = np.isin(owners, [f["id"] for f in faces])
    counts = np.bincount(owners[selected], minlength=len(labels["faces"])+1)
    matched = [f for f in faces if counts[f["id"]]]
    cells = {}
    for f in matched:
        uv = project(np.linalg.inv(H), np.asarray(f["corners_px"]))
        boundary = np.rint(uv).astype(int)
        np.testing.assert_allclose(uv, boundary, atol=1.e-7)
        cell = tuple(boundary.min(0))
        if cell in cells or not np.array_equal(boundary.max(0)-boundary.min(0), [1,1]):
            raise ValueError("Exact face corners do not define distinct unit cells")
        cells[cell] = f
    seed = {k:v for k,v in chart.items() if k != "export_uv"}
    scope = support if arm == "lattice" else selected
    if arm in ("lattice-visible-cells", "lattice-whole-visible-wall"):
        # Only first-hit cells with >=1 native pixel in the original source footprint.
        # Bypass the occupancy rule; preserve the ordinary screenshot atlas lookup below.
        emitted = []
        for uv, f in sorted(cells.items()):
            quad = project(H, UNIT + uv)
            hit = verify_sprite(rgb, quad[[3,2,1,0]])
            covered = sample(scope, project(H,SAMPLES+uv), 1).mean()
            emitted.append(dict(u=int(uv[0]), v=int(uv[1]), block_id=hit[0] if hit else "smooth_stone",
                                confidence=hit[2] if hit else 0., fallback=hit is None, mask_coverage=float(covered)))
        result = dict(seed, H=H.tolist(), cells=emitted,
                      confidence=float(np.mean([c["confidence"] for c in emitted])) if emitted else 0.)
    else:
        y, x = np.where(scope)
        threshold = .55 if arm == "lattice-owned-55" else .78
        result = resample(seed, H, scope, rgb, np.column_stack((x,y))+.5, min_coverage=threshold)
    result, drops = border_filter([result], sky)
    audited = dict(plane=measurement["plane"], most_visible_plane_pixels=original_plane_pixels,
                   original_support_pixels=int(support.sum()), supplied_pixels=int(scope.sum()),
                   matched_faces=len(matched), reference_corner_max_pixels=error, axis_assignment=order,
                   integer_chart_transform=coordinate.tolist(), pre_border_cells=len(result[0]["cells"]),
                   border_drops=drops, visible_owners=[
                       dict(uv=[int(n) for n in uv], world=f["xyz_world"], face_id=f["id"],
                            support_pixels=int(counts[f["id"]])) for uv,f in sorted(cells.items())])
    return result[0], audited


def materialize(job):
    args, e, arm = job
    cv2.setNumThreads(1)
    cid = e["id"]
    src = args.baseline / "original" / cid
    row = verify_control(src, e)
    target = CASES[cid]
    measurement = read(args.out / "measure" / (cid+".json"))
    axis = measurement["axis"]
    packet = read(src/"charts.json")
    check_handoff(packet, src/"source-handoff", e["rgb_sha256"])
    planes = read(src/"source-handoff/surfaces.json")["planes"]
    plane = next(c for c in planes if c["id"] == target)
    chart = next(c for c in packet["charts"] if c["id"] == target)
    image_path = Path(e["variants"]["original"]["image"])
    if digest(image_path) != e["rgb_sha256"]:
        raise ValueError("Mismatched source image")
    image = Image.open(image_path).convert("RGB")
    sky = sky_support(image)
    rgb = np.asarray(image)
    details = {}
    if arm.startswith("lattice"):
        revised, details = exact_lattice(e, chart, plane, measurement, rgb, sky, arm)
        pitch = offset = None
    elif arm in ("identity", "half", "origin"):
        offset = {"identity": 0., "half": .5, "origin": measurement["best_reference_fit"]["offset"]}[arm]
        revised = refit(chart, axis, plane, rgb, sky, offset)
        pitch = 1.
    elif arm in ("pitch-origin", "pitch-mask", "origin-mask", "identity-mask", "half-mask", "identity-55"):
        # Isolate the downstream footprint gate. Its real bypass uses the full
        # existing predicted native surface mask and keeps the same atlas, sky and assembly.
        pitch = measurement["pitch_and_phase"]["pitch"] if arm.startswith("pitch") else 1.
        offset = (measurement["pitch_and_phase"]["offset"] if arm.startswith("pitch") else
                  measurement["best_reference_fit"]["offset"] if arm.startswith("origin") else
                  .5 if arm.startswith("half") else 0.)
        transform = np.eye(3)
        transform[axis,axis] = pitch
        transform[axis,2] = offset
        support = native_mask(plane, image.size)
        if not arm.endswith("-mask"):
            support = chart_support(chart, support)
        y, x = np.where(support)
        seed = {k:v for k,v in chart.items() if k != "export_uv"}
        revised = resample(seed, np.asarray(chart["H"]) @ transform, support, rgb,
                           np.column_stack((x,y)) + .5, min_coverage=.55 if arm == "identity-55" else .78)
        revised = border_filter([revised], sky)[0][0]
    else:
        raise ValueError(arm)
    proposal = dict(packet, charts=[revised if c["id"] == target else c for c in packet["charts"]])
    dst = args.out/arm/"original"/cid
    dst.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=dst.parent) as temporary:
        product = Path(temporary)/"build"
        assemble_arm(proposal, planes, rgb, {}, 2.5, product, save_trace=True)
        copytree(product, dst, dirs_exist_ok=True)
    assembly = read(dst/"assembly.json")
    save(dst/"charts.json", proposal)
    score, aligned = score_export(e, dst/"reconstruction.zip", assembly)
    save(dst/"aligned-placements.json.gz", [[*xyz,b] for xyz,b in sorted(aligned.items())])
    controls = {}
    if arm in ("identity", "half"):
        archived = args.line/("identity-resample" if arm == "identity" else "replay")/"original"/cid
        verify_control(archived, e)
        if (digest(archived/"charts.json") != digest(dst/"charts.json") or
                read(archived/"assembly.json") != assembly or
                read(archived/"aligned-placements.json.gz") != read(dst/"aligned-placements.json.gz") or
                decoded_pack(archived/"reconstruction.zip") != decoded_pack(dst/"reconstruction.zip")):
            raise ValueError("Rebuilt resampler control differs from archive")
        controls["archived_chart_sha256"] = digest(archived/"charts.json")
        controls["archived_pack_sha256"] = digest(archived/"reconstruction.zip")
    noop = args.line/"replay/original"/cid/"noop"
    if (read(noop/"assembly.json") != read(src/"assembly.json") or
            decoded_pack(noop/"reconstruction.zip") != decoded_pack(src/"reconstruction.zip")):
        raise ValueError("Archived no-op differs from baseline")
    stages = dict(row["stages"], selected_charts=len(assembly["selected"]),
                  recorded_joins=len(assembly["joins"]),
                  oriented_charts=len(read(dst/"oriented-charts.json")["charts"]))
    record = dict(row, stages=stages, score=score, changed=[target], arm=arm, phase=offset,
                  pitch=pitch, occupancy_threshold=.55 if arm.endswith("-55") else .78, baseline_chart_sha256=row["charts_sha256"], noop_parity=True, **controls,
                  charts_sha256=digest(dst/"charts.json"), assembly_sha256=digest(dst/"assembly.json"),
                  oriented_charts_sha256=digest(dst/"oriented-charts.json"))
    save(dst/"case.json", record)
    if details:
        save(dst/"lattice.json", details)
    copytree(src/"source-handoff", dst/"source-handoff", dirs_exist_ok=True)
    build_expanded(dst, image_path, record, assembly)
    print(cid, arm, score["geometry"]["strict"], flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ["fixtures", "baseline", "line", "out"]:
        p.add_argument("--"+key, type=Path, required=True)
    p.add_argument("--arms", nargs="+", choices=["identity","half","origin","pitch-origin","pitch-mask","origin-mask","identity-mask","half-mask","lattice","lattice-owned","lattice-visible-cells","lattice-whole-visible-wall","lattice-owned-55","identity-55"])
    p.add_argument("--workers", type=int, default=4)
    args = p.parse_args()
    fixtures = read(args.fixtures)
    eligible = []
    for e in fixtures["cases"]:
        cid = e["id"]
        src = args.baseline / "original" / cid
        row = verify_control(src, e)
        if digest(Path(e["variants"]["original"]["image"])) != e["rgb_sha256"]:
            raise ValueError("Mismatched source image")
        packet = read(src/"charts.json")
        check_handoff(packet, src/"source-handoff", e["rgb_sha256"])
        planes = {c["id"]:c for c in read(src/"source-handoff/surfaces.json")["planes"]}
        archived = args.line/"replay/original"/cid
        archived_audit = read(archived/"evidence.json")
        archived_row = verify_control(archived, e)
        field_record = read(args.line/"fields/manifest.json")["fields"][cid]
        field_file = args.line/"fields"/field_record["file"]
        if field_record["source_sha256"] != e["rgb_sha256"] or digest(field_file) != field_record["sha256"]:
            raise ValueError("Mismatched DeepLSD field")
        with np.load(field_file) as field:
            distance = field["distance"].astype(np.float32)
        audit = {}
        for c in packet["charts"]:
            if (c["id"] in planes and c["method"] == "local-atlas-window"
                    and abs(c["normal_camera"][1]) < .67 and len(c["cells"]) >= 24):
                chosen, offers = choose_axis(c, distance)
                audit[c["id"]] = dict(chosen=chosen, offers=offers)
        if audit != archived_audit:
            raise ValueError("DeepLSD axis/offer mismatch")
        active = sorted(k for k,v in audit.items() if v["chosen"])
        if active != ([CASES[cid]] if cid in CASES else []):
            raise ValueError("Unexpected activation")
        baseline_pack = decoded_pack(src/"reconstruction.zip")
        if (read(archived/"noop/assembly.json") != read(src/"assembly.json") or
                decoded_pack(archived/"noop/reconstruction.zip") != baseline_pack):
            raise ValueError("No-op parity failure")
        if not active and (read(archived/"charts.json") != packet or
                read(archived/"assembly.json") != read(src/"assembly.json") or
                decoded_pack(archived/"reconstruction.zip") != baseline_pack):
            raise ValueError("Archived inactive handoff changed")
        eligible.append(dict(id=cid, active=active, evidence=audit, source_sha256=e["rgb_sha256"],
                             field_sha256=field_record["sha256"], baseline_charts_sha256=row["charts_sha256"],
                             baseline_pack_sha256=row["score"]["pack_sha256"],
                             archived_pack_sha256=archived_row["score"]["pack_sha256"],
                             archived_noop_parity=True, carry_forward=not active))
        if not active:
            continue
        target = active[0]
        chart = next(c for c in packet["charts"] if c["id"] == target)
        plane = planes[target]
        chosen = audit[target]["chosen"]
        measurement = phase_measure(e, chart, plane, chosen["axis"])
        measurement["secondary_planes"] = []
        for extra in measurement["leading_planes"][1:]:
            if extra["pixels"]/measurement["support_pixels"] < .05 or extra["plane"][0] in ("down", "up"):
                continue
            comparison = phase_measure(e, chart, plane, chosen["axis"], tuple(extra["plane"]))
            measurement["secondary_planes"].append({k:v for k,v in comparison.items() if k != "seam_edges"})
        save(args.out/"measure"/(cid+".json"), measurement)
        print(cid, measurement["best_reference_fit"], measurement["pitch_and_phase"], flush=True)
    save(args.out/"eligibility.json", dict(fixtures_sha256=digest(args.fixtures), cases=eligible))
    if args.arms:
        jobs = []
        for arm in args.arms:
            destination = args.out/arm
            destination.mkdir(parents=True, exist_ok=True)
            copyfile(args.fixtures, destination/"fixtures.json")
            jobs.extend((args, e, arm) for e in fixtures["cases"] if e["id"] in CASES)
        with ProcessPoolExecutor(args.workers) as pool:
            list(pool.map(materialize, jobs))


if __name__ == "__main__":
    main()
