"""Grade the frozen option bank and trace its selected component after prediction."""
import argparse
from pathlib import Path

import numpy as np

from benchmark.expanded_baseline import read, save
from benchmark.front100_grid_origin_trace import audit_arm, face_footprint
from benchmark.typed_structures import pooled_scores


def report(products, baseline, output):
    experiment=read(products/"results.json")
    entries={e["id"]:e for e in read(products/"selected/fixtures.json")["cases"]}
    metrics={arm:[] for arm in ("baseline","selected")}
    traces={}
    for row in experiment["cases"]:
        cid=row["id"]
        entry=entries[cid]
        ordinary=read(baseline/"original"/cid/"case.json")["score"]
        metrics["baseline"].append(ordinary)
        metrics["selected"].append(read(products/"selected/original"/cid/"case.json")["score"]
                                   if row["products"] else ordinary)
        if not row["audits"]:
            continue
        source_id,=row["audits"]
        frame=Path(entry["frame"])
        labels=read(frame/"labels.json")
        truth={tuple(b["xyz_world"]):b["block_id"] for b in labels["blocks"]}
        faces={f["id"]:f for f in labels["faces"]}
        with np.load(frame/"labels.npz") as maps:
            owner=maps["face_id"]
        details={}
        for arm in ("selected",*experiment["source_options"]):
            folder=products/arm/"original"/cid
            assembly=read(folder/"assembly.json")
            chart=next(c for c in read(folder/"charts.json")["charts"] if c["id"]==source_id)
            overlaps=[face_footprint(chart,cell,owner,faces)[1] for cell in chart["cells"]]
            details[arm]=dict(active=source_id,selected=assembly["selected"],joins=assembly["joins"],
                              active_cells=len(overlaps),median_projected_face_iou=float(np.median(overlaps)),
                              native_face_iou_at_least_80pct=sum(r>=.8 for r in overlaps))
            if arm=="selected":
                audit,_=audit_arm(folder,source_id,owner,faces,truth)
                details[arm]["export_trace"]=audit
        traces[cid]=details
    pooled={arm:dict(geometry=pooled_scores([r["geometry"] for r in scores]),
                     scores=pooled_scores([r["scores"] for r in scores])) for arm,scores in metrics.items()}
    save(output,dict(experiment=experiment,post_selection_trace=traces,pilot_scores=pooled))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    for field in ("products","baseline","output"):
        parser.add_argument("--"+field,required=True,type=Path)
    args=parser.parse_args()
    report(args.products,args.baseline,args.output)
