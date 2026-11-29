"""Illustrate the measured Crane 039 material regression with native first-hit pixels."""

from argparse import ArgumentParser
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from benchmark.expanded_baseline import digest, read
from benchmark.expanded_scores import load_reference
from benchmark.mask_blocks import decoded_pack
from benchmark.relative_face_scoring import _yaw
from engine.floating_atlas_material import _catalog


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('runs', type=Path)
    cli.add_argument('decoded', type=Path)
    cli.add_argument('output', type=Path)
    args = cli.parse_args()
    key = 'front-039-crane-full-afternoon'
    receipt = read(args.decoded / key / 'receipt.json')
    baseline = receipt['baseline']
    bank = args.runs / 'floating-grid-headroom-round/grid-bank/guard-afternoon-full/appearance'
    case = next(c for c in read(bank / 'fixtures.json')['cases'] if c['id'] == key)
    reference = load_reference(case)
    stored = args.runs / 'floating-grid-depth-next-round/atlas/fixed-afternoon/projected-consensus' / key / 'reconstruction.zip'
    produced = args.decoded / key / 'reconstruction.zip'
    assert digest(stored) == baseline['pack_sha256'] and digest(produced) == receipt['candidate']['pack_sha256']
    prior, after = decoded_pack(stored), decoded_pack(produced)
    lost = set()
    for local, block in prior.items():
        world = tuple(a + b for a, b in zip(_yaw(local, baseline['yaw_quarters']), baseline['translation']))
        if reference.truth.get(world) == block == 'minecraft:tuff_bricks' and after[local] == 'minecraft:stone_bricks':
            lost.add(world)
    assert len(lost) == receipt['lost'] == 459
    frame = Path(case['frame'])
    labels = read(frame / 'labels.json')
    face_ids = [f['id'] for f in labels['faces'] if tuple(f['xyz_world']) in lost]
    with np.load(frame / 'labels.npz', allow_pickle=False) as fields:
        owner = np.isin(fields['face_id'], face_ids)
    with Image.open(frame / 'rgb.png') as image:
        rgb = np.array(image.convert('RGB'))
    annotated = rgb.copy()
    annotated[owner] = np.rint(.50 * annotated[owner] + .50 * np.array([255, 176, 45])).astype('uint8')
    size = (520, round(520 * rgb.shape[0] / rgb.shape[1]))
    result = Image.new('RGB', (1090, size[1] + 255), '#171e24')
    draw = ImageDraw.Draw(result)
    def font(size):
        return ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', size)
    def label(x, y, words, size=19, color='#edf1f3'):
        draw.text((x, y), words, font=font(size), fill=color)
    label(18, 12, 'Crane 039 | Afternoon', 32)
    label(18, 64, 'Source image')
    label(552, 64, 'First-hit pixels of the 459 blocks whose IDs regressed')
    for x, im in [(18, rgb), (552, annotated)]:
        result.paste(Image.fromarray(im).resize(size, Image.Resampling.LANCZOS), (x, 98))
    y = size[1] + 117
    atlas = _catalog()[0]
    for x, sprite, caption in [(18, 'tuff_bricks', 'Tuff bricks | Original, correct'),
                               (552, 'stone_bricks', 'Stone bricks | After normalization')]:
        texture = Image.fromarray(atlas.tiles[atlas.labels.index(sprite)]).resize((80, 80), Image.Resampling.NEAREST)
        result.paste(texture, (x, y))
        label(x + 98, y + 15, caption)
    label(18, y + 95, 'Yellow marks observed source pixels. Decoded block positions are identical in both runs.', 16)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    result.save(args.output, quality=89)


if __name__ == '__main__':
    main()
