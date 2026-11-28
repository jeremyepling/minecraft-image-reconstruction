"""Test a source-verified within-wall phase shift for material crops only."""

import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.floating_cloud_replay import check_handoff
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import native_mask
from benchmark.full_block_lattice import verify_sprite
from benchmark.mask_blocks import decoded_pack
from benchmark.mobile_surface_evidence import export_support, parent
from engine.export import JAVA_26_3_FORMAT, write_pack
from engine.geometry import UNIT, project
from runtime.mode import image_only


PHASES = [(u / 8., v / 8.) for u in range(-2, 3) for v in range(-2, 3) if abs(u) + abs(v) <= 3]
PHASES.sort(key=lambda p: (p != (0., 0.), p[0]**2 + p[1]**2, p))
T = (np.arange(5) + .5) / 5.
PROBES = np.stack(np.meshgrid(T, T), axis=-1)


def covered(mask, xy):
    x, y = np.moveaxis(np.floor(xy).astype(int), -1, 0)
    height, width = mask.shape
    live = (x >= 0) & (x < width) & (y >= 0) & (y < height)
    return live & mask[y.clip(0, height - 1), x.clip(0, width - 1)]


def matches(rgb, mask, h, locations, phase):
    shifted = locations + phase
    quads = project(h, shifted[:, None, :] + UNIT)
    probe = project(h, shifted[:, None, None, :] + PROBES)
    support = covered(mask, probe).mean(axis=(1, 2)) >= .88
    return [verify_sprite(rgb, quad[[3, 2, 1, 0]]) if seen else None
            for quad, seen in zip(quads, support, strict=True)]


def measured(hits):
    return sum(h is not None for h in hits), sum(h[2] for h in hits if h is not None)


def sample(uv, indices):
    if len(indices) < 8:
        return None
    chosen = np.linspace(0, len(indices) - 1, min(20, len(indices))).astype(int)
    return uv[indices[chosen]]


def propose(chart, owners, mask, rgb):
    if len(owners) < 24 or abs(chart['normal_camera'][1]) >= .67:
        return {}, dict(reason='insufficient vertical chart')
    h = np.asarray(chart['H'])
    coords = np.asarray([c['uv'] for c in owners])
    quads = project(h, coords[:, None, :] + UNIT)
    pixel_width = np.linalg.norm(quads - np.roll(quads, -1, axis=1), axis=2).min(axis=1)
    eligible = np.flatnonzero(pixel_width >= 8)
    if len(eligible) < 24:
        return {}, dict(reason='projected cells are too small')
    # Use spatially disconnected bands along the wall to distinguish a repeated fit from an isolated texture match.
    span = np.ptp(coords[eligible], axis=0)
    axis = int(np.argmax(span))
    values = coords[eligible, axis]
    lo, hi = np.quantile(values, [.43, .57])
    order = lambda inds: inds[np.lexsort((coords[inds, axis], coords[inds, 1-axis]))]
    fit = sample(coords, order(eligible[values < lo]))
    corroborate = sample(coords, order(eligible[values > hi]))
    if fit is None or corroborate is None:
        return {}, dict(reason='no separated crop samples')
    offers = [measured(matches(rgb, mask, h, fit, phase)) for phase in PHASES]
    choice = max(range(len(PHASES)), key=lambda i: offers[i])
    phase = PHASES[choice]
    before = measured(matches(rgb, mask, h, corroborate, PHASES[0]))[0]
    after = measured(matches(rgb, mask, h, corroborate, phase))[0]
    record = dict(phase=phase, fit=dict(n=len(fit), before=offers[0][0], after=offers[choice][0]),
                  corroboration=dict(n=len(corroborate), before=before, after=after))
    if not choice or offers[choice][0] < max(offers[0][0] + 2, len(fit)*.30) or after < max(before + 2, len(corroborate)*.30):
        return {}, dict(record, reason='separated crops do not corroborate a common shift')
    before_all = matches(rgb, mask, h, coords[eligible], PHASES[0])
    after_all = matches(rgb, mask, h, coords[eligible], phase)
    updates = {}
    for i, old, new in zip(eligible, before_all, after_all, strict=True):
        cell = owners[i]
        if new is None or cell['block'].removeprefix('minecraft:') == new[0]:
            continue
        if old is not None and (new[2] < old[2] + .08 or old[0] == cell['block'].removeprefix('minecraft:')):
            continue
        updates[cell['xyz']] = 'minecraft:' + new[0]
    return updates, dict(record, accepted=True, replaced=len(updates))


