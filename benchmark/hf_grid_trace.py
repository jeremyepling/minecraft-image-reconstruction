"""Attribute changed coordinates to their photographed block and render the source charts."""
import argparse
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from benchmark.expanded_baseline import digest,read,save

import benchmark
from engine.geometry import UNIT,project


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("bank","offers","decoded","key","method","out"):
        p.add_argument(n,type=str if n in ("key","method") else Path)
    a=p.parse_args()
    stable=a.bank.parents[2]
    benchmark.__path__=[str(stable/"benchmark"),*benchmark.__path__]
    from benchmark.front100_grid_match_provenance import audit
    from benchmark.floating_expanded_run import score_export
    row=next(r for r in read(a.offers)["rows"] if r["id"]==a.key)
    cohort=a.bank/("guard-"+row["cohort"])/"appearance"
    case=next(c for c in read(cohort/"fixtures.json")["cases"] if c["id"]==a.key)
    packet=read(cohort/"original"/a.key/"charts.json")
    choices={w["id"]:next(o for o in w["options"] if o["name"]==w["chosen"][a.method])
             for w in row["walls"] if a.method in w["chosen"]}
    rgb=np.asarray(Image.open(case["variants"]["original"]["image"]).convert("RGB")).copy()
    folder=a.decoded/a.key
    for arm in ("baseline",a.method):
        dst=folder/arm
        assembly=read(dst/"assembly.json")
        charts=[dict(c,H=choices[c["id"]]["H"]) if arm!= "baseline" and c["id"] in choices else c for c in packet["charts"]]
        s,positions=score_export(case,dst/"reconstruction.zip",assembly)
        save(dst/"charts.json",dict(packet,charts=charts))
        save(dst/"aligned-placements.json.gz",[[*key,val] for key,val in positions.items()])
        hashes={name.replace("-","_")+"_sha256":digest(dst/(name+".json")) for name in ("charts","oriented-charts","assembly")}
        save(dst/"case.json",dict(**hashes,score=s,source_sha256=row["rgb_sha256"]))
    detail=audit(case,folder/"baseline",folder/a.method)
    save(a.out/(a.key+"-"+a.method+"-attribution.json.gz"),detail)
    before=read(folder/"baseline/assembly.json")
    after=read(folder/a.method/"assembly.json")
    if a.key=="front-066-gabled-hall-full-noon":
        selected=set(after["selected"])-set(before["selected"])
        for c in packet["charts"]:
            if c["id"] not in choices and c["id"] not in selected:
                continue
            h=np.asarray(choices.get(c["id"],c)["H"])
            color=(235,165,45) if c["id"] in choices else (78,230,145)
            polys=np.rint(project(h,np.array([[cell["u"],cell["v"]] for cell in c["cells"]])[:,None]+UNIT)).astype("i")
            cv2.polylines(rgb,polys,True,color,1,cv2.LINE_AA)
        cv2.rectangle(rgb,(0,0),(rgb.shape[1],43),(20,20,20),-1)
        cv2.putText(rgb,"Gabled Hall 066 | Amber: adjusted brick grid | Green: newly attached visible wall",
                    (12,29),cv2.FONT_HERSHEY_SIMPLEX,.75,(255,255,255),1,cv2.LINE_AA)
        Image.fromarray(rgb).save(a.out/"labeled/front-066-gabled-hall-brick-attachment.jpg",quality=88)
    print(a.key,detail["gained"]["categories"],detail["lost"]["categories"])
if __name__=="__main__":
    main()
