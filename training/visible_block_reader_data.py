"""First-visible training supervision and screenshot-only whole-wall reader inputs."""
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

import cv2
import numpy as np

from engine.geometry import UNIT, project


SIZE = 64
SEED = 734091
MAX_DIM = 48


def read(path):
    return json.loads(path.read_bytes())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    tmp.replace(path)


def capture_rows(root, allow_partial=False):
    """Verify admission and freeze partitions before reading any per-view supervision."""
    if (root / "grid-manifest.json").exists():
        plan = root / "grid-manifest.json"
        audit = root / "verification-summary.json"
        rows = read(plan)["frames"]
        verification = read(audit)
        if len(rows) != verification["frames"] or verification["frames"] != 144:
            raise ValueError(f"Expected verified 144-frame curriculum at {root}")
        admitted = {row["id"] for row in rows}
    else:
        plan = root / "plan.json"
        audit = root / "audit.json"
        plan_data, check = read(plan), read(audit)
        rows = [view for batch in plan_data["batches"] for view in batch]
        if (check["plan_sha256"] != sha(plan) or check["valid_frames"] <= 0
                or check["failed"] or check["layouts_in_multiple_splits"] or check["families_in_multiple_splits"]):
            raise ValueError(f"Valid native admission audit required at {audit}")
        admitted = {file.parent.name for file in (root/"frames").glob("*/frame.json")}
        known = {r["id"]: r for r in rows}
        if (admitted - known.keys() or len(admitted) != check["frames_checked"]
                or len(admitted) != check["valid_frames"] or len(rows) != check["expected_frames"]
                or Counter(known[f]["split"] for f in admitted) != check["by_split"]):
            raise ValueError(f"Admitted set changed since {audit}; refresh the independent audit")
        if not allow_partial and len(admitted) != len(rows):
            raise ValueError(f"Complete native admission audit required at {audit}; use --allow-partial for a prefix")
    families = {}
    for row in rows:
        if families.setdefault(row["family"], row["split"]) != row["split"]:
            raise ValueError("Family crosses splits")
    selected = [r for r in rows if r["split"] in ("train", "validation") and r["id"] in admitted]
    return selected, dict(path=str(root.resolve()), plan_sha256=sha(plan), audit_sha256=sha(audit),
                          families=families, planned_count=len(rows), development_frame_count=len(selected))


