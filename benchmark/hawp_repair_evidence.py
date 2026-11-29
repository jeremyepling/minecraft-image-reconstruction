"""Trace selected repairs from native face overlap to decoded, registered placement scores."""
import argparse
import copy
import gzip
import json
from pathlib import Path

import numpy as np
from benchmark.expanded_baseline import read
from benchmark.front100_grid_match_provenance import owner_counts, face_overlap
from benchmark.mask_blocks import decoded_pack
from engine.geometry import UNIT, project


def native(chart, owners, faces):
    quads = project(np.array(chart["H"]), np.array([[c["u"],c["v"]] for c in chart["cells"]])[:,None]+UNIT)
    matched=set()
    for q in quads:
        count = owner_counts(q,owners)
        fid = max(count,key=count.get,default=0)
        if fid and count[fid]>.5*sum(count.values()) and face_overlap(q,faces[fid])[0]>=.5:
            matched.add(fid)
    return matched


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ("fixture","repair","baseline","out"):
        p.add_argument(arg,type=Path)
    args=p.parse_args()
    source=read(args.baseline)["noon"]["projected-consensus"]
    pooled={m:copy.deepcopy({k:{v:source[k][v] for v in ("strict","facade")} for k in ("typed","geometry")})
            for m in ("classical","native","hawp","hawp768")}
    proposals, results = [], []
    for case in read(args.fixture)["cases"]:
        key=case["id"]
        folder=args.repair/key
        options=read(folder/"proposals.json")
        proposals.append(dict(id=key, options=options))
        if not (folder/"placement.json").is_file():
            continue
        arms=read(folder/"placement.json")
        ref=read(Path(case["frame"])/"labels.json")
        faces={f["id"]:f for f in ref["faces"]}
        with np.load(Path(case["frame"])/"labels.npz") as data:
            owners=data["face_id"]
        for m in sorted(k for k in arms if k!="baseline" and not k.startswith("identity-")):
            winner=max((r for r in options[m] if r["passed"]),key=lambda r:r["delta"])
            cid=winner["id"]
            row=dict(id=key, method=m, chart=cid, options=winner, source_sha256=case["rgb_sha256"])
            observations={}
            decoded={}
            identity = "identity-"+m
            for arm in ("baseline",identity,m):
                assembly=read(folder/arm/"assembly.json")
                chart=read(folder/"chart-witnesses.json.gz")[identity if arm==identity else m][arm]
                observations[arm]=native(chart,owners,faces)
                decoded[arm]=decoded_pack(folder/arm/"reconstruction.zip")
                row[arm]=dict(selected=cid in assembly["selected"],selection=assembly["selected"],cells=len(chart["cells"]),
                              photographed_matches=len(observations[arm]), score=arms[arm])
            before,after=decoded["baseline"], decoded[m]
            row["positions_removed"]=len(before.keys()-after.keys())
            row["positions_added"]=len(after.keys()-before.keys())
            row["changed_material"]=sum(before[k]!=after[k] for k in before.keys()&after.keys())
            row["identity_decodes_to_incumbent"] = decoded[identity] == before
            row["native_faces_gained"]=len(observations[m]-observations["baseline"])
            row["native_faces_lost"]=len(observations["baseline"]-observations[m])
            for metric,field in (("typed","scores"),("geometry","geometry")):
                for mode in ("strict","facade"):
                    agg=pooled[m][metric][mode]
                    for k in ("correct","missed","extras"):
                        agg[k]+=arms[m][field][mode][k]-arms["baseline"][field][mode][k]
                    agg["f1"]=2*agg["correct"]/(2*agg["correct"]+agg["extras"]+agg["missed"])
            results.append(row)
    with gzip.open(args.out/"repair.json.gz","wt") as f:
        json.dump(dict(proposals=proposals, repairs=results, pooled=pooled),f,separators=(",",":"))
    for r in results:
        k=r["method"]
        print(r["id"],k,r["native_faces_gained"],r["native_faces_lost"],r["positions_added"],r["positions_removed"])
    print(json.dumps(pooled))


if __name__=="__main__":
    main()
