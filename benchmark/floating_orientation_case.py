"""Trace one orientation change on native source pixels and retained-chart coordinates."""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference
from benchmark.front100_grid_match_provenance import audited_export
from benchmark.relative_face_scoring import _yaw
from benchmark.typed_structures import geometry_score, score


def font(size):
    try:
        return ImageFont.truetype('segoeui.ttf', size=size)
    except OSError:
        return ImageFont.load_default(size=size)


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--grid', type=Path, required=True)
    parser.add_argument('--case', required=True)
    parser.add_argument('--arm', required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    entries = read(args.grid / 'ordinary/fixtures.json')['cases']
    entry = next(e for e in entries if e['id'] == args.case)
    marker = Path('original') / args.case
    before, after = [args.grid / a / marker for a in ('ordinary', args.arm)]
    image = Path(entry['variants']['original']['image'])
    if digest(image) != entry['rgb_sha256']:
        raise ValueError('Changed source image')
    reference = load_reference(entry)
    old, old_cells, _ = audited_export(before, entry)
    new, new_cells, _ = audited_export(after, entry)
    assemblies = [read(d / 'assembly.json') for d in (before, after)]
    old_chart_ids = set(assemblies[0]['selected'])
    new_chart_ids = set(assemblies[1]['selected'])
    shared = sorted(old_chart_ids & new_chart_ids)
    result = dict(id=args.case, arm=args.arm, source_sha256=entry['rgb_sha256'], reference=entry['reference_sha256'],
                  original_translation=old['translation'], new_translation=new['translation'],
                  original_charts=sorted(old_chart_ids), new_charts=sorted(new_chart_ids), anchor_controls=[])
    if old['translation'] is not None and new['translation'] is not None:
        for chart in shared:
            anchors = [_yaw(a['selected_origins'][chart], s['yaw_quarters'])
                       for a, s in zip(assemblies, (old, new), strict=True)]
            shift = tuple(t + a - b for t, a, b in zip(old['translation'], *anchors, strict=True))
            if list(shift) == new['translation']:
                continue
            world = {tuple(a+b for a, b in zip(_yaw(c['xyz'], new['yaw_quarters']), shift, strict=True)): c['block']
                     for c in new_cells}
            result['anchor_controls'].append(dict(chart=chart, fixed_translation=shift,
                geometry=geometry_score(world, reference.truth, reference.optional),
                typed=score(world, reference.truth, reference.optional, set())))
    args.out.mkdir(parents=True, exist_ok=True)
    save(args.out / (args.case+'.json'), result)
    with Image.open(image) as opened:
        screenshot = opened.convert('RGB')
    panel_w = 770
    ratio = panel_w/screenshot.width
    panel_h = round(screenshot.height * ratio)
    canvas = Image.new('RGB', (2*panel_w, panel_h+122), '#18212c')
    text = ImageDraw.Draw(canvas)
    text.text((14, 5), args.case, font=font(20), fill='white')
    labels = ['Ordinary compass', args.arm.replace('-', ' ').title()]
    selected = [old_chart_ids, new_chart_ids]
    for i, (cells, record) in enumerate(((old_cells, old), (new_cells, new))):
        bg = screenshot.resize((panel_w, panel_h), Image.Resampling.LANCZOS)
        draw = ImageDraw.Draw(bg, 'RGBA')
        for c in cells:
            coords = [(x*ratio, y*ratio) for x, y in c['quad']]
            color = (254, 134, 33, 190) if c['chart'] not in old_chart_ids else (16, 216, 230, 130)
            draw.line(coords+[coords[0]], fill=color, width=1)
        x0 = i*panel_w
        canvas.paste(bg, (x0, 65))
        text.text((x0+14, 34), labels[i], font=font(17), fill='white')
        text.text((x0+14, panel_h+69), f"{len(selected[i])} selected charts     "
                  f"{record['geometry']['strict']['correct']:,} correct XYZ     "
                  f"{record['scores']['strict']['correct']:,} exact IDs", font=font(17), fill='white')
    text.text((14, panel_h+95), 'Cyan marks cells from an originally selected chart. Orange marks newly selected charts.',
              font=font(15), fill='#deeaf2')
    canvas.save(args.out / (args.case+'.jpg'), quality=87, subsampling=0)


if __name__ == '__main__':
    run()
