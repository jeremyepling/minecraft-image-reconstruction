"""Test wall-scale recovery with fixed assembly and visible source partitions."""

import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
from shutil import copy2

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_wall_source_resample import atlas, preserve_and_rank, resample
from benchmark.floating_cloud_replay import check_handoff
from benchmark.floating_depth_before_atlas import partition, refine_adjacent, signed_residual
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import border_filter, native_mask, sky_support
from benchmark.floating_pregrid_depth_refit import part_fits
from benchmark.floating_selective_replay import assemble_arm
from benchmark.floating_v1_run import source_fields
from benchmark.floating_verified_wall_expansion import full_face
from benchmark.floating_wall_grid_headroom import aligned_summary, reference
from engine.atlas_phase import register_phase
from engine.geometry import project, transform
from engine.masked_count import count
from engine.surface_sample import sample_surface
from runtime.mode import image_only


SOURCE_ARMS = ('depth-whole', 'depth-partitioned', 'depth-gated', 'depth-veto')
REFERENCE_ARM = 'depth-reference-mask'
SUPPORT_GRID = np.stack(np.meshgrid((np.arange(5) + .5) / 5, (np.arange(5) + .5) / 5), -1).reshape(-1, 2)
OUTPUTS = ('reconstruction.zip', 'assembly.json', 'oriented-charts.json', 'charts.json', 'case.json',
           'aligned-placements.json.gz')


def sample_region(image, plane, mask, quad):
    runs = []
    for y in np.flatnonzero(mask.any(axis=1)):
        edges = np.flatnonzero(np.diff(np.pad(mask[y].astype('int8'), 1)))
        runs.extend([int(y), int(left), int(right)] for left, right in edges.reshape(-1, 2))
    return sample_surface(image, dict(plane, quad=quad, support=dict(size=image.size, runs=runs)))


def native_options(sample, measurement, original_counts):
    observed_counts = measurement['counts']
    possibilities = []
    if all(value is not None for value in observed_counts):
        possibilities.append((observed_counts, 'measured'))
    # A mixed repeat can be two to four times too fine. The reciprocal options
    # also test when a unit prediction actually covers several real sprites.
    for scale in (.5, 1 / 3, .25, 2.):
        candidate = np.asarray(original_counts) * scale
        if min(candidate) >= 2 and max(candidate) <= 66:
            possibilities.append((candidate.tolist(), f'parent-count × {scale:.3g}'))
    options = []
    for pair, method in possibilities:
        measured = dict(counts=pair, phase=[None, None])
        if method == 'measured':
            measured['phase'] = measurement['phase']
        chosen = register_phase(sample, measured, atlas())['phase']
        fallback = [(phase,) if phase is not None else (0., .25, .5, .75) for phase in chosen]
        phases = list(product(*fallback)) if method in ('measured', 'parent-count × 0.25') else [chosen]
        if len(phases) == 1 and any(phase is None for phase in chosen):
            phases += [tuple(a if a is not None else offset for a in chosen) for offset in (.25, .5, .75)]
        for phase in phases:
            phase_x, phase_y = [p or 0. for p in phase]
            u, v = pair
            h = transform(sample['quad']) @ np.array([[1 / u, 0, phase_x / u],
                        [0, -1 / v, (np.floor(v - phase_y) + phase_y) / v], [0, 0, 1.]])
            options.append((h, method, pair, phase))
    return options


def supported_centers(h, region, points):
    uv = np.unique(np.floor(project(np.linalg.inv(h), points[::4])).astype(int), axis=0)
    if not len(uv) or len(uv) > 5600:
        return np.empty((0, 2), int)
    coords = np.floor(project(h, uv[:, None, :] + SUPPORT_GRID)).astype(int)
    x, y = coords.transpose(2, 0, 1)
    height, width = region.shape
    valid = (x >= 0) & (x < width) & (y >= 0) & (y < height)
    valid &= region[y.clip(0, height - 1), x.clip(0, width - 1)]
    return uv[valid.sum(axis=1) >= 22]