def replay(job):
    entry, original, inputs, out = job
    cv2.setNumThreads(1)
    name = entry['id']
    image_path = Path(entry['variants']['original']['image'])
    receipt = read(inputs / 'case.json')
    assembly = read(inputs / 'assembly.json')
    pack = inputs / 'reconstruction.zip'
    handoff = original / 'source-handoff'
    packet = read(inputs / 'charts.json')
    check_handoff(packet, handoff, entry['rgb_sha256'])
    if (digest(image_path) != entry['rgb_sha256'] or receipt['source_sha256'] != entry['rgb_sha256']
            or receipt['score']['pack_sha256'] != digest(pack)
            or receipt['assembly_sha256'] != digest(inputs / 'assembly.json')
            or receipt['oriented_charts_sha256'] != digest(inputs / 'oriented-charts.json')):
        raise ValueError(f'Input fingerprints differ for {name}')
    oriented = read(inputs / 'oriented-charts.json')['charts']
    surfaces = {parent(c['id']): dict(exports={}, decisions=[]) for c in oriented}
    export_support(surfaces, oriented, 'phase', dict(assembly, folder=inputs))
    owners = defaultdict(list)
    for surface in surfaces.values():
        for cell in surface['exports']['phase']['cells']:
            owners[cell['chart']].append(cell)
    source_planes = {p['id']: p for p in read(handoff / 'surfaces.json')['planes']}
    old_ids = decoded_pack(pack)
    changes, proof = {}, {}
    with image_only(), Image.open(image_path) as image:
        rgb = np.asarray(image.convert('RGB'))
        for chart in oriented:
            owner = chart['id']
            ref = source_planes.get(owner) or source_planes.get(parent(owner))
            if owner in owners and ref is not None:
                updates, proof[owner] = propose(chart, owners[owner], native_mask(ref, image.size), rgb)
                changes.update(updates)
    result = dict(id=name, split=entry['split'], before=receipt['score'], after=receipt['score'],
                  replaced=len(changes), audit=proof, source_sha256=entry['rgb_sha256'])
    if changes:
        dst = out / 'original' / name
        dst.mkdir(parents=True)
        new_ids = old_ids | changes
        trial = dst / 'reconstruction.zip'
        write_pack(trial, {p: m.removeprefix('minecraft:') for p, m in new_ids.items()}, JAVA_26_3_FORMAT)
        if decoded_pack(trial) != new_ids or new_ids.keys() != old_ids.keys():
            raise ValueError(f'Material-only export changed coordinates in {name}')
        old_world = {tuple(row[:3]): row[3] for row in read(inputs / 'aligned-placements.json.gz')}
        assigned = sorted(set(map(tuple, assembly['assigned'])) | changes.keys())
        amended = dict(assembly, assigned=assigned)
        scored, world = score_export(entry, trial, amended)
        stable = ('translation', 'yaw_quarters', 'geometry', 'registration_status')
        if world.keys() != old_world.keys() or any(scored[k] != receipt['score'][k] for k in stable):
            raise ValueError(f'Material-only export changed alignment in {name}')
        result['after'] = scored
        save(dst / 'assembly.json', amended)
        save(dst / 'source-assignments.json', [[*p, old_ids[p], m] for p, m in sorted(changes.items())])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('fixtures', 'baseline', 'input', 'out'):
        parser.add_argument('--' + name, required=True, type=Path)
    parser.add_argument('--workers', type=int, default=2)
    parser.add_argument('--cases', nargs='+')
    args = parser.parse_args()
    jobs = []
    for entry in read(args.fixtures)['cases']:
        name = entry['id']
        a = args.baseline / 'original' / name
        b = args.input / 'original' / name
        if (args.cases is None or name in args.cases) and (a / 'case.json').is_file() and (b / 'case.json').is_file():
            jobs.append((entry, a, b, args.out))
    if not jobs:
        parser.error('No matching case receipts')
    args.out.mkdir(parents=True)
    with ProcessPoolExecutor(args.workers) as pool:
        results = list(pool.map(replay, jobs))
    save(args.out / 'results.json', dict(fixture_sha256=digest(args.fixtures), cases=results))
    for row in results:
        print(row['id'], row['replaced'], row['before']['scores']['strict']['correct'], row['after']['scores']['strict']['correct'])


if __name__ == '__main__':
    main()
