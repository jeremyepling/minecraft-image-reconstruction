"""Evaluate ScaleLSD and SuperPoint on frozen native roof, corner and opening targets."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import partial
from pathlib import Path

import cv2
import numpy as np
import benchmark
from benchmark.expanded_baseline import digest,read,save
from benchmark.hawp_structural_score import structural_targets,point_hits,junction_hits
from benchmark.hf_grid_score import nearby


def score(case, args, fields, old):
    cv2.setNumThreads(1)
    benchmark.__path__.append(str(args.prior.resolve()/"benchmark"))
    from benchmark.floating_close_wall_depth import frame_planes
    key=case["id"]
    before=old[key]
    meta=fields[key]
    assert before["rgb"]==meta["source_sha256"]==case["rgb_sha256"]
    assert before["labels"]==case["reference_sha256"]
    file=args.fields/(key+".npz")
    assert digest(file)==meta["sha256"]
    with np.load(file) as data:
        lines=data["xy"][data["votes"]>10]
        points=data["points"]+.5
    labels,owners,_,_,_=frame_planes(case)
    blocks={b["id"]:b for b in labels["blocks"]}
    faces=[f for f in labels["faces"] if blocks[f["block"]].get("geometry_kind","full_cube")=="full_cube"]
    targets,junctions=structural_targets(faces,blocks,owners)
    total={k:len(v) for k,v in targets.items()}
    locations=np.array([p for group in targets.values() for p in group]).reshape(-1,3)
    hits=point_hits(lines,locations[:,:2],locations[:,2])
    offset=0
    scale={}
    for k,n in total.items():
        scale[k]=int(hits[offset:offset+n].sum())
        offset+=n
    total["junction"]=len(junctions)
    assert all(before["targets"][k]==n for k,n in total.items())
    scale["junction"]=junction_hits(lines,junctions)
    # Direct point-coordinate localization of structural junctions has no orientation requirement.
    point=int(nearby(points,np.array([p for p,_ in junctions]).reshape(-1,2),radius=3).sum())
    return dict(id=key,split=case["split"],total=total,scale=scale,point_vertex=point,
                classical={k:before["counts"]["classical"][k] for k in total},
                native={k:before["counts"]["native"][k] for k in total})


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("fixture","fields","prior","old","result"):
        p.add_argument(name,type=Path)
    p.add_argument("--workers",type=int,default=4)
    a=p.parse_args()
    old={r["id"]:r for r in read(a.old)}
    fields={r["id"]:r for r in read(a.fields/"manifest.json")["cases"]}
    with ProcessPoolExecutor(a.workers) as pool:
        rows=list(pool.map(partial(score,args=a,fields=fields,old=old),read(a.fixture)["cases"],chunksize=8))
    save(a.result,rows)
if __name__=="__main__":
    main()