def probe_grid(h, points, region, rgb):
    candidates = supported_centers(h, region, points)
    if len(candidates) < 4:
        return []
    x, y = candidates.T
    order = np.lexsort((x, y))
    selected = order[np.linspace(0, len(order) - 1, min(12, len(order)), dtype=int)]
    return [dict(uv=uv.tolist(), **ev) for uv in candidates[selected]
            if (ev := full_face(h, uv, region, rgb)).get('ok')]


def reference_regions(mask, truth, normal):
    owners, faces, _, wall, camera = truth
    basis = camera[:, :3].copy()
    basis[:2] -= (np.array(owners.shape[::-1]) / 2)[:, None] * basis[2]
    basis /= np.linalg.norm(basis, axis=1, keepdims=True)
    groups = defaultdict(list)
    for key in wall:
        face = faces[key]
        direction = tuple(face['normal_world'])
        if (basis @ direction) @ normal < .86:
            continue
        plane = float(np.asarray(direction) @ face['corners_world'][0])
        groups[direction, plane].append(key)
    return [region for ids in groups.values() if (region := mask & np.isin(owners, ids)).sum() >= .07 * mask.sum()]


def source_regions(rgb, mask, normal, depth, direction):
    coarse, meta = partition(rgb, mask, normal, depth)
    labels, pieces, edges = refine_adjacent(rgb, mask, normal, depth, coarse, meta)
    residual = signed_residual(depth, mask)
    # Merge disconnected fragments of the same signed-depth layer. Use a
    # robust local slope so a tilted wall can still supply a single layer.
    ranked = []
    for part in pieces:
        region = labels == part['id']
        if region.sum() < 400 or np.asarray(part['normal_camera']) @ direction < .86:
            continue
        ranked.append((float(np.median(residual[region])), region))
    noise = max(1.e-6, .017 * abs(float(np.median(depth[mask]))))
    layers = []
    for center, region in sorted(ranked, key=lambda row: row[0]):
        if layers and abs(center - layers[-1][0]) < noise:
            layers[-1][1] |= region
        else:
            layers.append([center, region.copy()])
    kept = [(k, r) for k, r in layers if r.sum() >= .07 * mask.sum()]
    kept.sort(key=lambda row: int(row[1].sum()), reverse=True)
    return [r for _, r in kept[:3]], dict(parts=len(pieces), borders=len(edges), noise=noise,
             bands=[dict(residual=k, pixels=int(r.sum())) for k, r in kept])


def fit_region(image, rgb, plane, chart, counts, mask):
    sample = sample_region(image, plane, mask, counts['quad'])
    if sample is None:
        return None, dict(reason='No source sampling chart')
    measurement = count(sample)
    original_counts = counts['counts']
    points = np.column_stack(np.nonzero(mask)[::-1]) + .5
    found, previous = part_fits(chart, mask, rgb, np.asarray(chart['normal_camera']), counts, None)
    proposals = native_options(sample, measurement, original_counts)
    if 'refit' in found:
        _, candidate, proof = found['refit']
        proposals.append((np.asarray(candidate['H']), 'native patch fit', proof['pitch'], None))
    evidence = []
    for h, method, pitch, phase in proposals:
        witnesses = probe_grid(h, points, mask, rgb)
        span = np.ptp([w['uv'] for w in witnesses], axis=0) if witnesses else (0, 0)
        if len(witnesses) >= 3 and max(span) >= 2:
            evidence.append((len(witnesses), float(np.mean([w['correlation'] for w in witnesses])),
                             h, method, pitch, phase, witnesses))
    debug = dict(pixels=int(mask.sum()), observed_counts=measurement['counts'], tried=len(proposals),
                 accepted=len(evidence), independent_fit=previous)
    if not evidence:
        return None, debug
    _, _, h, method, pitch, phase, witnesses = max(evidence, key=lambda e: e[:2])
    blank = {key: value for key, value in chart.items() if key not in ('export_uv', 'export_cells')}
    blank['cells'] = []
    result = preserve_and_rank(blank, resample(blank, h, mask, rgb, points), rgb, mask)
    debug.update(method=method, fit=pitch, phase=phase, witnesses=witnesses, output_cells=len(result['cells']))
    return (result if result['cells'] else None), debug


