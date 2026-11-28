"""Retain otherwise temporary chart handoffs while reproducing an ordinary saved build."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
from unittest.mock import patch

import cv2

from benchmark import floating_v1_expanded as expanded, floating_v1_run as v1
from benchmark.expanded_baseline import digest, read, save
from benchmark.floating_cloud_replay import check_handoff
from engine.floating_fields import verify_fields
from runtime.mode import image_only


def trace(job):
    entry, saved, out, field_root, field_cache = job
    cv2.setNumThreads(1)
    name = entry['id']
    source = Path(entry['variants']['original']['image'])
    sha = entry['rgb_sha256']
    receipt = read(saved / 'case.json')
    if digest(source) != sha or receipt['charts_sha256'] != digest(saved / 'charts.json'):
        raise ValueError(f'Changed ordinary input: {name}')
    check_handoff(read(saved / 'charts.json'), saved / 'source-handoff', sha)
    directory = (field_root / 'original' / name if field_root else saved) / 'fields'
    fields = verify_fields(field_cache / name if field_cache else directory, sha)
    if any(digest(fields / (k + '.npz')) != v for k, v in receipt.get('field_sha256', {}).items()):
        raise ValueError(f'Archived fields differ from the measured build: {name}')
    with image_only(), TemporaryDirectory(prefix='native-', dir=out) as scratch:
        native = Path(scratch)
        rel = Path('sky/input')
        copytree(saved / 'source-handoff', native / rel / 'source-handoff')
        case = dict(id='input', rgb_sha256=sha, variants=dict(sky=dict(image=str(source), source_sha256=sha)))
        with patch.object(v1, 'SOURCE', native), patch.object(v1, 'OUT', native):
            v1.native_charts(case)
            expanded_packet, decisions = expanded.expanded_packet(case, native, field_cache=fields)
        final = read(native / 'split-border/charts' / rel / 'charts.json')
        if final != read(saved / 'charts.json'):
            raise ValueError(f'Current checkpoint replay differs from the saved split-border output: {name}')
        dst = out / 'native-checkpoints' / 'original' / name
        save(dst / 'seed-charts.json', read(native / 'seeds/connected' / rel / 'charts.json'))
        save(dst / 'expanded-charts.json', expanded_packet)
        save(dst / 'checkpoint.json', dict(source_sha256=sha, final_chart_sha256=receipt['charts_sha256'],
                                          decisions=decisions))
        print('Reproduced', name, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('fixtures', 'baseline', 'out'):
        parser.add_argument('--' + name, type=Path, required=True)
    fields = parser.add_mutually_exclusive_group()
    fields.add_argument('--field-root', type=Path)
    fields.add_argument('--field-cache', type=Path, help='Directory containing one verified folder per frame ID')
    parser.add_argument('--case', nargs='+')
    parser.add_argument('--workers', type=int, default=5)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    jobs = [(row, args.baseline / 'original' / row['id'], args.out, args.field_root, args.field_cache)
            for row in read(args.fixtures)['cases']
            if (not args.case or row['id'] in args.case) and
            (args.baseline / 'original' / row['id'] / 'case.json').is_file()]
    if not jobs:
        parser.error('No matching ordinary case receipts')
    with ProcessPoolExecutor(args.workers) as pool:
        list(pool.map(trace, jobs))


if __name__ == '__main__':
    main()
