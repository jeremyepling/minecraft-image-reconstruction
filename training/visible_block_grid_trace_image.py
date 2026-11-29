"""Draw the same native wall crop at each handoff of a saved reference-grid replay."""

import argparse
import gzip
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageOps

from engine.geometry import UNIT, project
from training.visible_block_reader_data import read, sha
from training.visible_block_reader_pilot_overlay import font


def render(run, fixtures, frame_id, wall, destination):
    case = next(case for case in read(fixtures)["cases"] if case["id"] == frame_id)
    image_path = Path(case["frame"]) / "rgb.png"
    if case["split"] != "validation" or sha(image_path) != case["rgb_sha256"]:
        raise ValueError("The screenshot must match its frozen validation receipt")
    proposal = read(run / "proposals.json")["cases"][frame_id][wall]
    with gzip.open(run / "replay" / "cases" / frame_id / "source-proposals.json.gz", "rt") as file:
        trace = json.load(file)["learned"][wall]
    visible = set(map(tuple, proposal["uv_cells"]))
    sampled = {(c["u"], c["v"]) for c in (trace.get("offered") or {}).get("cells", [])}
    retained = {(c["u"], c["v"]) for c in (trace.get("retained") or {}).get("cells", [])}
    if not retained <= sampled <= visible:
        raise ValueError("Wall cell lists disagree across handoffs")
    matrix = np.asarray(proposal["H"])
    quads = {uv: project(matrix, UNIT + uv) for uv in sorted(visible)}
    with Image.open(image_path) as file:
        source = file.convert("RGB")
    points = np.vstack(list(quads.values()))
    lo = np.maximum(0, np.floor(points.min(axis=0) - 18)).astype(int)
    hi = np.minimum(source.size, np.ceil(points.max(axis=0) + 18)).astype(int)
    crop = (*lo, *hi)
    panels = [
        ("Screenshot", None, None),
        (f"Reference grid · {len(visible)} faces", visible, "#7df0a1"),
        (f"Grid sampler · {len(sampled)} faces", sampled, "#66caff"),
        (f"Material check · {len(retained)} faces", retained, "#ffc978"),
    ]
    width, height = 320, 292
    canvas = Image.new("RGB", (width * len(panels), height + 96), "#18212b")
    draw = ImageDraw.Draw(canvas)
    draw.text((12, 8), "Which photographed faces reach the builder?", font=font(25), fill="white")
    draw.text((13, 44), f"{frame_id}  /  {wall}", font=font(16), fill="#c8d2dc")
    for i, (caption, cells, color) in enumerate(panels):
        annotated = source.copy()
        if cells:
            outline = ImageDraw.Draw(annotated)
            for uv in sorted(cells):
                corners = [tuple(point) for point in quads[uv]]
                outline.line([*corners, corners[0]], fill=color, width=2)
        tile = ImageOps.contain(annotated.crop(crop), (width - 10, height - 12))
        x = i * width
        canvas.paste(tile, (x + (width - tile.width) // 2, 70 + (height - tile.height) // 2))
        draw.text((x + 10, 69 + height), caption, font=font(17), fill=color or "white")
    destination.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(destination, quality=93)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("fixtures", type=Path)
    parser.add_argument("frame_id")
    parser.add_argument("wall")
    parser.add_argument("destination", type=Path)
    render(**vars(parser.parse_args()))