def suspected_alias(target, parent, split_trials, partition_detail, mask, rgb):
    axes = parent.get('evidence', {}).get('axes', [])
    weak_prior = len(axes) == 2 and all(a and a.get('native_support', 0.) < .13 for a in axes)
    if not weak_prior or len(split_trials) < 2:
        return dict(veto=False, reason='need two depth layers and weak whole-face evidence')
    depth_bands = partition_detail['bands']
    if abs(depth_bands[0]['residual'] - depth_bands[1]['residual']) < 2 * partition_detail['noise']:
        return dict(veto=False, reason='depth layers too close')
    coarse = []
    for trial in split_trials:
        measured = trial.get('observed_counts', [])
        if len(measured) != 2 or any(value is None for value in measured):
            continue
        ratio = np.asarray(parent['counts']) / measured
        if min(ratio) >= 2 and max(ratio) <= 5. and max(ratio) / min(ratio) <= 1.25:
            coarse.append(ratio.tolist())
    if not coarse:
        return dict(veto=False, reason='no corroborated coarser repeat')
    points = np.column_stack(np.nonzero(mask)[::-1]) + .5
    witnesses = probe_grid(np.asarray(target['H']), points, mask, rgb)
    return dict(veto=not witnesses, repeat_ratios=coarse, original_verified_cells=len(witnesses))


def replay(entry, folder, packet, original, planes, rgb, selected, truth):
    folder.parent.mkdir(parents=True, exist_ok=True)
    if selected == packet['charts']:
        folder.mkdir()
        for name in OUTPUTS:
            copy2(original / name, folder / name)
    else:
        new_packet = dict(packet, charts=selected)
        result = assemble_arm(new_packet, planes, rgb, {}, 2.5, folder, save_trace=True)
        save(folder / 'charts.json', new_packet)
        score, aligned = score_export(entry, folder / 'reconstruction.zip', result)
        save(folder / 'aligned-placements.json.gz', [[*position, material] for position, material in sorted(aligned.items())])
        save(folder / 'case.json', dict(id=entry['id'], source_sha256=entry['rgb_sha256'], score=score,
             charts_sha256=digest(folder / 'charts.json'), oriented_charts_sha256=digest(folder / 'oriented-charts.json'),
             assembly_sha256=digest(folder / 'assembly.json')))
    return aligned_summary(folder, entry, truth)[0]


