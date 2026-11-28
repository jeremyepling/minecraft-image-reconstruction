"""Stream the frozen grid producer and ownership arms on a single cohort."""
import argparse
from concurrent.futures import ProcessPoolExecutor, wait, FIRST_COMPLETED
from pathlib import Path
from shutil import copyfile
from time import sleep

from benchmark import front100_harmonic_assembly as assembly
from benchmark import front100_harmonic_grids as grids
from benchmark.expanded_baseline import digest, read
from benchmark.front100_lighting_grid_transfer import ARMS, STAGES


def replay(base, dest, entry):
    prior = None
    cid = entry['id']
    for stage in STAGES:
        out = dest / stage
        args = argparse.Namespace(baseline=base, fixtures=base/'fixtures.json', da3=None, out=out,
                                  single=True, split_from=prior, repeat=stage == 'repeated100')
        grids.run(entry, args)
        prior = out
    assembly.run((argparse.Namespace(baseline=base, fitted=prior, out=prior/'assembly',
                                     arms=(*ARMS, assembly.SIZE_ARM)), entry))
    print('finished', cid, flush=True)


def run(base, dest, workers):
    manifest = base/'fixtures.json'
    while not manifest.exists():
        sleep(2)
    entries = read(manifest)['cases']
    for relative in [*(Path(stage)/'harmonic' for stage in STAGES),
                     *(Path(STAGES[-1])/'assembly'/arm for arm in (*ARMS, assembly.SIZE_ARM))]:
        folder = dest/relative
        folder.mkdir(parents=True, exist_ok=True)
        target = folder/'fixtures.json'
        if target.exists() and digest(target) != digest(manifest):
            raise ValueError(f'Existing output manifest mismatch: {target}')
        copyfile(manifest, target)
    pending = {entry['id']: entry for entry in entries}
    jobs = set()
    with ProcessPoolExecutor(workers) as pool:
        while jobs or pending:
            for cid, entry in list(pending.items()):
                if len(jobs) >= workers:
                    break
                if (base/'original'/cid/'case.json').is_file():
                    jobs.add(pool.submit(replay, base, dest, entry))
                    del pending[cid]
            if jobs:
                done, jobs = wait(jobs, timeout=2, return_when=FIRST_COMPLETED)
                for job in done:
                    job.result()
            elif pending:
                sleep(2)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline', required=True, type=Path)
    parser.add_argument('--out', required=True, type=Path)
    parser.add_argument('--workers', type=int, default=3)
    args = parser.parse_args()
    run(args.baseline, args.out, args.workers)
