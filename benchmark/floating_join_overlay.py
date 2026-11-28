"""Draw the documented folded-grid seam loss and its source-only repair on the same source pixels."""

import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from benchmark.expanded_baseline import read
from engine.geometry import UNIT, project


def font(size):
    for face in ('C:/Windows/Fonts/segoeui.ttf', 'DejaVuSans.ttf'):
        try:
            return ImageFont.truetype(face, size)
        except OSError:
            pass
    return ImageFont.load_default()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--runs', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    args = ap.parse_args()
    old = args.runs / 'floating-grid-headroom-round'
    root = args.runs / 'floating-assembly-next-round' / 'joins' / 'seams-folded-additional-views'
    name = 'validation-cloister3-cool-high-right'
    base = old / 'baseline/additional-views'
    fixture = next(e for e in read(base / 'fixtures.json')['cases'] if e['id'] == name)
    source = Image.open(fixture['variants']['original']['image']).convert('RGB')
    report = read(root / 'cases' / (name + '.json'))
    paths = [base, old / 'grid-bank/additional-views', root / 'transport']
    titles = ['Ordinary grid', 'Replacement grid', 'Replacement with seam transport']
    arms = ['baseline', 'alternate', 'transport']
    size = 400
    padding = 14
    page = Image.new('RGB', (3 * (size + padding) + padding, 530), '#15212a')
    pen = ImageDraw.Draw(page)
    pen.text((padding, 6), 'Cloister 3  ·  cool palette, high-right view', fill='white', font=font(23))
    pen.text((padding, 40), 'Teal = grid selected for export     Amber = grid outside selected component     Pink = measured seam', fill='#c7d3d9', font=font(17))
    for index, parent in enumerate(paths):
        folder = parent / 'original' / name
        ass = read(folder / 'assembly.json')
        charts = read(folder / 'oriented-charts.json')['charts']
        chart = next(c for c in charts if c['id'] == 'mask-0')
        marked = source.copy()
        draw = ImageDraw.Draw(marked, 'RGBA')
        allowed = set(map(tuple, chart['export_uv'])) if 'export_uv' in chart else None
        for c in chart['cells']:
            uv = (c['u'], c['v'])
            if allowed is not None and uv not in allowed:
                continue
            coords = [tuple(x) for x in project(np.asarray(chart['H']), np.asarray(uv) + UNIT)]
            color = (61, 236, 209, 165) if chart['id'] in ass['selected'] else (255, 196, 73, 185)
            draw.line([*coords, coords[0]], fill=color, width=2)
        for j in ass['joins']:
            if set(j['chart_ids']) == {'mask-0', 'mask-1'}:
                for a, b in j['image_edges']:
                    draw.line([tuple(a), tuple(b)], fill=(251, 54, 143, 255), width=8)
        # One square crop for every arm. Include every observed grid face and the shared edge.
        side = min(marked.size)
        cx = source.width // 2
        crop = marked.crop((cx - side // 2, 0, cx - side // 2 + side, side))
        x = padding + index * (size + padding)
        page.paste(crop.resize((size, size), Image.Resampling.LANCZOS), (x, 72))
        pen.text((x, 478), titles[index], fill='white', font=font(19))
        m = report['arms'][arms[index]]
        geo = m['score']['geometry']['strict']
        label = f"{geo['correct']} correct, {geo['extras']} extras, {m['counts']['selected_wall_faces']} native wall faces"
        pen.text((x, 506), label, fill='#c7d3d9', font=font(15))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    page.save(args.out, optimize=True)


if __name__ == '__main__':
    main()