def job(args):
    entry, baseline, field_cache, field_root, out, chosen, use_reference = args
    cv2.setNumThreads(1)
    name = entry['id']
    source = Path(entry['variants']['original']['image'])
    original = baseline / 'original' / name
    handoff = original / 'source-handoff'
    packet = read(original / 'charts.json')
    check_handoff(packet, handoff, digest(source))
    assert entry['rgb_sha256'] == digest(source)
    planes = read(handoff / 'surfaces.json')['planes']
    plane_map = {p['id']: p for p in planes}
    counts = {c['id']: c for c in read(handoff / 'counts.json')['surfaces']}
    eligible = [ch for ch in packet['charts'] if ch['id'] in counts and ch['id'] in plane_map and
                plane_map[ch['id']].get('support') and ch.get('normal_camera') and abs(ch['normal_camera'][1]) < .67 and
                len(ch['cells']) >= 120 and all(v is not None for v in counts[ch['id']]['counts'])]
    if chosen:
        eligible = [ch for ch in eligible if ch['id'] == chosen]
    arms = SOURCE_ARMS + ((REFERENCE_ARM,) if use_reference else ())
    variants = dict.fromkeys(arms, packet['charts'])
    truth = reference(entry)
    ordinary, _ = aligned_summary(original, entry, truth)
    detail = {}
    with Image.open(source) as opened:
        image = opened.convert('RGB')
    rgb = np.asarray(image)
    if eligible:
        target = max(eligible, key=lambda ch: len(ch['cells']))
        key = target['id']
        plane = plane_map[key]
        measure = counts[key]
        mask = native_mask(plane, image.size)
        cache = (field_cache / name if field_cache else
                 (field_root / 'original' / name if field_root else original) / 'fields')
        with image_only():
            normal, depth, hashes = source_fields(None, entry, source, image.size, cache=cache)
            direction = np.asarray(target['normal_camera'])
            pieces, partition_detail = source_regions(rgb, mask, normal, depth, direction)
            absolute = {SOURCE_ARMS[0]: [mask], SOURCE_ARMS[1]: pieces if len(pieces) >= 2 else []}
            if use_reference:
                absolute[REFERENCE_ARM] = reference_regions(mask, truth, direction)
            sky = sky_support(image)
            detail = dict(chart=key, initial_cells=len(target['cells']), masked_pixels=int(mask.sum()),
                          fields_sha256=hashes, partitions=partition_detail, trials={})
            for arm, regions in absolute.items():
                fresh, trials = [], []
                for index, region in enumerate(regions, 1):
                    result, audit = fit_region(image, rgb, plane, dict(target, id=f'{key}~p{index}'), measure, region)
                    trials.append(audit)
                    if result:
                        fresh.append(result)
                detail['trials'][arm] = trials
                if fresh:
                    fresh, _ = border_filter(fresh, sky)
                    planned = [out for ch in packet['charts']
                               for out in (fresh if ch['id'] == key else [ch])]
                    variants[arm] = planned
            split = variants[SOURCE_ARMS[1]]
            # Guarded split requires recovered full faces in every major layer
            # with at least four independent source confirmations per layer.
            trials = detail['trials'][SOURCE_ARMS[1]]
            if split != packet['charts'] and all(len(t.get('witnesses', ())) >= 4 for t in trials):
                variants[SOURCE_ARMS[2]] = split
            decision = suspected_alias(target, measure, trials, partition_detail, mask, rgb)
            detail['veto'] = decision
            if decision['veto'] and key in read(original / 'assembly.json')['selected']:
                variants[SOURCE_ARMS[3]] = [chart for chart in packet['charts'] if chart['id'] != key]
    measured = {'baseline': ordinary}
    for arm, charts in variants.items():
        destination = out / arm / 'original' / name
        measured[arm] = replay(entry, destination, packet, original, planes, rgb, charts, truth)
    result = dict(id=name, detail=detail, arms=measured)
    save(out / 'cases' / f'{name}.json', result)
    print(name, detail.get('chart'), [(k, v['score']['geometry']['strict']['correct'],
          v['score']['geometry']['strict']['extras']) for k, v in measured.items()], flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('baseline', 'out'):
        parser.add_argument('--' + key, required=True, type=Path)
    fields = parser.add_mutually_exclusive_group()
    fields.add_argument('--field-cache', type=Path)
    fields.add_argument('--field-root', type=Path)
    parser.add_argument('--case', nargs='+')
    parser.add_argument('--chart', help='Isolate one saved chart on a diagnostic view')
    parser.add_argument('--reference', action='store_true', help='Run the labeled reference-only partition')
    parser.add_argument('--workers', type=int, default=4)
    args = parser.parse_args()
    fixtures = args.baseline / 'fixtures.json'
    entries = [e for e in read(fixtures)['cases'] if not args.case or e['id'] in args.case]
    if not entries or (args.case and len(entries) != len(set(args.case))):
        parser.error('Fixture is missing one or more requested test cases')
    work = [(entry, args.baseline, args.field_cache, args.field_root, args.out, args.chart, args.reference)
            for entry in entries]
    with ProcessPoolExecutor(args.workers) as pool:
        cases = list(pool.map(job, work))
    save(args.out / 'report.json', dict(fixture_sha256=digest(fixtures), cases=cases))


if __name__ == '__main__':
    main()
