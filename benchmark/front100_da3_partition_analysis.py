"""Score wall partition membership on shared parent support at native first-hit pixels."""
import argparse
from collections import Counter
from pathlib import Path

import numpy as np

from benchmark.expanded_baseline import digest, read, save
from benchmark.floating_package_rechecks import native_mask
from benchmark.expanded_scores import load_reference
from benchmark.mask_blocks import decoded_pack


def support(folder, shape, parents):
    planes = read(folder/"source-handoff/surfaces.json")["planes"]
    parent_map = np.zeros(shape, "int32")
    child_map = np.zeros(shape, "int32")
    occupied = np.zeros(shape, "uint8")
    for i, p in enumerate(planes, 1):
        parent = p["parent_id"] if p.get("wall_split") else p["id"]
        owner = parents.setdefault(parent, len(parents)+1)
        mask = native_mask(p, shape[::-1])
        occupied[mask] += 1
        parent_map[mask] = owner
        child_map[mask] = i
    parent_map[occupied != 1] = 0
    return parent_map, child_map


def native_pairs(entry, folders):
    frame = Path(entry["frame"])
    if any(digest(frame/f) != entry["reference_sha256"][f] for f in ("labels.json","labels.npz")):
        raise ValueError("Native first-hit reference differs")
    faces = read(frame/"labels.json")["faces"]
    with np.load(frame/"labels.npz") as labels:
        face, depth = labels["face_id"], labels["depth_z"]
    names = ("east","west","south","north")
    direction = np.full(len(faces)+1,-1,"int8")
    plane = np.zeros(len(faces)+1,"int32")
    for f in faces:
        if f["direction"] in names:
            d = names.index(f["direction"])
            direction[f["id"]] = d
            plane[f["id"]] = f["corners_world"][0][0 if d < 2 else 2]
    parents = {}
    supports = [support(folder,face.shape,parents) for folder in folders]
    counts = Counter()
    for dy,dx in [(0,8),(8,0)]:
        left = np.s_[:face.shape[0]-dy:2, :face.shape[1]-dx:2]
        right = np.s_[dy::2, dx::2]
        a,b = face[left],face[right]
        wall = (direction[a] >= 0) & (direction[a] == direction[b])
        gap = depth[left] - depth[right]
        separate = (plane[a] != plane[b]) & np.isfinite(gap) & (abs(gap) >= .5)
        same = plane[a] == plane[b]
        pa,pb = (fields[0] for fields in supports)
        comparable = ((pa[left]>0) & (pa[left]==pa[right]) &
                      (pa[left]==pb[left]) & (pa[right]==pb[right]))
        counts["all_distinct_wall_samples"] += int((wall & separate).sum())
        for kind, truth in (("distinct",separate),("same",same)):
            valid = wall & comparable & truth
            counts[kind+"_samples"] += int(valid.sum())
            for name, (_,child) in zip(("v2","da3"), supports):
                split = child[left] != child[right]
                counts[name+"_"+kind+"_split"] += int((valid & split).sum())
    return dict(counts)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("root",type=Path)
    cli.add_argument("--ordinary",type=Path,required=True)
    opt = cli.parse_args()
    root = opt.root
    entries = read(root/"noop/fixtures.json")["cases"]
    details = []
    totals = Counter()
    for e in entries:
        marker = e["id"]
        folders = [root/arm/"original"/marker for arm in ("noop","da3")]
        receipts = [read(p/"partition-receipt.json") for p in folders]
        a,b = receipts
        if a["inputs"] != b["inputs"]:
            raise ValueError("Pre-separator inputs differ: " + marker)
        base_pack = decoded_pack(opt.ordinary/"original"/marker/"reconstruction.zip")
        if base_pack != decoded_pack(folders[0]/"reconstruction.zip"):
            raise ValueError("No-op pack differs from ordinary: " + marker)
        if any(read(folders[0]/n) != read(opt.ordinary/"original"/marker/n)
               for n in ("source-handoff/surfaces.json","assembly.json","aligned-placements.json.gz")):
            raise ValueError("No-op surface, assembly or alignment differs from ordinary: " + marker)
        counts = native_pairs(e,folders)
        totals.update(counts)
        options = [Counter(tuple(item) for item in v["actual_proposals"]) for v in receipts]
        cases = [read(f/"case.json") for f in folders]
        if cases[0]["field_sha256"] != cases[1]["field_sha256"]:
            raise ValueError("Model fields outside separator differ")
        delta = {k:cases[1]["score"]["geometry"]["strict"][k] - cases[0]["score"]["geometry"]["strict"][k]
                 for k in ("correct","extras","f1")}
        aligned = [{tuple(row[:3]):row[3] for row in read(folder/"aligned-placements.json.gz")}
                   for folder in folders]
        truth = load_reference(e).truth
        added = aligned[1].keys() - aligned[0].keys()
        lost = aligned[0].keys() - aligned[1].keys()
        exact_ids = [{pos for pos,material in amap.items() if truth.get(pos) == material} for amap in aligned]
        changes = dict(correct_gained=len(added & truth.keys()), correct_lost=len(lost & truth.keys()),
                       extras_added=len(added - truth.keys()), extras_removed=len(lost - truth.keys()),
                       position_id_gained=len(exact_ids[1] - exact_ids[0]),
                       position_id_lost=len(exact_ids[0] - exact_ids[1]))
        details.append(dict(id=marker,split=e["split"],input=a["inputs"],pairs=counts,changes=changes,
                            cuts={arm:r["cuts"] for arm,r in zip(("v2","da3"),receipts)},
                            field_lattice={arm:r["supplied_lattice_sha256"] for arm,r in zip(("v2","da3"),receipts)},
                            output_counts=[r["outgoing_count"] for r in receipts],
                            candidates=[len(r["actual_proposals"]) for r in receipts],
                            candidates_gained=sum((options[1]-options[0]).values()),
                            candidates_lost=sum((options[0]-options[1]).values()),
                            supports_changed=a["supports_sha256"]!=b["supports_sha256"],
                            output_changed=a["all_output_sha256"]!=b["all_output_sha256"],
                            strict_delta=delta,aligned_changed=aligned[0] != aligned[1]))
    save(root/"comparison.json", dict(arms={arm:read(root/arm/"summary.json") for arm in ("noop","da3")},
                                      pairs=dict(totals),cases=details))


if __name__=="__main__":
    main()
