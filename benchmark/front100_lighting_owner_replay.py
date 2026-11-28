"""Measure the two source pixel areas at the ownership gate on frames where it switched the export."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from benchmark import front100_harmonic_assembly as assembly
from benchmark.expanded_baseline import digest, read, save
from benchmark.front100_lighting_grid_transfer import ARMS, LIGHTS
from benchmark.mask_blocks import decoded_pack


def run(root, also_frames=()):
    results = {}
    for light in LIGHTS:
        base = root / f'{light}-baseline'
        fitted = root / 'grid' / light / 'repeated100'
        for entry in read(base / 'fixtures.json')['cases']:
            cid = entry['id']
            holders = [fitted / 'assembly' / arm / 'original' / cid for arm in ARMS]
            if not all((p / 'case.json').is_file() for p in holders):
                continue
            groups = [read(p / 'assembly.json')['selected'] for p in holders]
            switched = groups[0] != groups[1]
            if not switched and cid not in also_frames:
                continue
            values = []
            original = assembly.measured_area

            def capture(group, charts, shape, *, only_verified):
                pixels = original(group, charts, shape, only_verified=only_verified)
                values.append(dict(members=sorted(group['origins']), only_verified=only_verified, native_pixels=pixels))
                return pixels

            with TemporaryDirectory(dir=fitted) as temp, patch.object(assembly, 'measured_area', capture):
                args = argparse.Namespace(baseline=base, fitted=fitted, out=Path(temp), arms=[ARMS[1]])
                assembly.run((args, entry))
                produced = Path(temp) / ARMS[1] / 'original' / cid
                for name in ('assembly.json', 'charts.json', 'aligned-placements.json.gz'):
                    if digest(produced / name) != digest(holders[1] / name):
                        raise ValueError(f'Changed {name} in ownership replay of {cid}')
                if decoded_pack(produced / 'reconstruction.zip') != decoded_pack(holders[1] / 'reconstruction.zip'):
                    raise ValueError(f'Changed decoded pack in ownership replay of {cid}')
            if switched and not values:
                raise ValueError(f'Expected an ownership decision for {cid}')
            results[cid] = dict(selected_by_arm=dict(zip(ARMS, groups)), area_checks=values)
    return results


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', required=True, type=Path)
    parser.add_argument('--out', required=True, type=Path)
    parser.add_argument('--also-frame', nargs='*', default=(),
                        help='Trace the actual area check even when both arms kept the same owner')
    args = parser.parse_args()
    save(args.out, run(args.root, args.also_frame))
