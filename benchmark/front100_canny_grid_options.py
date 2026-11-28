"""Choose among seven incumbent-derived grids using RGB Canny evidence and the old source gate."""
import argparse
from pathlib import Path
from shutil import copyfile, copytree
from tempfile import TemporaryDirectory

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_wall_rulers import resample
from benchmark.floating_cloud_replay import check_handoff
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import border_filter, native_mask
from benchmark.floating_selective_replay import assemble_arm
from benchmark.front100_deeplsd_replay import choose_axis
from benchmark.front100_lattice_cue_check import score_region, variant
from benchmark.front100_perfect_grid_origin import chart_support
from benchmark.mask_blocks import decoded_pack
from benchmark.mobile_surface_evidence import build_expanded
from engine.floating_sky import sky_support
from runtime.mode import image_only


OPTIONS = ("keep", "half_u", "half_v", "double_00", "double_01", "double_10", "double_11")


def grid_options(chart):
    h=np.asarray(chart["H"])
    return dict(zip(OPTIONS,[h,variant(h,u=.5),variant(h,v=.5)]+
                    [variant(h,pitch=2.,u=u,v=v) for u,v in ((0,0),(0,1),(1,0),(1,1))],strict=True))


def predict(packet, planes, rgb, distance, gray):
    """All inputs are pre-existing image-only receipts. Return every activated source-grid option."""
    by_id={p["id"]:p for p in planes}
    masks={}
    hypotheses={}
    gates={}
    for chart in packet["charts"]:
        key=chart["id"]
        if (key not in by_id or chart["method"]!="local-atlas-window"
                or abs(chart["normal_camera"][1])>=.67 or len(chart["cells"])<24):
            continue
        choice,offers=choose_axis(chart,distance)
        gates[key]=dict(chosen=choice,offers=offers)
        if choice is None:
            continue
        support=chart_support(chart,native_mask(by_id[key],rgb.shape[1::-1]))
        masks[key]=support
        hypotheses[key]=grid_options(chart)
    if not hypotheses:
        return gates,{},{}
    canny=cv2.Canny(gray,50,150,L2gradient=True)
    field=cv2.distanceTransform((canny==0).astype(np.uint8),cv2.DIST_L2,cv2.DIST_MASK_PRECISE)
    audits={}
    proposals={}
    sky=sky_support(Image.fromarray(rgb))
    for chart in packet["charts"]:
        key=chart["id"]
        if key not in hypotheses:
            continue
        region=score_region(masks[key],hypotheses[key],{"canny":field})
        scores={n:r["canny"]["mean_contrast_px"] for n,r in region["hypotheses"].items()}
        selected=max(OPTIONS,key=scores.__getitem__)
        audits[key]=dict(scores=scores,selected=selected,pixels=region["pixels"],
                         axes={n:r["canny"]["axes"] for n,r in region["hypotheses"].items()})
        # Generate every alternative before the evaluator is loaded. Keep preserves
        # the original cell packet, including its pre-existing material evidence.
        y,x=np.where(masks[key])
        points=np.column_stack((x,y))+.5
        seed={k:v for k,v in chart.items() if k!="export_uv"}
        proposals[key]={"keep":chart}
        for name,h in hypotheses[key].items():
            if name!="keep":
                updated=resample(seed,h,masks[key],rgb,points)
                proposals[key][name]=border_filter([updated],sky)[0][0]
    return gates,audits,proposals


