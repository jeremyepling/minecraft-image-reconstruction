"""Illustrate one representative uncounted-wall failure from saved validation proposals."""
import argparse
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

from engine.geometry import UNIT, project
from training.visible_block_reader_data import read, sha, write


def font(size):
    try:
        return ImageFont.truetype("arial.ttf",size)
    except OSError:
        return ImageFont.load_default()


def create(index_path, proposals_path, out):
    offers=read(proposals_path)
    candidates=[]
    for row in read(index_path)["walls"]:
        if row["split"]!="validation" or row["category"]!="neither" or not row["valid"]:
            continue
        proposal=offers["cases"].get(row["id"],{}).get(row["wall"])
        if proposal is None or len(row.get("cell_sites",[]))<6:
            continue
        with np.load(index_path.parent/row["file"]) as data:
            dims=data["dims"]
            target=data["quad"]*data["span"]+data["lo"]
        guessed=[proposal["width"],proposal["height"]]
        error=float(np.linalg.norm(project(np.array(proposal["H"]),UNIT*guessed)-target,axis=1).mean())
        if np.max(abs(dims-guessed))>=2:
            candidates.append((error,row,proposal,dims,target))
    if not candidates:
        raise ValueError("No valid photographed wall meets the diagnostic selection")
    candidates.sort(key=lambda item:item[0])
    error,row,proposal,dims,target=candidates[round(.75*(len(candidates)-1))]
    h_true=cv2.getPerspectiveTransform(np.float32(UNIT*dims),np.float32(target))
    visible=[r[:2] for r in row["cell_sites"] if r[2]]
    fields=((None,[],None),(h_true,visible,(64,243,131)),(np.array(proposal["H"]),proposal["uv_cells"],(255,178,61)))
    rgb=Image.open(Path(row["frame"])/"rgb.png").convert("RGB")
    points=np.vstack((target,project(np.array(proposal["H"]),UNIT*[proposal["width"],proposal["height"]])))
    lo=np.maximum([0,0],np.floor(points.min(0)-18)).astype(int)
    hi=np.minimum(rgb.size,np.ceil(points.max(0)+18)).astype(int)
    caption=["Source RGB",f"Reference   {int(dims[0])} × {int(dims[1])}   |   {len(visible)} visible cells",
             f"Reader   {proposal['width']} × {proposal['height']}   |   {len(proposal['uv_cells'])} offered"]
    canvas=Image.new("RGB",(1200,396),(21,26,32))
    draw=ImageDraw.Draw(canvas)
    draw.text((14,9),"Uncounted wall on a held-out validation family",font=font(23),fill="white")
    draw.text((14,40),f"{row['id']}   /   {row['wall']}   |   mean corner error {error:.1f} native pixels",
              font=font(16),fill=(196,207,220))
    for i,(h,cells,color) in enumerate(fields):
        img=rgb.copy()
        if h is not None:
            raster=ImageDraw.Draw(img)
            for uv in cells:
                corners=[tuple(xy) for xy in project(h,UNIT+uv)]
                raster.line(corners+[corners[0]],fill=color,width=2)
        tile=ImageOps.contain(img.crop((*lo,*hi)),(390,275),method=Image.Resampling.LANCZOS)
        x=i*400+5
        canvas.paste(tile,(x+(390-tile.width)//2,70+(275-tile.height)//2))
        draw.text((x+5,354),caption[i],fill=color or "white",font=font(17))
    out.parent.mkdir(parents=True,exist_ok=True)
    canvas.save(out,quality=92)
    write(out.with_suffix(".json"),dict(frame=row["id"],family=row["family"],mask=row["wall"],split=row["split"],
        target_dimensions=dims.astype(int).tolist(),offered_dimensions=[proposal["width"],proposal["height"]],
        native_corner_error_px=error,visible_target_cells=len(visible),offered_cells=len(proposal["uv_cells"]),
        source_sha256=row["rgb_sha256"],index_sha256=sha(index_path),proposals_sha256=sha(proposals_path),
        selection="75th percentile mean corner error among offered, valid uncounted validation walls with at least six labeled cells and an axis wrong by two or more.",
        candidates=len(candidates)))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ("index","proposals","out"):
        parser.add_argument("--"+name,type=Path,required=True)
    args=parser.parse_args()
    create(args.index,args.proposals,args.out)
