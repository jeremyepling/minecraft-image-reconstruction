"""Make a native RGB/label/prediction comparison on fixed physical-seam windows."""
import argparse
from pathlib import Path

import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont
import torch

from benchmark.floating_dense_grid_data import read, build_labels, fixtures
from benchmark.floating_dense_grid_reader import GridReader, feed


def overlay(rgb, bits, valid):
    base = rgb.astype(float) * .54
    base[~valid] *= .3
    for mask, color in zip(bits, [(255,103,57), (61,225,252), (255,237,62)]):
        painted = mask & valid
        base[painted] = np.asarray(color)*.88 + base[painted]*.12
    return Image.fromarray(base.astype(np.uint8)).resize((160,160),Image.Resampling.NEAREST)


def grid_examples(bank,out):
    from benchmark.expanded_baseline import read as archive
    from benchmark.floating_package_rechecks import border_filter,native_mask
    from benchmark.floating_seam_phase_replay import source_file
    from benchmark.texture_grid_support import empirical_cells
    from engine.floating_appearance_grid import _fit_chart
    from engine.floating_sky import sky_support

    selected = (("front-041-windmill-full-noon","mask-0","Windmill 041"),
                ("front-084-vault-full-noon","mask-0","Vault 084"),
                ("test-twinspire1-earth-low-left","mask-1","Twinspire 1"))
    cases = {c["id"]:c for _,_,c,_ in fixtures(bank)}
    rows = {r["case"]:r for r in archive(out/"heldout-pure/decoded.json.gz")}
    sheet = Image.new("RGB",(1000,798),"#15191d")
    draw = ImageDraw.Draw(sheet)
    try:
        title,font = ImageFont.truetype("arial.ttf",21),ImageFont.truetype("arial.ttf",15)
    except OSError:
        title=font=ImageFont.load_default()
    draw.text((14,12),"Where a replacement ruler gains or loses visible blocks",font=title,fill="white")
    for x,name in zip((15,260,505,750),("Source crop","Recorded internal seams","Existing ruler","Dense-chosen ruler")):
        draw.text((x,50),name,font=font,fill="white")
    for idx,(key,cid,label) in enumerate(selected):
        case,row = cases[key],rows[key]
        rgb,dense = build_labels(case)
        route = bank/("guard-"+row["cohort"])/"appearance/original"/key/"charts.json"
        chart = next(c for c in read(route)["charts"] if c["id"]==cid)
        planes = read(source_file(bank,row["cohort"],case))["planes"]
        plane = next(p for p in planes if p["id"]==cid)
        sky = sky_support(Image.fromarray(rgb))
        mask = native_mask(plane,rgb.shape[1::-1]) & ~sky
        H = np.asarray(row["changes"]["network"][cid]["H"])
        new = border_filter([_fit_chart(plane,chart,dict(H=H),chart["method"],mask,rgb)],sky)[0][0]
        verified = empirical_cells(new,rgb)
        new["cells"] = [c for c in new["cells"] if (c["u"],c["v"]) in verified]
        trace = row["trace"]["network"][cid]
        assert (len(chart["cells"]),len(new["cells"])) == (trace["original"], trace["shifted"])
        distance = cv2.distanceTransform(mask.astype(np.uint8),cv2.DIST_L2,5)
        cy,cx = np.unravel_index(np.argmax(distance),mask.shape)
        x,y = int(np.clip(cx-110,0,rgb.shape[1]-220)),int(np.clip(cy-95,0,rgb.shape[0]-190))
        roi = np.s_[y:y+190,x:x+220]
        images = [Image.fromarray(rgb[roi])]
        crop = (rgb[roi].astype(float)*.55).astype(np.uint8)
        for i,color in enumerate(((255,103,57),(61,225,252),(255,237,62))):
            crop[(dense[roi] & (1<<i)!=0) & (dense[roi] & 8 !=0)] = color
        images.append(Image.fromarray(crop))
        for c in (chart,new):
            grid = np.zeros(mask.shape,np.uint8)
            for cell in c["cells"]:
                u,v = cell["u"],cell["v"]
                quad = np.float32([[[u,v],[u+1,v],[u+1,v+1],[u,v+1]]])
                corners = np.rint(cv2.perspectiveTransform(quad,np.asarray(c["H"]))[0]-.5).astype(np.int32)
                cv2.polylines(grid,[corners],True,255,1)
            crop = (rgb[roi].astype(float)*.67).astype(np.uint8)
            crop[(grid[roi]!=0)&mask[roi]] = (74,244,176)
            images.append(Image.fromarray(crop))
        top = 78+idx*239
        delta = row["paired"]["network"]
        caption = f"{label}   {cid}   |   {trace['original']} to {trace['shifted']} verified cells   |   whole build {delta['gained']-delta['lost']:+d} correct, {delta['extras_added']-delta['extras_removed']:+d} extras"
        draw.text((15,top),caption,font=font,fill="#cdd8e0")
        for x_pos,image in zip((15,260,505,750),images):
            sheet.paste(image.resize((235,203),Image.Resampling.NEAREST),(x_pos,top+26))
    sheet.save(out/"grid-overlays.jpg",quality=94)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("out",type=Path)
    p.add_argument("--bank",type=Path)
    a = p.parse_args()
    model = GridReader().cuda()
    model.load_state_dict(torch.load(a.out/"dense-grid.pt",weights_only=True))
    model.eval()
    manifest = read(a.out/"manifest.json")
    thresholds = read(a.out/"native.json")["validation_thresholds"]["reader"]
    rows = [next(row for row in manifest if row["family"] == family and row["cohort"] == cohort)
            for family,cohort in (("windmill","noon"),("vault","noon"),("arcbridge","new-layouts"),("cloister","new-layouts"))]
    canvas = Image.new("RGB",(726,780),"#15191d")
    draw = ImageDraw.Draw(canvas)
    try:
        title = ImageFont.truetype("arial.ttf", 20)
        font = ImageFont.truetype("arial.ttf", 15)
    except OSError:
        title = font = ImageFont.load_default()
    draw.text((14,12),"Reading photographed wall grids",font=title,fill="white")
    draw.text((14,42),"Orange: horizontal seams     Cyan: vertical seams     Yellow: corners     Dark: unknown / abstained",
              font=font,fill="#e1e8ee")
    for x, label in ((195,"Source crop"),(369,"First-hit labels"),(544,"Dense reader")):
        draw.text((x,77),label,font=font,fill="white")
    for index,row in enumerate(rows):
        with np.load(a.out/"crops"/(row["id"]+".npz")) as z:
            labels = z["labels"]
            # Show a reproducible seam-rich crop. Prediction plays no role in selection.
            counts = ((labels & 4) != 0).sum((1,2))
            q = int(np.argsort(counts)[3*len(counts)//4])
            target, rgb, origin = labels[q],z["rgb"][q],z["coords"][q]
        with torch.inference_mode():
            logits = model(feed(torch.from_numpy(rgb[None]).cuda()))[0].sigmoid().cpu().numpy()
        actual = [(target & n) != 0 for n in (1,2,4)]
        predicted = [logits[i]>=thresholds[h] for i,h in enumerate(("horizontal","vertical","corner"))]
        y = 103+index*168
        draw.text((14,y+35),row["family"].title(),font=title,fill="white")
        draw.text((14,y+62),row["split"].title()+" family",font=font,fill="#b8c5cf")
        draw.text((14,y+84),f"x {origin[1]}, y {origin[0]}",font=font,fill="#b8c5cf")
        canvas.paste(Image.fromarray(rgb).resize((160,160),Image.Resampling.NEAREST),(192,y))
        canvas.paste(overlay(rgb,actual,(target & 8)!=0),(367,y))
        canvas.paste(overlay(rgb,predicted,logits[3]>=thresholds["support"]),(542,y))
    canvas.save(a.out/"native-examples.jpg",quality=94)
    if a.bank:
        grid_examples(a.bank,a.out)


if __name__ == "__main__":
    main()
