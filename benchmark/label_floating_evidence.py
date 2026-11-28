"""Create labeled presentation PNGs from a local Floating review or a single image."""

import argparse
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from PIL import Image, ImageDraw, ImageFont


FRONT_ID = re.compile(r"front-(\d+)-(.+)-(?:full|decorative)-(?:noon|morning|afternoon)")
ASSET_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*")


def build_title(case_id, fallback=None):
    match = FRONT_ID.fullmatch(case_id)
    if match:
        number, build = match.groups()
        return f"{build.replace('-', ' ').title()} {number}"
    return fallback or case_id


def label_font(size):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def label_image(source, destination, case_id, layer, *, title=None):
    """Add a separate banner while keeping all native image pixels intact."""
    if source.resolve() == destination.resolve():
        raise ValueError("Choose a different path for the labeled copy")
    readable = build_title(case_id, title)
    heading = f"{readable}  |  {layer}"
    identifier = case_id if readable != case_id else ""
    headline, detail = label_font(26), label_font(16)
    with Image.open(source) as opened:
        native = opened.convert("RGB")
    padding, banner = 16, 70 if identifier else 48
    width = max(native.width, round(max(headline.getlength(heading), detail.getlength(identifier))) + 2 * padding + 2)
    labeled = Image.new("RGB", (width, native.height + banner), "#16212b")
    labeled.paste(native, (0, banner))
    draw = ImageDraw.Draw(labeled)
    draw.text((padding, 9), heading, fill="#ffffff", font=headline)
    if identifier:
        draw.text((padding, 43), identifier, fill="#d0e1ef", font=detail)
    destination.parent.mkdir(parents=True, exist_ok=True)
    labeled.save(destination, format="PNG")


def label_review_images(manifest, assets, destination, *, case_id=None):
    count = 0
    cases = [case for case in manifest["cases"] if case_id is None or case["id"] == case_id]
    if case_id is not None and not cases:
        raise ValueError(f"No review case named {case_id}")
    for case in cases:
        marker = case["id"]
        if not ASSET_NAME.fullmatch(marker):
            raise ValueError(f"Invalid review case ID: {marker}")
        for mode in case["modes"]:
            filename = urlsplit(mode["url"]).path.rsplit("/", 1)[-1]
            if not ASSET_NAME.fullmatch(filename):
                raise ValueError(f"Invalid review image name: {filename}")
            label_image(assets / marker / filename, destination / marker / Path(filename).with_suffix(".png"),
                        marker, mode["label"], title=case["title"])
            count += 1
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Local review output folder or standalone screenshot")
    parser.add_argument("--case", help="A specific run case ID or the standalone image's build name and number")
    parser.add_argument("--layer", help="The layer or method shown in a standalone image")
    parser.add_argument("--out", type=Path, help="Output folder for a review or PNG path for a standalone image")
    args = parser.parse_args()
    source = args.input
    if source.is_dir():
        manifest = json.loads((source / "manifest.json").read_text(encoding="utf-8-sig"))
        destination = args.out or source / "labeled"
        count = label_review_images(manifest, source / "assets", destination, case_id=args.case)
        print(f"Labeled {count} images in {destination.resolve()}")
    else:
        if not (args.case and args.layer):
            parser.error("A standalone image requires --case and --layer.")
        destination = args.out or source.with_name(f"{source.stem}-labeled.png")
        label_image(source, destination, args.case, args.layer)
        print(destination.resolve())


if __name__ == "__main__":
    main()
