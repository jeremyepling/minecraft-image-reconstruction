"""Render labeled evidence from an audited native grid curriculum capture."""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from benchmark.floating_dense_grid_data import read, sha


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--case", required=True, action="append")
    args = parser.parse_args()
    data = read(args.capture / "grid-manifest.json")
    rows = {row["id"]: row for row in data["frames"]}
    title_font = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 21)
    note_font = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 17)
    width, height = 768, 432
    row_height = height + 78
    board = Image.new("RGB", (2 * width + 36, 20 + row_height * len(args.case)), "#17212a")
    draw = ImageDraw.Draw(board)
    for i, marker in enumerate(args.case):
        folder = args.capture / "frames" / marker
        row = rows[marker]
        frame = read(folder / "frame.json")
        assert sha(folder / "frame.json") == row["frame_sha256"], marker
        assert sha(folder / "rgb.png") == frame["files"]["rgb.png"], marker
        path = folder / "grid-junctions.json"
        assert sha(path) == row["grid_junctions_sha256"], marker
        points = read(path)["junctions"]
        with Image.open(folder / "rgb.png") as original:
            image = original.convert("RGB")
        native = image.resize((width, height), Image.Resampling.LANCZOS)
        annotated = native.copy()
        annotation = ImageDraw.Draw(annotated)
        for point in points:
            x, y = point["pixel_xy"]
            x, y = x * width / image.width, y * height / image.height
            color = "#daa8ff" if point["direction"] in ("up", "down") else "#59e4ab"
            annotation.ellipse((x - 2, y - 2, x + 2, y + 2), fill=color, outline="#152029")
        y = i * row_height + 15
        draw.text((12, y), f"{marker}  [{row['split']}]", font=title_font, fill="white")
        draw.text((12, y + 30), "Native screenshot", font=note_font, fill="#dcebf5")
        draw.text((width + 24, y + 30), "Reference junctions  |  green: walls  ·  purple: decks",
                  font=note_font, fill="#dcebf5")
        board.paste(native, (12, y + 55))
        board.paste(annotated, (width + 24, y + 55))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    board.save(args.output)


if __name__ == "__main__":
    main()
