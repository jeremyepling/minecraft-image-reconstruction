"""Render matched native source-grid evidence and first-hit footprint attribution for Crane."""
import argparse
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from benchmark.expanded_baseline import read, save
from benchmark.floating_package_rechecks import native_mask
from engine.geometry import project, UNIT


def draw_grid(rgb, chart, color):
    canvas = rgb.copy()
    uv = np.array([[c["u"], c["v"]] for c in chart["cells"]])
    quad = np.rint(project(np.asarray(chart["H"]), uv[:,None,:] + UNIT)).astype("int32")
    cv2.polylines(canvas, list(quad), True, color, 1, cv2.LINE_AA)
    return canvas


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    for a in ("fixtures", "root", "out"):
        cli.add_argument(a, type=Path)
    opt = cli.parse_args()
    marker = "front-081-crane-full-noon"
    entry = next(e for e in read(opt.fixtures)["cases"] if e["id"] == marker)
    rgb = np.asarray(Image.open(entry["variants"]["original"]["image"]).convert("RGB"))
    case = {arm:opt.root / arm / marker for arm in ("noop","candidate")}
    masks = {}
    for k, path in case.items():
        p = read(path/"inputs/sky/input/source-handoff/surfaces.json")["planes"]
        masks[k] = native_mask(next(row for row in p if row["id"]=="mask-0"), rgb.shape[1::-1])
    def img_chart(arm, chart_id, kind):
        return read(case[arm]/"ordinary/chart-evidence"/(chart_id+"-"+kind+".json.gz"))
    grown = img_chart("candidate","mask-0","expanded")
    alt = img_chart("candidate","mask-0","contracted-option")
    winner = next(s["winner"] for s in read(case["candidate"]/"trace.json")["arms"]["ordinary"]["option_sets"]
                  if s["chart_id"]=="mask-0")
    polygon = np.rint(winner["quad"]).astype("int32")
    region = np.zeros(rgb.shape[:2],"uint8")
    cv2.fillConvexPoly(region, polygon, 1)
    frame = Path(entry["frame"])
    with np.load(frame/"labels.npz") as fields:
        face = fields["face_id"]
    labels = read(frame / "labels.json")
    faces = {f["id"]:f for f in labels["faces"]}
    materials = {b["id"]:b["block_id"] for b in labels["blocks"]}
    ids, counts = np.unique(face[region != 0],return_counts=True)
    visible = sum(counts[ids!=0])
    distribution = {int(i):int(n) for i,n in zip(ids,counts) if i}
    face_area = np.bincount(face.ravel())
    interior_cells = sum(n >= .9*face_area[i] for i,n in distribution.items())
    facets = {}
    material_pixels = {}
    for i,n in distribution.items():
        k = faces[i]["direction"]
        facets[k] = facets.get(k,0) + n
        material = materials[faces[i]["block"]]
        material_pixels[material] = material_pixels.get(material, 0) + n
    inv = np.linalg.inv(np.asarray(grown["H"]))
    uv = project(inv, np.asarray(winner["quad"]))
    u_span, v_span = np.ptp(uv, axis=0)
    source = rgb.copy()
    outline = masks["candidate"].astype("uint8")
    contours = cv2.findContours(outline,cv2.RETR_LIST,cv2.CHAIN_APPROX_SIMPLE)[0]
    cv2.drawContours(source, contours, -1, (255,180,50), 1, cv2.LINE_AA)
    cv2.polylines(source,[polygon],True,(255,64,117),4,cv2.LINE_AA)
    baseline = draw_grid(rgb,img_chart("noop","mask-0","expanded"),(83,235,255))
    good = draw_grid(rgb,grown,(83,235,255))
    bad = draw_grid(rgb,alt,(255,117,75))
    for a in (good,bad):
        cv2.polylines(a,[polygon],True,(255,68,110),4,cv2.LINE_AA)
    fontpath = Path("C:/Windows/Fonts/segoeui.ttf")
    font = ImageFont.truetype(str(fontpath),19) if fontpath.exists() else ImageFont.load_default()
    panels = [(source,"DA3 mask-0 outline and winning source tile (pink)"),
              (baseline,"V2 expanded grid, 1,186 cells"),
              (good,"DA3 expanded grid, 1,169 cells before contraction"),
              (bad,"DA3 replacement grid, 24 cells after contraction")]
    sheet = Image.new("RGB",(1280,2*(415+35)),(20,23,28))
    pen = ImageDraw.Draw(sheet)
    for idx,(panel,title) in enumerate(panels):
        x,y=idx%2*640,idx//2*450
        pen.text((x+10,y+3),title,font=font,fill="white")
        img = Image.fromarray(panel).crop((40,60,1150,845))
        img.thumbnail((640,415),Image.Resampling.LANCZOS)
        sheet.paste(img,(x+(640-img.width)//2,y+33))
    opt.out.mkdir(parents=True,exist_ok=True)
    sheet.save(opt.out/"crane-source-grids.jpg",quality=93)
    bx0,by0=polygon.min(0)-12
    bx1,by1=polygon.max(0)+13
    patch=[int(bx0),int(by0),int(bx1),int(by1)]
    boundary = np.zeros_like(face,dtype=bool)
    boundary[:,1:] |= face[:,1:] != face[:,:-1]
    boundary[1:,:] |= face[1:,:] != face[:-1,:]
    ref=rgb.copy()
    ref[boundary & (face>0)] = [66,241,239]
    for a in (ref,source):
        cv2.polylines(a,[polygon],True,(255,64,117),2,cv2.LINE_AA)
    zoom=Image.new("RGB",(960,400),(20,23,28))
    draw=ImageDraw.Draw(zoom)
    for i,(pic,caption) in enumerate(((source,"Source proposal"),(ref,"Native first-hit face boundaries"))):
        z=Image.fromarray(pic).crop(patch)
        z.thumbnail((465,345))
        z=z.resize((int(z.width*min(465/z.width,345/z.height)),
                    int(z.height*min(465/z.width,345/z.height))),Image.Resampling.NEAREST)
        draw.text((i*480+6,4),caption,font=font,fill="white")
        zoom.paste(z,(i*480+(480-z.width)//2,40))
    zoom.save(opt.out/"crane-winning-tile.png")
    save(opt.out/"crane-source-measurements.json",dict(id=marker, offer=winner, polygon_pixels=int(region.sum()),
         first_hit_pixels=int(visible), face_count=len(distribution), near_complete_faces=int(interior_cells),
         max_face_fraction=float(max(distribution.values())/visible), face_direction_pixels=facets, material_pixels=material_pixels,
         face_ids_by_visible_pixels=sorted(distribution.items(), key=lambda row:-row[1]),
         grown_grid_span_uv=[float(u_span),float(v_span)],
         mask_overlap=dict(v2=int(masks["noop"].sum()),da3=int(masks["candidate"].sum()),
                           intersection=int((masks["noop"]&masks["candidate"]).sum()),
                           union=int((masks["noop"]|masks["candidate"]).sum())),
         zoom_native_bbox=patch))


if __name__=="__main__":
    main()
