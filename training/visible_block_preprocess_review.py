"""Review the exact tensors and native geometry of four development wall examples."""

import argparse
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

from engine.geometry import UNIT, project
from training.visible_block_pilot_features import CHIP, prepare_wall
from training.visible_block_reader_data import read, sha


def choose_rows(index):
    rows = [row for row in index["walls"] if row["valid"] and min(row["dimensions"]) >= 2]
    receipts = {row["id"]: read(Path(row["frame"]) / "frame.json") for row in rows}
    requested = (
        ("Low contrast", lambda r, c: c["palette_id"] in {"concrete", "terracotta"}),
        ("Repeated mortar", lambda r, c: c["palette_id"] in {"masonry", "tuff", "deepslate"}),
        ("Oblique wall", lambda r, c: c["angle"] in {"left", "right"}),
        ("Decorative occlusion", lambda r, c: r["condition"] == "decorative"
         and r["counts"]["nearer_or_ambiguous"] > 0),
    )
    used = set()
    for case, predicate in requested:
        choices = [row for row in rows if row["id"] not in used and predicate(row, receipts[row["id"]])]
        if not choices:
            raise ValueError(f"No audited development wall for {case}")
        row = max(choices, key=lambda r: (
            r["counts"]["nearer_or_ambiguous"] if case == "Decorative occlusion" else r["counts"]["seen_own_face"],
            r["eligible"], r["id"], r["wall"],
        ))
        used.add(row["id"])
        yield case, row, receipts[row["id"]]


def annotate_grid(draw, quad, dims, convert):
    width, height = map(int, dims)
    h = cv2.getPerspectiveTransform(np.float32(UNIT * dims), np.float32(quad))
    for x in range(width + 1):
        draw.line([convert(point) for point in project(h, np.array(((x, 0), (x, height))))],
                  fill="#48f5b1", width=1)
    for y in range(height + 1):
        draw.line([convert(point) for point in project(h, np.array(((0, y), (width, y))))],
                  fill="#48f5b1", width=1)


def visualize(index_path, output):
    from benchmark.visible_block_training_score import SourceWallInputs

    rows = list(choose_rows(read(index_path)))
    sheet = Image.new("RGB", (1170, 311 * len(rows)), "#101923")
    text = ImageDraw.Draw(sheet)
    receipt = []
    for index, (description, row, frame) in enumerate(rows):
        source = Path(row["frame"]) / "rgb.png"
        base = Path(row["baseline"]) / "original" / row["id"]
        inputs = SourceWallInputs.load(source, base)
        mask = inputs.all_wall_masks[row["wall"]]
        native = prepare_wall(inputs.rgb, mask)
        file = index_path.parent / row["file"]
        if sha(file) != row["sample_sha256"] or sha(source) != row["rgb_sha256"]:
            raise ValueError(f"Preview source differs from the audited example {row['id']}")
        with np.load(file, allow_pickle=False) as sample:
            if not (np.array_equal(sample["image"], native.image)
                    and np.array_equal(sample["lo"], native.lo)
                    and np.array_equal(sample["span"], native.span)):
                raise ValueError(f"Example tensors differ from screenshot-only preprocessing: {row['id']}")
            dims, support = sample["dims"], sample["support"]
            quad = sample["quad"] * native.span + native.lo
            recovered = (quad - native.lo) / native.span
            if not np.allclose(recovered, sample["quad"], atol=1e-6):
                raise ValueError(f"Projected label does not round-trip: {row['id']}")

        top = 311 * index
        title = f"{description}    {row['id']} / {row['wall']}    {int(dims[0])} x {int(dims[1])}"
        text.text((12, top + 10), title, fill="#edf4fb", font_size=15)
        c = Image.fromarray(inputs.rgb).resize((400, 250), Image.Resampling.LANCZOS)
        cv = ImageDraw.Draw(c)
        sx, sy = 400 / inputs.rgb.shape[1], 250 / inputs.rgb.shape[0]
        annotate_grid(cv, quad, dims, lambda xy: (float(xy[0] * sx), float(xy[1] * sy)))
        for x, y in native.native_origins:
            cv.rectangle((x * sx, y * sy, (x + CHIP) * sx, (y + CHIP) * sy), outline="#ffcc81", width=2)
        sheet.paste(c, (12, top + 50))
        rgba = native.image[:, :, 4:8]
        crop = Image.fromarray(rgba[:, :, :3]).resize((250, 250), Image.Resampling.NEAREST)
        crop_draw = ImageDraw.Draw(crop)
        annotate_grid(crop_draw, quad, dims,
                      lambda xy: tuple((np.asarray(xy) - native.lo) / native.span * 250))
        contours, _ = cv2.findContours((rgba[:, :, 3] >= 127).astype(np.uint8), cv2.RETR_LIST,
                                       cv2.CHAIN_APPROX_SIMPLE)
        for contour in contours:
            points = [tuple((point[0] + .5) * 250 / rgba.shape[0]) for point in contour]
            if len(points) >= 2:
                crop_draw.line(points + points[:1], fill="#fa8ca9", width=1)
        sheet.paste(crop, (423, top + 50))
        detail = Image.fromarray(native.image[:, :, 8:]).resize((250, 250), Image.Resampling.NEAREST)
        sheet.paste(detail, (684, top + 50))
        supervision = np.zeros((*support.shape, 3), dtype=np.uint8)
        supervision[support < 0] = (73, 84, 106)
        supervision[(support >= 0) & (support < .5)] = (231, 175, 94)
        supervision[support >= .5] = (72, 227, 164)
        sheet.paste(Image.fromarray(supervision).resize((214, 214), Image.Resampling.NEAREST), (945, top + 50))
        for x, label in ((12, "Whole image and native chip bounds"), (423, "Model wall crop and target grid"),
                         (684, "Exact native RGB chips"), (945, "Occupied / clear / unknown")):
            text.text((x, top + 33), label, fill="#c8d5e3")
        for x, color, label in ((945, "#48e3a4", "Occupied"), (1021, "#e7af5e", "Clear"),
                                (1079, "#49546a", "Unknown")):
            text.rectangle((x, top + 275, x + 8, top + 285), fill=color)
            text.text((x + 12, top + 273), label, fill="#c8d5e3")
        record = dict(description=description, frame=row["id"], wall=row["wall"], palette=frame["palette_id"],
                      angle=frame["angle"], category=row["category"], rgb_sha256=row["rgb_sha256"],
                      example_sha256=row["sample_sha256"], native_origins=native.native_origins,
                      visible_pixel_counts=row["counts"], tensors_bit_exact=True, coordinates_round_trip=True)
        receipt.append(record)
    output.mkdir(parents=True, exist_ok=True)
    sheet.save(output / "native-wall-preprocessing.jpg", quality=94)
    (output / "native-wall-preprocessing.json").write_text(
        json.dumps(dict(index_sha256=sha(index_path), examples=receipt), indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--index", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    visualize(args.index, args.out)
