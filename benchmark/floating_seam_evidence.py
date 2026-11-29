"""Show matched seam comparisons and bootstrap paired gains by whole layout."""
import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
import torch

from benchmark.floating_learned_seams import SIZE, SEED, SeamNet, cases, frame_pairs, gradient, predicted, write_json


def bootstrap(rows, meta):
    by={}
    for r in rows:
        split, layout, family=meta[r["id"]]
        by.setdefault((split,layout,family),{}).setdefault(r["method"],[]).append(r)
    result={}
    for split in ["validation","test","transfer"]:
        blocks=[]
        for (s,_,_),methods in by.items():
            if s != split:
                continue
            totals=[sum(x["correct"]+.5*x["ties"] for x in methods[m]) for m in ("network","gradient")]
            blocks.append([totals[0]-totals[1],sum(x["pairs"] for x in methods["network"])])
        values=np.asarray(blocks)
        ids=np.random.default_rng(SEED).integers(len(blocks),size=(10000,len(blocks)))
        samples=values[ids].sum(axis=1)
        gains=samples[:,0]/samples[:,1]
        result[split]=dict(layouts=len(blocks),paired_delta=values[:,0].sum()/values[:,1].sum(),
                           percentile_95=np.percentile(gains,[2.5,97.5]).tolist())
    return result


def gallery(bank, out):
    font_dir=Path("C:/Windows/Fonts")
    def font(sz):
        return ImageFont.truetype(str(font_dir/"arial.ttf"),sz) if (font_dir/"arial.ttf").exists() else ImageFont.load_default()
    model=SeamNet()
    model.load_state_dict(torch.load(out/"seam-net.pt",map_location="cpu",weights_only=True))
    model.eval()
    sheet=Image.new("RGB",(1040,490),"#fafafa")
    draw=ImageDraw.Draw(sheet)
    draw.text((15,10),"Native photographed block seams",font=font(26),fill="black")
    draw.text((15,48),"Green is the shared block seam. Magenta is the half-cell alternative. Both use the same projected direction.",font=font(17),fill="#333333")
    groups=["brick","same_other"]
    found=set()
    for cohort,split,case,_ in cases(bank):
        if split!="transfer":
            continue
        lines=[]
        p,g=frame_pairs(case,128,native_lines=lines)
        if not len(p):
            continue
        flat=p.reshape(-1,SIZE,SIZE,3)
        scores=predicted(model,flat,"cpu").reshape(-1,2)
        grad=gradient(flat).reshape(-1,2)
        for name in groups:
            if name in found:
                continue
            use=(g==name)&((scores[:,0]>scores[:,1]) if name=="brick" else (scores[:,0]<scores[:,1]))
            if name=="brick":
                use &= grad[:,0] <= grad[:,1]
            ids=np.flatnonzero(use)
            if not len(ids):
                continue
            index=ids[0]
            x0=15+groups.index(name)*515
            native=Image.open(case["variants"]["original"]["image"]).convert("RGB")
            space=np.asarray(lines[index]); center=space.mean(axis=(0,1))
            box=(int(center[0])-110,int(center[1])-80,int(center[0])+110,int(center[1])+80)
            crop=native.crop(box).resize((264,192),Image.Resampling.NEAREST)
            overlays=ImageDraw.Draw(crop)
            for line,color in zip(space,["#1efc64","#ff39d8"]):
                xy=(line-np.float32(box[:2]))*1.2
                overlays.line([tuple(point) for point in xy],fill=color,width=3)
            draw.text((x0,88),"Brick course" if name=="brick" else "Same-material failure",font=font(22),fill="black")
            sheet.paste(crop,(x0,126))
            for j,label in enumerate(["Seam","Half"]):
                thumb=Image.fromarray(p[index,j]).resize((90,90),Image.Resampling.NEAREST)
                sheet.paste(thumb,(x0+278+100*j,165))
                draw.text((x0+278+100*j,133),label,font=font(17),fill="black")
            draw.text((x0,330),case["id"],font=font(17),fill="#333333")
            draw.text((x0,360),f"Model chooses {'seam' if scores[index,0]>scores[index,1] else 'half-cell'}.",font=font(20),fill="black")
            draw.text((x0,390),f"Gradient chooses {'seam' if grad[index,0]>grad[index,1] else 'half-cell' if grad[index,0]<grad[index,1] else 'a tie'}.",font=font(20),fill="black")
            found.add(name)
        if len(found)==len(groups):
            break
    assert len(found)==len(groups)
    draw.text((15,450),"Illustrative held-out cases selected to show a learned correction and a learned error.",font=font(17),fill="#444444")
    sheet.save(out/"learned-block-seams.jpg",quality=91)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("bank",type=Path)
    p.add_argument("out",type=Path)
    a=p.parse_args()
    meta={c["id"]:(split,c["layout"],c["family"]) for _,split,c,_ in cases(a.bank)}
    write_json(a.out/"layout-uncertainty.json",bootstrap(json.loads((a.out/"frames.json").read_bytes()),meta))
    torch.set_num_threads(2)
    gallery(a.bank,a.out)


if __name__=="__main__":
    main()
