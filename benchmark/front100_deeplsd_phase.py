"""Measure which image cue prefers visible block seams over a half-block offset."""
import argparse
import hashlib
import json
from pathlib import Path

import cv2
import numpy as np


def classical_fields(gray):
    segments = cv2.createLineSegmentDetector(cv2.LSD_REFINE_STD).detect(gray)[0]
    lines = np.zeros_like(gray)
    if segments is not None:
        for x1, y1, x2, y2 in segments[:, 0].round().astype(int):
            cv2.line(lines, (x1, y1), (x2, y2), 255, 1)
    canny = cv2.Canny(gray, 50, 150, L2gradient=True)
    return {name: cv2.distanceTransform((image == 0).astype(np.uint8), cv2.DIST_L2, cv2.DIST_MASK_PRECISE)
            for name, image in [("lsd", lines), ("canny", canny)]}


def projected_samples(face, edge, transform):
    corners = np.array(face["corners_world"], dtype=float)
    first, second, opposite = corners[edge], corners[(edge + 1) % 4], corners[(edge - 1) % 4]
    world = first + np.linspace(.2, .8, 11)[:, None] * (second - first)
    inward = opposite - first

    def project(offset):
        p = (world + offset * inward) @ transform[:, :3].T + transform[:, 3]
        return np.rint(p[:, :2] / p[:, 2, None] - .5).astype(int)

    return {offset: project(offset) for offset in [0., .5, .15, -.15]}


def evaluate(frame, fields):
    meta = json.loads((frame / "labels.json").read_text())
    front = np.load(frame / "labels.npz")["face_id"]
    faces = meta["faces"]
    surfaces = np.zeros(max(f["id"] for f in faces) + 1, int)
    for f in faces:
        surfaces[f["id"]] = f["surface_id"]
    transform = np.array(meta["camera"]["world_to_pixel_homogeneous"])
    counts = {name: dict(win=0, tie=0, lose=0) for name in fields}
    for face in faces:
        for edge in range(4):
            xy = projected_samples(face, edge, transform)
            if any(((p < 0) | (p >= [front.shape[1], front.shape[0]])).any() for p in xy.values()):
                continue
            inside = front[tuple(xy[.15].T[::-1])]
            outside = front[tuple(xy[-.15].T[::-1])]
            middle = front[tuple(xy[.5].T[::-1])]
            valid = ((inside == face["id"]) & (middle == face["id"]) &
                     (outside != 0) & (outside != inside) & (surfaces[outside] == face["surface_id"]))
            # Exclude tiny or partly occluded strips and require most samples on a shared seam.
            if valid.sum() < 8 or np.median(np.linalg.norm(xy[.5] - xy[0.], axis=1)) < 4:
                continue
            for name, field in fields.items():
                seam = field[tuple(xy[0.][valid].T[::-1])]
                middle_value = field[tuple(xy[.5][valid].T[::-1])]
                # Use each cue's mean proximity within the DeepLSD five-pixel field radius.
                delta = np.minimum(middle_value, 5.).mean() - np.minimum(seam, 5.).mean()
                counts[name]["win" if delta > .1 else "lose" if delta < -.1 else "tie"] += 1
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ["fixtures", "fields", "out"]:
        parser.add_argument("--" + key, type=Path, required=True)
    args = parser.parse_args()
    results = []
    for case in json.loads(args.fixtures.read_text())["cases"]:
        frame = Path(case["frame"])
        for file, expected in case["reference_sha256"].items():
            if hashlib.sha256((frame / file).read_bytes()).hexdigest() != expected:
                raise ValueError(file)
        fields = classical_fields(cv2.imread(str(frame / "rgb.png"), cv2.IMREAD_GRAYSCALE))
        fields["deeplsd"] = np.load(args.fields / (case["id"] + ".npz"))["distance"].astype(np.float32)
        rows = evaluate(frame, fields)
        results.append(dict(id=case["id"], split=case["split"], methods=rows))
        print(case["id"], rows, flush=True)
    args.out.write_text(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
