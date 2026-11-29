"""Draw a native pilot view with first-hit polygons and paired material decisions."""
from argparse import ArgumentParser
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from benchmark.expanded_baseline import read


def font(size):
    for path in ("C:/Windows/Fonts/segoeui.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if Path(path).is_file():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)


def short(name):
    value = name.removeprefix("minecraft:").replace("waterlogged=false", "").replace("shape=straight", "")
    return value.replace(",,", ",").replace(",]", "]")


def draw_source_changes(frame, receipt, out):
    row = read(receipt)
    with Image.open(frame / "rgb.png") as original:
        pane = original.convert("RGB")
    draw = ImageDraw.Draw(pane)
    changed = row["evidence"]["changed"]
    for change in changed:
        for corners in change["source_quads"].values():
            xy = [tuple(p) for p in corners]
            color = (65, 242, 161) if change.get("strongly_supported") else (251, 154, 97)
            draw.line(xy+[xy[0]], fill=color, width=3)
    pane.thumbnail((1100, 700), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (pane.width, pane.height+115), "#151c21")
    canvas.paste(pane, (0, 53))
    draw = ImageDraw.Draw(canvas)
    label = row["id"].removeprefix("grid-").replace("-", " ").title()
    draw.text((16, 9), f"{label} • source-only state changes", font=font(24), fill="white")
    supported = sum(c.get("strongly_supported", False) for c in changed)
    draw.text((16, pane.height+65), f"{len(changed)} changed state assignments; {supported} have majority first-hit support and face IoU ≥ 0.50.",
              font=font(18), fill="#def1e4")
    out.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out, quality=92)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("frames", type=Path)
    parser.add_argument("cases", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--source-changes", action="store_true", help="Draw the source chart quads passed to the state matcher")
    args = parser.parse_args()
    if args.source_changes:
        draw_source_changes(args.frames, args.cases, args.out)
        return
    case = next(c for c in read(args.cases) if c["id"] == "offset-steps-noon")
    directory = args.frames / case["id"]
    labels = read(directory / "labels.json")
    rows = case["rows"]
    selected = []
    for test in (lambda r: "_log[axis=x]" in r["truth"], lambda r: "_stairs[" in r["truth"],
                 lambda r: "_slab[" in r["truth"], lambda r: "_log[axis=z]" in r["truth"],
                 lambda r: r["truth"] != r["guarded_states"]):
        row = next((r for r in rows if r not in selected and test(r)), None)
        if row:
            selected.append(row)
    with Image.open(directory / "rgb.png") as native:
        pane = native.convert("RGB")
    draw = ImageDraw.Draw(pane)
    for idx, row in enumerate(selected, 1):
        block = next(b for b in labels["blocks"] if b["xyz_local"] == row["xyz"])
        face = max((f for f in labels["faces"] if f["block"] == block["id"]), key=lambda f: f["visible_pixels"])
        xy = [tuple(p) for p in face["corners_px"]]
        color = (98, 255, 173) if row["truth"] == row["guarded_states"] else (255, 148, 111)
        draw.line(xy+[xy[0]], fill=color, width=4)
        center = tuple(sum(p[i] for p in xy)/4 for i in (0, 1))
        draw.text(center, str(idx), fill="white", stroke_width=3, stroke_fill="#13171b", font=font(28), anchor="mm")
    pane.thumbnail((960, 620), Image.Resampling.LANCZOS)
    image = Image.new("RGB", (max(1100, pane.width), pane.height+65+len(selected)*72), "#151c21")
    image.paste(pane, ((image.width-pane.width)//2, 55))
    draw = ImageDraw.Draw(image)
    draw.text((20, 10), "Offset Steps • clear noon • known first-hit quads", font=font(27), fill="white")
    for i, row in enumerate(selected):
        y = pane.height+62+i*72
        draw.text((20, y), f"{i+1}.  Server state   {short(row['truth'])}", font=font(20), fill="white")
        draw.text((50, y+28), f"Ordinary   {short(row['ordinary'])}     •     State atlas   {short(row['guarded_states'])}",
                  font=font(18), fill="#d0d9e0")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    image.save(args.out, quality=91)


if __name__ == "__main__":
    main()

