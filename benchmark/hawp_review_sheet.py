"""Render measured native face grids for the two chart handoff examples."""
import argparse
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from benchmark.expanded_baseline import read
from engine.geometry import UNIT, project


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ("fixture","repair","out"):
        p.add_argument(arg,type=Path)
    args=p.parse_args()
    cases={r["id"]:r for r in read(args.fixture)["cases"]}
    board = Image.new("RGB",(1200,660),(25,29,33))
    draw=ImageDraw.Draw(board)
    for row,(key,method,title) in enumerate([
            ("front-035-viaduct-full-noon","hawp","Viaduct 035  |  4 to 6 photographed face matches, outside the exported component"),
            ("front-029-arcade-full-noon","native","Arcade 029  |  68 to 68 photographed face matches, 172 extra placements removed")]):
        source=Image.open(cases[key]["variants"]["original"]["image"]).convert("RGB")
        witness=read(args.repair/key/"chart-witnesses.json.gz")[method]
        polygons={}
        for arm in ("baseline",method):
            c=witness[arm]
            uv=np.asarray([[v["u"],v["v"]] for v in c["cells"]])
            polygons[arm]=project(np.array(c["H"]),uv[:,None]+UNIT)
        all_xy=np.concatenate(list(polygons.values())).reshape(-1,2)
        lo=np.floor(all_xy.min(0)-8).clip(0,source.size).astype(int)
        hi=np.ceil(all_xy.max(0)+8).clip(0,source.size).astype(int)
        width=min(source.width,max(hi[0]-lo[0],round((hi[1]-lo[1])*1.45)))
        left=int(np.clip((hi[0]+lo[0]-width)//2,0,source.width-width))
        lo[0],hi[0]=left,left+width
        y=row*330
        draw.text((10,y+5),title,fill="white",font=ImageFont.load_default(18))
        for col,(label,arm,color) in enumerate([("Source",None,None),("Appearance Grid","baseline","#ffc34e"),
                                              ("HAWP 512" if method=="hawp" else "Native DeepLSD",method,"#4fffde")]):
            im=source.copy()
            if arm:
                layer=ImageDraw.Draw(im)
                for quad in polygons[arm]:
                    layer.line([tuple(v) for v in np.vstack([quad,quad[0]])],fill=color,width=1)
            crop=im.crop((*lo,*hi))
            scale=min(390/crop.width,254/crop.height)
            crop=crop.resize((round(crop.width*scale),round(crop.height*scale)),Image.Resampling.LANCZOS)
            board.paste(crop,(col*400+5,y+50))
            draw.text((col*400+5,y+29),label,fill=color or "white",font=ImageFont.load_default(15))
    board.save(args.out,quality=91)


if __name__=="__main__":
    main()
