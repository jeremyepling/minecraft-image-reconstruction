"""Replay the frozen four-stage noon grid experiment as ordinary lighting receipts arrive."""
import argparse
from concurrent.futures import ProcessPoolExecutor, wait, FIRST_COMPLETED
from pathlib import Path
from shutil import copyfile
from time import sleep

from benchmark import front100_harmonic_assembly as assembly
from benchmark import front100_harmonic_grids as grids
from benchmark.expanded_baseline import read


LIGHTS = ('morning', 'afternoon')
ARMS = ('keep-compass', 'compass-area-owner')
STAGES = ('v2-only100', 'split100', 'repeated100')


def prepare(root, light):
    base = root / f'{light}-baseline'
    manifest = base / 'fixtures.json'
    destination = root / 'grid' / light
    folders = [destination / stage / 'harmonic' for stage in STAGES]
    folders.extend(destination / 'repeated100' / 'assembly' / arm for arm in ARMS)
    for folder in folders:
        folder.mkdir(parents=True, exist_ok=True)
        copyfile(manifest, folder / 'fixtures.json')
    return read(manifest)['cases']


def replay(root, entry):
    light = entry['lighting']
    base = root / f'{light}-baseline'
    dest = root / 'grid' / light
    prior = None
    for stage in STAGES:
        output = dest / stage
        args = argparse.Namespace(baseline=base, fixtures=base / 'fixtures.json', da3=None, out=output,
                                  single=True, split_from=prior, repeat=stage == 'repeated100')
        grids.run(entry, args)
        prior = output
    assembly.run((argparse.Namespace(baseline=base, fitted=prior, out=prior / 'assembly', arms=ARMS), entry))
    print('completed', entry['id'], flush=True)


def run(root, workers, frame_ids):
    entries = {}
    submitted = set()
    jobs = {}
    prepared = set()
    with ProcessPoolExecutor(workers) as pool:
        while True:
            for light in LIGHTS:
                if light not in prepared and (root / f'{light}-baseline' / 'fixtures.json').is_file():
                    for e in prepare(root, light):
                        if frame_ids is None or e['id'] in frame_ids:
                            entries[e['id']] = e
                    prepared.add(light)
            for cid, entry in entries.items():
                if cid in submitted:
                    continue
                light = entry['lighting']
                final = root / 'grid' / light / 'repeated100' / 'assembly'
                if all((final / arm / 'original' / cid / 'case.json').is_file() for arm in ARMS):
                    submitted.add(cid)
                    continue
                if len(jobs) >= workers:
                    break
                if (root / f'{light}-baseline' / 'original' / cid / 'case.json').is_file():
                    jobs[pool.submit(replay, root, entry)] = cid
                    submitted.add(cid)
            if jobs:
                done, _ = wait(jobs, timeout=2, return_when=FIRST_COMPLETED)
                for job in done:
                    job.result()
                    del jobs[job]
            elif len(prepared) == len(LIGHTS) and len(submitted) == len(entries):
                break
            else:
                sleep(2)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--workers', type=int, default=4)
    parser.add_argument('--frame', nargs='+')
    options = parser.parse_args()
    run(options.root, options.workers, set(options.frame) if options.frame else None)
