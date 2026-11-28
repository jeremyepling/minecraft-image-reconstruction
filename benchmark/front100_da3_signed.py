"""Evaluate short-range depth ordering across separately visible parallel walls."""
import argparse
import json
from pathlib import Path
import cv2
import numpy as np


def evaluate(entry, v2_path, da3_path):
    frame = Path(entry["frame"])
    faces = json.loads((frame / "labels.json").read_text())["faces"]
    with np.load(frame / "labels.npz") as raster:
        ids, z = raster["face_id"], raster["depth_z"]
    surface = np.zeros(len(faces)+1, dtype=np.int32)
    direction = np.full(len(faces)+1, -1, dtype=np.int8)
    names = ["east", "west", "south", "north"]
    for f in faces:
        surface[f["id"]] = f["surface_id"]
        if f["direction"] in names:
            direction[f["id"]] = names.index(f["direction"])
    fields = []
    for path in (v2_path, da3_path):
        with np.load(path) as data:
            # Match candidate's native handoff lattice before sampling the source image.
            field = data["value"]
            if fields:
                field = cv2.resize(field, lattice)
            else:
                lattice = field.shape[::-1]
            fields.append(cv2.resize(field, z.shape[::-1]))
    samples = []
    for dy, dx in [(0,8),(8,0)]:
        first = np.s_[:z.shape[0]-dy:2, :z.shape[1]-dx:2]
        second = np.s_[dy::2, dx::2]
        a, b = ids[first], ids[second]
        s1, s2 = surface[a], surface[b]
        gap = z[second] - z[first]
        valid = ((direction[a] >= 0) & (direction[a] == direction[b]) & (s1 != s2) &
                 np.isfinite(gap) & (np.abs(gap) >= 0.5))
        pair = np.sort(np.stack([s1[valid], s2[valid]], axis=1), axis=1)
        correct = [(np.sign(field[first][valid] - field[second][valid]) == np.sign(gap[valid]))
                   for field in fields]
        samples.append(np.column_stack([pair,*correct]))
    pairs = np.concatenate(samples)
    keys, groups = np.unique(pairs[:,:2], axis=0, return_inverse=True)
    counts = np.bincount(groups)
    row = dict(id=entry["id"], split=entry["split"], samples=len(pairs), surface_pairs=len(keys))
    for i, model in enumerate(["v2","da3"]):
        correct = pairs[:,2+i]
        majorities = np.bincount(groups, weights=correct) > counts/2
        row[model] = dict(correct=int(correct.sum()), majority_correct_pairs=int(majorities.sum()))
    return row


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("fixtures","donor","predictions","out"):
        p.add_argument(name,type=Path)
    args=p.parse_args()
    rows=[]
    for entry in json.loads(args.fixtures.read_text())["cases"]:
        marker=entry["id"]
        rows.append(evaluate(entry, args.donor/"original"/marker/"fields/depth.npz", args.predictions/(marker+".npz")))
    args.out.write_text(json.dumps(dict(protocol="8px horizontal and vertical pairs sampled every 2px; same vertical face direction, distinct visible surface IDs, absolute camera Z difference >= 0.5 blocks; strictly correct sign; per-pair majority > 50%",cases=rows),indent=2))


if __name__=="__main__":
    main()
