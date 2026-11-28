"""Draw matched Crane crops from the golden-grid experiment's private receipts."""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from benchmark.expanded_baseline import read
from benchmark.floating_package_rechecks import native_mask
from benchmark.front100_grid_skew import chart_support, golden_plane
from engine.geometry import project


CASE = "front-081-crane-full-noon"
BOXES = [(360, 100, 540, 245), (365, 620, 545, 765), (988, 245, 1168, 390)]
CAPTIONS = ["A   Upper tower", "B   Lower tower", "C   Right arm"]
SCALE = 2
BG = "#141a22"
FG = "#f7f8fa"
ACCENT = "#4fe2ec"


def font(size, bold=False):
    for family in (("segoeuib.ttf" if bold else "segoeui.ttf"),
                   ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")):
        try:
            return ImageFont.truetype(family, size)
        except OSError:
            continue
    return ImageFont.load_default(size=size)


def seam_distance(H, xy):
    inv = np.linalg.inv(H)
    uv = project(inv, xy)
    by_axis = []
    for axis in (0, 1):
        index = np.rint(uv[..., axis])
        lines = inv[axis] - index[..., None] * inv[2]
        dist = abs((lines[..., :2] * xy).sum(-1) + lines[..., 2]) / np.linalg.norm(lines[..., :2], axis=-1)
        by_axis.append(dist)
    return np.minimum(*by_axis), uv


def crop_panel(source, box, H, exact, allowed, owners):
    image = source.crop(box)
    out_size = tuple(SCALE * n for n in image.size)
    image = image.resize(out_size, Image.Resampling.NEAREST)
    if H is None:
        return image
    y, x = np.indices(out_size[::-1])
    xy = np.stack((box[0] + (x + .5) / SCALE, box[1] + (y + .5) / SCALE), axis=-1)
    inside = allowed[np.floor(xy[..., 1]).astype(int), np.floor(xy[..., 0]).astype(int)]
    candidate_dist, _ = seam_distance(H, xy)
    exact_dist, uv = seam_distance(exact, xy)
    # Native raster ownership on opposite sides establishes which ideal grid
    # lines are actual visible seams in this crop. Exclude occluding boundaries.
    axis = np.argmin(abs(uv - np.rint(uv)), axis=-1)
    across = np.eye(2)[axis] * .12
    near = uv.copy()
    np.put_along_axis(near, axis[..., None], np.take_along_axis(np.rint(uv), axis[..., None], axis=-1), axis=-1)
    def face_at(p):
        q = np.floor(project(exact, p)).astype(int)
        x = q[..., 0].clip(0, allowed.shape[1] - 1)
        y = q[..., 1].clip(0, allowed.shape[0] - 1)
        return np.where(allowed[y, x], owners[y, x], 0)
    first, second = face_at(near - across), face_at(near + across)
    seam = (first > 0) & (second > 0) & (first != second)
    pixels = np.asarray(image).copy()
    pixels[inside & (candidate_dist <= .85)] = [15, 55, 67]
    pixels[inside & (candidate_dist <= .53)] = [11, 221, 243]
    white = inside & seam & (((x + y) // 6) % 2 == 0)
    pixels[white & (exact_dist <= .83)] = [38, 38, 38]
    pixels[white & (exact_dist <= .54)] = [255, 255, 255]
    return Image.fromarray(pixels)


def draw_sheet(baseline, experiment, title, output):
    entry = next(e for e in read(baseline / "fixtures.json")["cases"] if e["id"] == CASE)
    evidence = read(experiment / "measure" / (CASE + ".json"))
    source = Image.open(entry["variants"]["original"]["image"]).convert("RGB")
    case = baseline / "original" / CASE
    chart = next(c for c in read(case / "charts.json")["charts"] if c["id"] == evidence["chart"])
    planes = read(case / "source-handoff/surfaces.json")["planes"]
    plane = next(p for p in planes if p["id"] == chart["id"])
    support = chart_support(chart, native_mask(plane, source.size))
    _, owners, faces, _ = golden_plane(Path(entry["frame"]), chart, support)
    allowed = support & np.isin(owners, [face["id"] for face in faces])
    warps = {k: np.asarray(v) for k, v in evidence["warps"].items()}
    panel_w, panel_h, gap, margin = 360, 290, 12, 24
    sheet = Image.new("RGB", (2 * margin + 4 * panel_w + 3 * gap, 1306), BG)
    draw = ImageDraw.Draw(sheet)
    draw.text((margin, 12), f"Crane 081   |   {title}", font=font(32, True), fill=FG)
    draw.text((margin, 58), CASE + "   ·   native screenshot crops at 2×", font=font(17), fill="#c2cbd7")
    overview = source.resize((288, 180), Image.Resampling.LANCZOS)
    lines = ImageDraw.Draw(overview)
    for i, box in enumerate(BOXES):
        rect = tuple(round(pixel / 5) for pixel in box)
        lines.rectangle(rect, outline="#ffcf63", width=2)
        lines.text((rect[0], rect[1]-16), chr(65+i), font=font(13, True), fill="#ffdc80",
                   stroke_width=1, stroke_fill=BG)
    sheet.paste(overview, (margin, 88))
    text_x = margin + 314
    draw.text((text_x, 96), "Measured wall grid", font=font(22, True), fill=FG)
    draw.text((text_x, 134), "Cyan solid lines trace the tested grid. White dashes mark recorded visible block seams.",
              font=font(20), fill=FG)
    draw.text((text_x, 167), "The skew correction keeps both local block widths and the same grid coordinates at the anchor.",
              font=font(20), fill=FG)
    corners = evidence["alignment"]
    old = corners["identity"]["corner_numbered_px"]
    corrected = corners["skew"]["corner_numbered_px"]
    draw.text((text_x, 206), f"Across {old['n']} matched corners, median error falls from {old['median']:.1f} to "
              f"{corrected['median']:.1f} native pixels. The full gold grid aligns all corners.",
              font=font(18), fill=ACCENT)
    columns = [(None, "Source crop"), ("identity", "Original grid"), ("skew", "Gold skew only"), ("exact", "Full gold grid")]
    for i, (_, label) in enumerate(columns):
        draw.text((margin + i * (panel_w + gap), 284), label, font=font(21, True), fill=FG)
    for i, (box, label) in enumerate(zip(BOXES, CAPTIONS, strict=True)):
        top = 321 + i * 329
        draw.text((margin, top), label, font=font(17, True), fill="#ffdc80")
        for j, (arm, _) in enumerate(columns):
            panel = crop_panel(source, box, warps.get(arm), warps["exact"], allowed, owners)
            sheet.paste(panel, (margin + j * (panel_w + gap), top + 28))
    output.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(output)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for key in ("baseline", "experiment", "output"):
        p.add_argument("--" + key, required=True, type=Path)
    p.add_argument("--title", required=True)
    args = p.parse_args()
    draw_sheet(args.baseline, args.experiment, args.title, args.output)
