"""Verify the relation between frozen development fixtures, source packets and packed pilot tensors."""
import argparse
from collections import Counter
from pathlib import Path

import numpy as np

from training.visible_block_reader_data import read, sha, write


def audit(index_path, baselines, overfit=None):
    index = read(index_path)
    if index["available_only"]:
        raise ValueError("A complete pilot index is required")
    splits, rows, families = Counter(), {}, {}
    fixture_sha = []
    for baseline in baselines:
        fixture = baseline/"fixtures.json"
        fixture_sha.append(sha(fixture))
        for case in read(fixture)["cases"]:
            fid, split, family = (case[key] for key in ("id","split","family"))
            if fid in rows or split not in ("train","validation") or families.setdefault(family,split) != split:
                raise ValueError(f"Overlapping or sealed fixture {fid}")
            rows[fid] = (case,baseline)
            splits[split] += 1
    if (fixture_sha != index["source_fixtures_sha256"] or set(rows) != set(index["frame_receipts"])
            or len(rows) != index["frame_count"]):
        raise ValueError("Index differs from the complete frozen fixture selection")
    for fid, (case,baseline) in rows.items():
        folder, packet = Path(case["frame"]), baseline/"original"/fid
        receipt = index["frame_receipts"][fid]
        paths = dict(rgb=folder/"rgb.png", labels=folder/"labels.json", owners=folder/"labels.npz",
                     receipt=folder/"frame.json")
        paths.update({name:packet/name for name in ("charts.json","source-handoff/surfaces.json","source-handoff/counts.json")})
        if any(sha(path) != receipt[key] for key,path in paths.items()):
            raise ValueError(f"Source or native supervision changed for {fid}")
    identities, categories, occupancy = set(), Counter(), Counter()
    for wall in index["walls"]:
        key = wall["id"], wall["wall"]
        case = rows[key[0]][0]
        if key in identities or any(wall[field] != case[field] for field in ("split","family")):
            raise ValueError(f"Invalid wall identity or partition: {key}")
        identities.add(key)
        categories[wall["category"]] += 1
        file = index_path.parent/wall["file"]
        if sha(file) != wall["sample_sha256"]:
            raise ValueError(f"Packed tensor bytes changed: {key}")
        with np.load(file,allow_pickle=False) as data:
            feature,support = data["image"],data["support"]
            if (feature.shape != (64,64,11) or feature.dtype != np.uint8 or support.shape != (64,64)
                    or not np.isfinite(data["quad"]).all() or not np.isfinite(support).all()
                    or support.min() < -1 or support.max() > 1.00001 or bool(data["valid"]) != wall["valid"]):
                raise ValueError(f"Invalid target or feature schema: {key}")
            if not wall["valid"] and np.any(support>=0):
                raise ValueError(f"Rejected target has unmasked supervision: {key}")
            occupancy["unknown"] += int((support<0).sum())
            occupancy["known"] += int((support>=0).sum())
    proof=dict(passed=True,index_sha256=sha(index_path),fixture_sha256=fixture_sha,frames=dict(splits),
               families=len(families),source_and_supervision_receipts=len(rows),sample_hashes=len(identities),
               categories=dict(categories),target_raster_pixels=dict(occupancy))
    if overfit:
        record = read(overfit)
        code = Path(__file__).parent
        selected = {(r["id"],r["wall"]) for r in record["selected_walls"]}
        if (not record["passed"] or record["dataset_index_sha256"]!=proof["index_sha256"]
                or record["checkpoint_sha256"] != sha(overfit.with_name("reader.pt"))
                or len(selected)!=record["target_count"] or not selected <= identities
                or any(sha(code/name)!=value for name,value in record["source_sha256"].items())):
            raise ValueError("Overfit evidence differs from its checkpoint, code, index or selected walls")
        proof["overfit_sha256"] = sha(overfit)
        proof["overfit_target_count"] = len(selected)
    return proof


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--index",type=Path,required=True)
    parser.add_argument("--baseline",type=Path,action="append",required=True)
    parser.add_argument("--overfit",type=Path)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    write(args.out,audit(args.index,args.baseline,args.overfit))
