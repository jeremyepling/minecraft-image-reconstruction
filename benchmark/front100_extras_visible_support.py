"""Test native-pixel evidence vetoes for the placements in saved Front 100 exports."""

import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from shutil import copyfile

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference
from benchmark.floating_cloud_replay import check_handoff
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import native_mask
from benchmark.mask_blocks import decoded_pack
from benchmark.mobile_surface_evidence import export_support, parent
from benchmark.relative_face_scoring import _yaw
from engine.export import JAVA_26_3_FORMAT, write_pack
from engine.floating_sky import sky_support
from engine.geometry import project


FRACTIONS = (np.arange(9) + .5) / 9
SAMPLE = np.stack(np.meshgrid(FRACTIONS, FRACTIONS), axis=-1)
ARM_NAMES = ('mask-tight', 'plane-contradiction', 'combined')


def owner_cells(charts, assembly, saved):
    surfaces = defaultdict(lambda: {'exports': {}, 'decisions': []})
    for chart in charts:
        surfaces[parent(chart['id'])]
    export_support(surfaces, charts, 'ordinary', dict(assembly, folder=saved))
    grouped = defaultdict(list)
    for surface in surfaces.values():
        for cell in surface['exports']['ordinary']['cells']:
            grouped[cell['chart']].append(cell)
    return grouped