def rgb_regions(rgb):
    """Source-only color components for supervised examples without calibrated baseline packets."""
    height, width = rgb.shape[:2]
    small = cv2.resize(rgb, (width // 6, height // 6), interpolation=cv2.INTER_AREA)
    small = cv2.medianBlur(small, 5).astype(np.int16)
    sky = np.minimum(abs(small - small[:, :1]).max(2), abs(small - small[:, -1:]).max(2)) < 11
    visible = (~sky).astype(np.uint8)
    lab = cv2.cvtColor(small.astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.int16)
    pools = [visible]
    # Connected near-colour support in Lab preserves walls with repeated texture.
    for y in range(8, len(small), 13):
        for x in range(8, small.shape[1], 15):
            if visible[y, x]:
                distance = np.abs(lab - lab[y, x])
                pools.append((visible & (distance[..., 0] < 19) & (distance[..., 1:].max(2) < 12)).astype(np.uint8))
    chosen = []
    for pool in pools:
        n, ids, stats, _ = cv2.connectedComponentsWithStats(pool, 8)
        for i in np.argsort(-stats[1:, cv2.CC_STAT_AREA])[:3] + 1:
            if stats[i, cv2.CC_STAT_AREA] < 70 or min(stats[i, 2:4]) < 4:
                continue
            mask = ids == i
            if any(np.count_nonzero(mask & other) >= .80 * np.count_nonzero(mask | other) for other in chosen):
                continue
            chosen.append(mask)
            yield cv2.resize(mask.astype(np.uint8), (width, height), interpolation=cv2.INTER_NEAREST).astype(bool)
            if len(chosen) >= 12:
                return


def tensor_inputs(rgb, mask):
    ys, xs = np.nonzero(mask)
    if len(xs) < 128:
        return None
    lo = np.array([xs.min(), ys.min()])
    hi = np.array([xs.max()+1, ys.max()+1])
    span = hi - lo
    if span.min() < 4:
        return None
    x, y = lo
    r, b = hi
    # Preserve source context and native texels separately, as in the historical wide ruler.
    def view(image, alpha):
        color = cv2.resize(image, (SIZE, SIZE), interpolation=cv2.INTER_AREA)
        support = cv2.resize(alpha.astype(np.uint8)*255, (SIZE, SIZE), interpolation=cv2.INTER_AREA)
        return np.dstack([color, support])
    global_view = view(rgb, mask)
    crop_view = view(rgb[y:b, x:r], mask[y:b, x:r])
    patches = []
    for point in ((.25, .25), (.75, .25), (.25, .75), (.75, .75)):
        query = lo + point * span
        j = np.argmin((xs[::8] - query[0])**2 + (ys[::8] - query[1])**2) * 8
        center = (float(xs[j]), float(ys[j]))
        chip = cv2.getRectSubPix(rgb, (32, 32), center)
        patches.append(chip)
    detail = np.vstack((np.hstack(patches[:2]), np.hstack(patches[2:])))
    return np.concatenate((global_view, crop_view, detail), axis=2), lo, span


def load_supervision(folder, row):
    record = read(folder / "frame.json")
    if "frame_sha256" in row and sha(folder / "frame.json") != row["frame_sha256"]:
        raise ValueError(f"Frame receipt changed at {folder}")
    if any(row[k] != record[k] for k in ("id", "family", "split")):
        raise ValueError(f"Capture partition differs at {folder}")
    for name in ("rgb.png", "labels.json", "labels.npz"):
        if sha(folder / name) != record["files"][name]:
            raise ValueError(f"Capture digest mismatch at {folder/name}")
    rgb = cv2.cvtColor(cv2.imread(str(folder / "rgb.png")), cv2.COLOR_BGR2RGB)
    labels = read(folder / "labels.json")
    kinds = {b["id"]: b.get("geometry_kind", "full_cube") for b in labels["blocks"]}
    faces = {f["id"]: f for f in labels["faces"]}
    with np.load(folder / "labels.npz", allow_pickle=False) as data:
        owner = data["face_id"]
    groups = {}
    for fid, face in faces.items():
        if face["direction"] in ("up", "down") or kinds[face["block"]] != "full_cube":
            continue
        axis = 0 if face["normal_world"][0] else 2
        groups[fid] = (axis, face["direction"], face["corners_world"][0][axis])
    return rgb, (owner, faces, groups), record["files"]


def targets(mask, lo, span, truth):
    owner, faces, groups = truth
    hits = np.bincount(owner[mask].astype(np.int32))
    planes = Counter()
    group_faces = defaultdict(list)
    for fid in np.flatnonzero(hits):
        if fid in groups:
            planes[groups[fid]] += int(hits[fid])
            group_faces[groups[fid]].append(fid)
    dims = np.ones(2, np.float32)
    corners = UNIT.copy().astype("float32")
    support = np.full((SIZE, SIZE), -1, np.float32)
    if not planes:
        return dims, corners, support, 0.
    group, pixels = planes.most_common(1)[0]
    fids = group_faces[group]
    if pixels < .60 * hits.sum():
        return dims, corners, support, 0.
    h_axis = 2 - group[0]
    xyz = np.array([faces[f]["xyz_world"] for f in fids])
    uv = xyz[:, [h_axis, 1]]
    minimum = uv.min(0)
    dims = np.ptp(uv, axis=0) + 1
    if dims.max() > MAX_DIM:
        return np.ones(2, np.float32), corners, support, 0.
    # A single photographed full-cube face fixes the homography of its physical plane.
    face = faces[max(fids, key=lambda fid: hits[fid])]
    src = np.float32(np.array(face["corners_world"])[:, [h_axis, 1]] - minimum)
    h = cv2.getPerspectiveTransform(src, np.float32(face["corners_px"]))
    quad = project(h, UNIT * dims)
    if np.mean(quad[[1, 2], 0]) < np.mean(quad[[0, 3], 0]):
        quad = quad[[1, 0, 3, 2]]
    if np.mean(quad[[2, 3], 1]) < np.mean(quad[[0, 1], 1]):
        quad = quad[[3, 2, 1, 0]]
    corners = (quad - lo) / span
    if not np.isfinite(corners).all() or np.max(np.abs(corners - UNIT)) > 1.5:
        return dims.astype("float32"), UNIT.astype("float32"), support, 0.
    x, y = lo
    r, b = lo + span
    cropped = owner[y:b, x:r]
    inside = mask[y:b, x:r]
    known = inside & (cropped > 0)
    positive = np.isin(cropped, fids) & known
    def average(a):
        return cv2.resize(a.astype(np.float32), (SIZE, SIZE), interpolation=cv2.INTER_AREA)
    weight = average(known)
    support = np.where(weight >= .5, average(positive) / np.maximum(weight, 1e-6), -1)
    return dims.astype("float32"), corners.astype("float32"), support, 1.

