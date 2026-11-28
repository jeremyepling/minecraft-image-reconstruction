"""Draw saved grid exports on an identical source crop and apply the Floating image labeler."""

import argparse
from collections import defaultdict
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from benchmark.expanded_baseline import digest, read
from benchmark.mobile_surface_evidence import export_support, parent


def read_export(folder, source_sha):
    case = read(folder / 'case.json')
    if case['source_sha256'] != source_sha:
        raise ValueError('The two exports and the source image must share the same hash')
    assembly = read(folder / 'assembly.json')
    charts = read(folder / 'oriented-charts.json')['charts']
    surfaces = defaultdict(lambda: {'exports': {}, 'decisions': []})
    for chart in charts:
        surfaces[parent(chart['id'])]
    export_support(surfaces, charts, 'review', dict(assembly, folder=folder))
    cells = [cell for surface in surfaces.values() for cell in surface['exports']['review']['cells']]
    return cells, case['score']['geometry']['strict']


def overlay(image, cells, color):
    layer = Image.new('RGBA', image.size)
    draw = ImageDraw.Draw(layer)
    edges = set()
    for cell in cells:
        vertices = [tuple(p) for p in cell['quad']]
        for a, b in zip(vertices, vertices[1:] + vertices[:1], strict=True):
            edges.add(tuple(sorted((a, b))))
    for edge in edges:
        draw.line(edge, fill=color, width=1)
    return Image.alpha_composite(image.convert('RGBA'), layer).convert('RGB')


def sheet(image, baseline, challenger, crop, title):
    a, before = baseline
    b, after = challenger
    panels = [image, overlay(image, a, (255, 167, 64, 175)), overlay(image, b, (80, 240, 250, 235))]
    labels = ['Source screenshot', 'Baseline', title]
    counts = ['', f"{before['correct']:,} correct   ·   {before['extras']:,} extras",
              f"{after['correct']:,} correct   ·   {after['extras']:,} extras"]
    panels = [p.crop(crop) for p in panels]
    width, height = panels[0].size
    scale = min(1., 610 / width)
    width, height = round(width * scale), round(height * scale)
    pad, header = 12, 62
    result = Image.new('RGB', (width * 3 + pad * 4, height + header + pad), '#111820')
    draw = ImageDraw.Draw(result)
    bold, copy = ImageFont.load_default(size=22), ImageFont.load_default(size=17)
    for index, panel in enumerate(panels):
        x = pad + (width + pad) * index
        draw.text((x, 10), labels[index], font=bold, fill='#f0f3f6')
        draw.text((x, 36), counts[index], font=copy, fill='#b7cad9')
        result.paste(panel.resize((width, height), Image.Resampling.LANCZOS), (x, header))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ('fixtures', 'baseline', 'challenger', 'labeler', 'out'):
        parser.add_argument('--' + arg, type=Path, required=True)
    parser.add_argument('--case', required=True)
    parser.add_argument('--title', required=True)
    parser.add_argument('--crop', nargs=4, type=int, help='Identical native-pixel crop for all three panels')
    args = parser.parse_args()
    case = next(c for c in read(args.fixtures)['cases'] if c['id'] == args.case)
    src = Path(case['variants']['original']['image'])
    sha = digest(src)
    if sha != case['rgb_sha256']:
        raise ValueError('Source image differs from the frozen fixture')
    with Image.open(src) as opened:
        image = opened.convert('RGB')
    crop = args.crop or (0, 0, *image.size)
    x0, y0, x1, y1 = crop
    if not (0 <= x0 < x1 <= image.width and 0 <= y0 < y1 <= image.height):
        parser.error('Crop must be inside the source image')
    baseline = read_export(args.baseline / 'original' / args.case, sha)
    challenger = read_export(args.challenger / 'original' / args.case, sha)
    label_image = runpy.run_path(str(args.labeler))['label_image']
    with TemporaryDirectory() as folder:
        raw = Path(folder) / 'comparison.png'
        sheet(image, baseline, challenger, crop, args.title).save(raw)
        label_image(raw, args.out, args.case, 'Source grids at identical scale')


if __name__ == '__main__':
    main()