def emit(args,entry,arm,packet,planes,rgb,baseline_row,source_dir,changes):
    cid=entry["id"]
    dst=args.out/arm/"original"/cid
    dst.parent.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=dst.parent) as scratch:
        output=Path(scratch)/"build"
        with image_only():
            assemble_arm(packet,planes,rgb,{},2.5,output,save_trace=True)
        copytree(output,dst,dirs_exist_ok=True)
    save(dst/"charts.json",packet)
    assembly=read(dst/"assembly.json")
    if not changes:
        if (assembly!=read(source_dir/"assembly.json")
                or decoded_pack(dst/"reconstruction.zip")!=decoded_pack(source_dir/"reconstruction.zip")):
            raise ValueError("Ordinary no-op changed assembly or decoded coordinates/IDs")
    score,aligned=score_export(entry,dst/"reconstruction.zip",assembly)
    save(dst/"aligned-placements.json.gz",[[*xyz,b] for xyz,b in sorted(aligned.items())])
    stages=dict(baseline_row["stages"],selected_charts=len(assembly["selected"]),
                recorded_joins=len(assembly["joins"]),
                oriented_charts=len(read(dst/"oriented-charts.json")["charts"]))
    row=dict(baseline_row,score=score,stages=stages,changes=changes,arm=arm,baseline_chart_sha256=baseline_row["charts_sha256"],
             charts_sha256=digest(dst/"charts.json"),assembly_sha256=digest(dst/"assembly.json"),
             oriented_charts_sha256=digest(dst/"oriented-charts.json"))
    save(dst/"case.json",row)
    if arm=="selected":
        copytree(source_dir/"source-handoff",dst/"source-handoff",dirs_exist_ok=True)
        build_expanded(dst,Path(entry["variants"]["original"]["image"]),row,assembly)
    return dict(strict=score["geometry"]["strict"],facade=score["geometry"]["facade"],material=score["scores"]["material"],
                translation=score["translation"],pack_sha256=score["pack_sha256"],charts_sha256=row["charts_sha256"])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ("fixtures","baseline","line","out"):
        p.add_argument("--"+arg,required=True,type=Path)
    args=p.parse_args()
    cv2.setNumThreads(1)
    fixtures=read(args.fixtures)
    manifest=read(args.line/"fields/manifest.json")
    results=[]
    for arm in ("selected",)+OPTIONS:
        (args.out/arm).mkdir(parents=True,exist_ok=True)
        copyfile(args.fixtures,args.out/arm/"fixtures.json")
    for index,entry in enumerate(fixtures["cases"]):
        cid=entry["id"]
        src=args.baseline/"original"/cid
        image_path=Path(entry["variants"]["original"]["image"])
        row=read(src/"case.json")
        provenance=manifest["fields"][cid]
        fields=args.line/"fields"/provenance["file"]
        if (digest(image_path)!=entry["rgb_sha256"] or entry["rgb_sha256"]!=provenance["source_sha256"]
                or digest(fields)!=provenance["sha256"] or digest(src/"charts.json")!=row["charts_sha256"]
                or digest(src/"reconstruction.zip")!=row["score"]["pack_sha256"]):
            raise ValueError("Frozen source validation failed")
        with image_only():
            packet=read(src/"charts.json")
            check_handoff(packet,src/"source-handoff",entry["rgb_sha256"])
            planes=read(src/"source-handoff/surfaces.json")["planes"]
            rgb=np.asarray(Image.open(image_path).convert("RGB"))
            gray=cv2.imread(str(image_path),cv2.IMREAD_GRAYSCALE)
            with np.load(fields) as data:
                gates,audits,options=predict(packet,planes,rgb,data["distance"].astype(np.float32),gray)
        if gates!=read(args.line/"replay/original"/cid/"evidence.json"):
            raise ValueError("Source activation drift")
        record=dict(id=cid,gates=gates,audits=audits,source_sha256=entry["rgb_sha256"],field_sha256=provenance["sha256"],
                    baseline_pack_sha256=row["score"]["pack_sha256"],products={})
        if audits or index==0:
            # Selection and every option chart are already frozen before any target can be read.
            for arm in (("selected",)+OPTIONS if audits else ("selected",)):
                picks={k:(v["selected"] if arm=="selected" else arm) for k,v in audits.items()}
                charts=[options[c["id"]][picks[c["id"]]] if c["id"] in picks else c for c in packet["charts"]]
                changes={k:v for k,v in picks.items() if v!="keep"}
                record["products"][arm]=emit(args,entry,arm,dict(packet,charts=charts),planes,rgb,row,src,changes)
            print(cid,[(k,v["selected"]) for k,v in audits.items()],record["products"]["selected"]["strict"],flush=True)
        results.append(record)
        save(args.out/"results.json",dict(fixtures_sha256=digest(args.fixtures),source_options=OPTIONS,cases=results))


if __name__=="__main__":
    main()