def depth_plane(mask, normal, depth, expected):
    """An affine inverse-depth plane with support from reliable, similarly facing pixels."""
    inner = cv2.erode(mask.astype('uint8'), np.ones((5, 5), dtype='uint8')).astype(bool)
    normal_match = normal @ expected >= np.cos(np.radians(32.))
    trusted = inner & normal_match & np.isfinite(depth)
    if trusted.sum() < max(100, .55 * inner.sum()):
        return None
    y, x = np.nonzero(trusted)
    step = max(1, len(y) // 16000)
    y, x = y[::step], x[::step]
    h, w = depth.shape
    design = np.column_stack(((x + .5) / w, (y + .5) / h, np.ones(len(x))))
    if len(x) < 100 or np.linalg.matrix_rank(design) != 3:
        return None
    z = depth[y, x]
    inliers = np.ones(len(z), dtype=bool)
    for _ in range(3):
        fit = np.linalg.lstsq(design[inliers], z[inliers], rcond=None)[0]
        residual = z - design @ fit
        location = np.median(residual[inliers])
        median_error = np.median(np.abs(residual[inliers] - location))
        noise = max(.007 * (np.quantile(depth[::8, ::8], .95) - np.quantile(depth[::8, ::8], .05)),
                    1.4826 * median_error, 1e-6)
        inliers = np.abs(residual - location) <= 2.8 * noise
        if inliers.sum() < .60 * len(z):
            return None
    fit[2] += location
    return fit, noise, float(inliers.mean())


def evaluate_chart(chart, owners, mask, sky, normal, depth):
    H = np.asarray(chart['H'])
    uv = np.asarray([o['uv'] for o in owners])
    quad_samples = project(H, uv[:, None, None, :] + SAMPLE)
    pixels = np.floor(quad_samples).astype(int)
    h, w = mask.shape
    x, y = pixels[..., 0], pixels[..., 1]
    inside = (x >= 0) & (x < w) & (y >= 0) & (y < h)
    x, y = x.clip(0, w - 1), y.clip(0, h - 1)
    photographed = inside & mask[y, x] & ~sky[y, x]
    coverage = photographed.mean(axis=(1, 2))
    mask_veto = (coverage < .92) | (~photographed[:, 4, 4])
    n = np.asarray(chart['normal_camera'])
    n /= np.linalg.norm(n)
    fit = depth_plane(mask & ~sky, normal, depth, n)
    plane_veto = np.zeros(len(owners), dtype=bool)
    contradictions = np.zeros(len(owners))
    if fit is not None:
        plane, noise, fit_fraction = fit
        predicted = (x + .5) / w * plane[0] + (y + .5) / h * plane[1] + plane[2]
        opposite = normal[y, x] @ n < np.cos(np.radians(48.))
        nearer = depth[y, x] > predicted + 4 * noise
        contradictions = (photographed & (opposite | nearer)).mean(axis=(1, 2))
        plane_veto = (coverage >= .55) & (contradictions >= .75)
    else:
        fit_fraction = None
    return {'mask-tight': mask_veto, 'plane-contradiction': plane_veto, 'combined': mask_veto | plane_veto}, dict(
        cells=len(owners), depth_fit_inlier_fraction=fit_fraction,
        coverage=np.quantile(coverage, [.1, .5, .9]).tolist(),
        contradiction=np.quantile(contradictions, [.1, .5, .9]).tolist(),
        dropped=dict(zip(ARM_NAMES, map(int, (mask_veto.sum(), plane_veto.sum(), (mask_veto | plane_veto).sum())))))


def field(path, expected, size):
    if digest(path) != expected:
        raise ValueError(f'Cached field differs from baseline receipt: {path}')
    with np.load(path, allow_pickle=False) as stored:
        return cv2.resize(stored['value'], size, interpolation=cv2.INTER_LINEAR)


def inherited_footprint(chart, mask):
    # A split child may use only the photographed part of its parent previously assigned to it.
    y, x = np.nonzero(mask)
    uv = np.floor(project(np.linalg.inv(chart['H']), np.column_stack((x, y)) + .5)).astype(np.int64)
    cells = [(p['u'], p['v']) for p in chart['cells']]
    allowed = np.asarray(chart.get('export_uv', cells), dtype=np.int64)
    dtype = np.dtype((np.void, 2 * uv.dtype.itemsize))
    keep = np.isin(np.ascontiguousarray(uv).view(dtype), np.ascontiguousarray(allowed).view(dtype)).ravel()
    support = np.zeros_like(mask)
    support[y[keep], x[keep]] = True
    return support


def trial(job):
    entry, baseline, donor, out, candidate = job
    cv2.setNumThreads(1)
    name = entry['id']
    ordinary = baseline / 'original' / name
    saved = candidate / 'original' / name if candidate else ordinary
    receipt = read(saved / 'case.json')
    source = Path(entry['variants']['original']['image'])
    if digest(source) != entry['rgb_sha256'] or receipt['source_sha256'] != entry['rgb_sha256']:
        raise ValueError(f'Source image differs for {name}')
    for suffix in ('charts', 'oriented-charts', 'assembly'):
        if digest(saved / (suffix + '.json')) != receipt[suffix.replace('-', '_') + '_sha256']:
            raise ValueError(f'Ordinary receipt differs for {name}, {suffix}')
    pack = saved / 'reconstruction.zip'
    if digest(pack) != receipt['score']['pack_sha256']:
        raise ValueError(f'Ordinary pack differs for {name}')
    assembly = read(saved / 'assembly.json')
    handoff = ordinary / 'source-handoff'
    packet = read(saved / 'charts.json')
    check_handoff(packet, handoff, entry['rgb_sha256'])
    original = {c['id']: c for c in read(ordinary / 'charts.json')['charts']} if candidate else {}
    scoped = {c['id'] for c in packet['charts'] if not candidate or c.get('H') != original[c['id']].get('H')}
    charts = read(saved / 'oriented-charts.json')['charts']
    originals = decoded_pack(pack)
    owners = owner_cells(charts, assembly, saved)
    fields = donor / 'original' / name / 'fields'
    evidence = dict(id=name, chart_evidence={}, arms={})
    vetoed = {arm: set() for arm in ARM_NAMES}
    with Image.open(source) as image:
        sky = sky_support(image)
        planes = {c['id']: c for c in read(handoff / 'surfaces.json')['planes']}
        if any(c['id'] in owners and c['id'] in scoped and (c['id'] in planes or (candidate and parent(c['id']) in planes))
               for c in charts):
            nmap = field(fields / 'normal.npz', receipt['field_sha256']['normal'], image.size)
            nmap /= np.maximum(np.linalg.norm(nmap, axis=-1, keepdims=True), 1e-6)
            depth = field(fields / 'depth.npz', receipt['field_sha256']['depth'], image.size)
            for chart in charts:
                cid = chart['id']
                if cid not in owners or cid not in scoped:
                    continue
                plane_id = cid if cid in planes else parent(cid) if candidate else None
                if plane_id not in planes:
                    continue
                mask = native_mask(planes[plane_id], image.size)
                if plane_id != cid:
                    mask = inherited_footprint(original[cid], mask)
                masks, evidence['chart_evidence'][cid] = evaluate_chart(chart, owners[cid], mask, sky, nmap, depth)
                for arm, rejected in masks.items():
                    vetoed[arm].update(cell['xyz'] for cell, drop in zip(owners[cid], rejected, strict=True) if drop)
    # Truth enters only after deciding the sets of local positions to remove.
    reference = load_reference(entry)
    for arm, dropped in vetoed.items():
        if not dropped:
            continue
        dst = out / arm / 'original' / name
        dst.mkdir(parents=True)
        blocks = {p: b for p, b in originals.items() if p not in dropped}
        new_assembly = dict(assembly, size=len(blocks), assigned=[p for p in assembly['assigned'] if tuple(p) in blocks])
        write_pack(dst / 'reconstruction.zip', {p: b.removeprefix('minecraft:') for p, b in blocks.items()},
                   JAVA_26_3_FORMAT)
        if decoded_pack(dst / 'reconstruction.zip') != blocks:
            raise ValueError(f'Filtered pack changed retained placements or IDs for {name}')
        score, world = score_export(entry, dst / 'reconstruction.zip', new_assembly, reference=reference)
        before = receipt['score']
        fixed_positions = ([tuple(a+b for a, b in zip(_yaw(p, before['yaw_quarters']), before['translation'], strict=True))
                            for p in dropped] if before['registration_status'] == 'resolved' else [])
        fixed = dict(correct=sum(p in reference.truth for p in fixed_positions),
                     extras=sum(p not in reference.truth for p in fixed_positions)) if fixed_positions else None
        save(dst / 'assembly.json', new_assembly)
        copyfile(saved / 'charts.json', dst / 'charts.json')
        copyfile(saved / 'oriented-charts.json', dst / 'oriented-charts.json')
        save(dst / 'aligned-placements.json.gz', [[*p, b] for p, b in sorted(world.items())])
        save(dst / 'case.json', dict(receipt, assembly_sha256=digest(dst / 'assembly.json'), score=score))
        evidence['arms'][arm] = dict(score=score, removed=len(dropped), fixed_translation_removed=fixed)
    return evidence


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ('fixtures', 'baseline', 'fields', 'out'):
        parser.add_argument('--' + arg, required=True, type=Path)
    parser.add_argument('--candidate', type=Path, help='Apply vetoes only to changed fitted grids in this saved export root')
    parser.add_argument('--workers', type=int, default=3)
    args = parser.parse_args()
    cases = read(args.fixtures)['cases']
    args.out.mkdir(parents=True)
    jobs = [(entry, args.baseline, args.fields, args.out, args.candidate) for entry in cases]
    with ProcessPoolExecutor(args.workers) as pool:
        for c in pool.map(trial, jobs):
            print(c['id'], {a: r['removed'] for a, r in c['arms'].items()}, flush=True)
            save(args.out / 'audit' / (c['id'] + '.json'), c)
    save(args.out / 'inputs.json', dict(fixtures_sha256=digest(args.fixtures), cases=[c['id'] for c in cases],
                                       arms=list(ARM_NAMES), integration_revision='e5d37d6',
                                       changed_grids_only=args.candidate is not None))


if __name__ == '__main__':
    main()
