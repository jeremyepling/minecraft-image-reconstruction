"""Label equal native crops for the learned ruler's decoded gain and loss."""
import argparse
from pathlib import Path
import cv2
import numpy as np
from PIL import Image,ImageDraw,ImageFont

from benchmark.expanded_baseline import read
from benchmark.floating_dense_grid_data import fixtures,build_labels
from benchmark.floating_package_rechecks import native_mask,border_filter
from benchmark.floating_seam_options import handoff
from benchmark.texture_grid_support import empirical_cells
from engine.floating_appearance_grid import _fit_chart
from engine.floating_sky import sky_support
from engine.geometry import project,UNIT


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("bank",type=Path)
    p.add_argument("wide",type=Path)
    p.add_argument("out",type=Path)
    a=p.parse_args()
    rows={r["case"]:r for r in read(a.wide/"rectified/field-neighbors/decoded.json.gz")}
    cases={r["id"]:r for _,_,r,_ in fixtures(a.bank)}
    sheet=Image.new("RGB",(1170,705),"#171b21")
    draw=ImageDraw.Draw(sheet)
    try:
        title=ImageFont.truetype("arial.ttf",22)
        font=ImageFont.truetype("arial.ttf",17)
    except OSError:
        title=font=ImageFont.load_default()
    draw.text((14,9),"Which photographed cells survive the rectified ruler change?",font=title,fill="white")
    for x,label in enumerate(("Source","Recorded first-hit wall seams","Appearance Grid cells","Verifier-selected cells")):
        draw.text((14+289*x,49),label,font=font,fill="white")
    for i,key in enumerate(("front-041-windmill-full-noon","train-arcbridge3-cool-low-left")):
        cid="mask-0"
        r=rows[key]
        g=r["cohort"]
        case=cases[key]
        rgb,labels=build_labels(case)
        packet=read(a.bank/("guard-"+g)/"appearance/original"/key/"charts.json")
        before=next(c for c in packet["charts"] if c["id"]==cid)
        plane=next(p for p in read(handoff(a.bank,g,key))["planes"] if p["id"]==cid)
        sky=sky_support(Image.fromarray(rgb))
        mask=native_mask(plane,rgb.shape[1::-1]) & ~sky
        after=border_filter([_fit_chart(plane,before,r["changes"]["gradient"][cid],before["method"],mask,rgb)],sky)[0][0]
        valid=empirical_cells(after,rgb)
        after["cells"]=[c for c in after["cells"] if (c["u"],c["v"]) in valid]
        assert len(after["cells"])==r["trace"]["gradient"][cid]["shifted"]
        diff=r["paired"]["gradient"]
        header=f"{key}  /  {cid}    |    {len(before['cells'])} to {len(after['cells'])} retained cells    |    whole build {diff['gained']-diff['lost']:+d} correct, {diff['extras_added']-diff['extras_removed']:+d} extras"
        top=80+i*306
        draw.text((14,top),header,font=font,fill="#c9e4ea")
        cy,cx=np.unravel_index(np.argmax(cv2.distanceTransform(mask.astype('B'),cv2.DIST_L2,5)),mask.shape)
        x=int(np.clip(cx-132,0,rgb.shape[1]-264))
        y=int(np.clip(cy-118,0,rgb.shape[0]-236))
        roi=np.s_[y:y+236,x:x+264]
        panels=[rgb[roi]]
        dark=np.uint8(rgb*.58)
        truth=dark.copy()
        for bit,color in ((1,(252,131,59)),(2,(65,229,249)),(4,(255,235,84))):
            truth[mask & (labels&8!=0) & (labels&bit!=0)]=color
        panels.append(truth[roi])
        for chart in (before,after):
            grid=np.zeros(mask.shape,np.uint8)
            H=np.array(chart["H"])
            for c in chart["cells"]:
                quad=project(H,np.array([c["u"],c["v"]])+UNIT)
                cv2.polylines(grid,[np.rint(quad-.5).astype(np.int32)],True,255,1)
            view=dark.copy()
            view[mask & (grid!=0)]=(78,247,161)
            panels.append(view[roi])
        for pos,data in enumerate(panels):
            sheet.paste(Image.fromarray(data).resize((279,250)),(14+289*pos,top+27))
    a.out.parent.mkdir(exist_ok=True,parents=True)
    sheet.save(a.out,quality=94)


if __name__=="__main__":
    main()
