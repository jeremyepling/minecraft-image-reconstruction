"""Generate native screenshot crops with first-hit supervision for internal wall seams."""
import argparse
import hashlib
import json
from pathlib import Path

import cv2
import numpy as np


SIZE = 64
SEED = 734091
COHORTS = ("noon", "morning-full", "afternoon-full", "new-layouts", "additional-views")
TRANSFER = {"twinspire", "cloister", "arcbridge", "steppedhall", "watchpost"}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def write(path, obj):
    path.write_text(json.dumps(obj, indent=2) + "\n", encoding="utf8")


def fixtures(bank):
    split_map = {c["family"]: c["split"] for c in read(bank / "noon/fixtures.json")["cases"]}
    assert not TRANSFER.intersection(split_map)
    for cohort in COHORTS:
        path = bank / cohort / "fixtures.json"
        manifest_hash = sha(path)
        for case in read(path)["cases"]:
            if cohort in ("new-layouts", "additional-views"):
                if case["family"] not in TRANSFER:
                    continue
                split = "transfer"
            else:
                split = split_map[case["family"]]
                if cohort != "noon" and split != "test":
                    continue
            yield cohort, split, case, manifest_hash


def build_labels(case):
    frame = Path(case["frame"])
    for filename, expected in {"rgb.png": case["rgb_sha256"], **case["reference_sha256"]}.items():
        if sha(frame / filename) != expected:
            raise ValueError(f"Fixture digest mismatch for {frame / filename}")
    faces = read(frame / "labels.json")["faces"]
    with np.load(frame / "labels.npz") as maps:
        owner = maps["face_id"].astype(np.int32)
    rgb = cv2.cvtColor(cv2.imread(str(frame / "rgb.png")), cv2.COLOR_BGR2RGB)
    n = max(f["id"] for f in faces) + 1
    directions = np.zeros(n, np.uint8)
    xyz = np.zeros((n, 3), np.int32)
    visible_corners = []
    for face in faces:
        direction = face["direction"]
        if direction in ("up", "down"):
            continue
        fid = face["id"]
        directions[fid] = ("north", "south", "west", "east").index(direction) + 1
        xyz[fid] = face["xyz_world"]
        for vertex, visible in zip(face["corners_px"], face["corner_visible"]):
            if visible:
                visible_corners.append(vertex)
    h, w = owner.shape
    seam = np.zeros((h, w, 2), np.uint8)
    unsafe = np.zeros((h, w), np.uint8)
    for dy, dx in ((0, 1), (1, 0)):
        a, b = owner[:h-dy, :w-dx], owner[dy:, dx:]
        yy, xx = np.nonzero(a != b)
        left, right = a[yy, xx], b[yy, xx]
        delta = np.abs(xyz[left] - xyz[right])
        # Equal normals and one unit difference tangent to their shared plane.
        same_plane = (directions[left] != 0) & (directions[left] == directions[right])
        normal_offset = np.where(directions[left] <= 2, delta[:, 2], delta[:, 0])
        physical = same_plane & (normal_offset == 0) & (delta.sum(1) == 1)
        horizontal = (delta[:, 1] == 1)
        for axis, selected in enumerate((physical & horizontal, physical & ~horizontal)):
            seam[yy[selected], xx[selected], axis] = 1
            seam[yy[selected]+dy, xx[selected]+dx, axis] = 1
        unsafe[yy[~physical], xx[~physical]] = 1
        unsafe[yy[~physical]+dy, xx[~physical]+dx] = 1
    support = directions[owner] != 0
    valid = support & (cv2.dilate(unsafe, np.ones((5, 5), np.uint8)) == 0)
    corners = np.zeros((h, w), np.uint8)
    near = cv2.dilate(seam, np.ones((5, 5), np.uint8)).all(2)
    for x, y in np.unique(np.floor(visible_corners).astype(int).reshape(-1, 2), axis=0):
        if 0 <= x < w and 0 <= y < h and valid[y, x] and near[y, x]:
            cv2.circle(corners, (x, y), 2, 1, -1)
    dense = seam[..., 0] | (seam[..., 1] << 1) | (corners << 2) | (valid.astype(np.uint8) << 3)
    return rgb, dense


def sample(rgb, dense, count, seed):
    rng = np.random.default_rng(seed)
    valid = (dense & 8) != 0
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    edge = cv2.Canny(gray, 35, 90) != 0
    # Include real masonry/texture gradients and wall-to-unknown transitions.
    masks = ((dense & 4 != 0), ((dense & 3 != 0) & valid), (edge & (dense & 7 == 0) & valid),
             valid, cv2.dilate(valid.astype(np.uint8), np.ones((21, 21), np.uint8)).astype(bool) & ~valid)
    origins = set()
    pools = [np.argwhere(mask) for mask in masks]
    while len(origins) < count:
        pool = pools[len(origins) % len(pools)]
        if not len(pool):
            pool = pools[3]
        center = pool[rng.integers(len(pool))] + rng.integers(-20, 21, size=2)
        y, x = np.clip(center - SIZE//2, 0, np.array(dense.shape) - SIZE)
        origins.add((int(y), int(x)))
    coords = np.asarray(sorted(origins), dtype=np.int16)
    return coords, np.stack([rgb[y:y+SIZE, x:x+SIZE] for y,x in coords]), np.stack(
        [dense[y:y+SIZE, x:x+SIZE] for y,x in coords])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bank", type=Path)
    p.add_argument("out", type=Path)
    a = p.parse_args()
    cv2.setNumThreads(1)
    cache = a.out / "crops"
    cache.mkdir(parents=True, exist_ok=True)
    entries = []
    for cohort, split, case, manifest in fixtures(a.bank):
        count = 352 if split == "train" else 64
        file = cache / (case["id"] + ".npz")
        seed = SEED + int(case["rgb_sha256"][:8], 16)
        if not file.is_file():
            rgb, labels = build_labels(case)
            coords, patches, targets = sample(rgb, labels, count, seed)
            np.savez(file, coords=coords, rgb=patches, labels=targets)
        entries.append(dict(id=case["id"], cohort=cohort, family=case["family"], split=split, crops=count,
                            source=case["rgb_sha256"], reference=case["reference_sha256"], fixtures=manifest,
                            crop_archive_sha256=sha(file)))
        if len(entries) % 20 == 0:
            print("frames", len(entries), flush=True)
    write(a.out / "manifest.json", entries)


if __name__ == "__main__":
    main()
