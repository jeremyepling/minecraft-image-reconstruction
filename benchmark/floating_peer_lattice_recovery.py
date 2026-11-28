"""Test an existing source ruler on a neighboring observed mask lacking a grid."""

import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from shutil import copyfile

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_wall_rulers import resample
from benchmark.floating_cloud_replay import check_handoff
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import border_filter, native_mask
from benchmark.floating_selective_replay import assemble_arm
from benchmark.full_block_lattice import verify_sprite
from benchmark.mobile_surface_evidence import parent
from engine.floating_sky import sky_support
from engine.geometry import UNIT, project
from runtime.mode import image_only


def donor_proof(chart, rgb):
    h = np.asarray(chart['H'])
    selected = sorted([(row['u'], row['v']) for row in chart['cells']])
    if 'export_uv' in chart:
        kept = set(map(tuple, chart['export_uv']))
        selected = [p for p in selected if p in kept]
    if len(selected) < 8:
        return None
    sample = np.asarray(selected)[np.linspace(0, len(selected)-1, min(20, len(selected))).astype(int)]
    quads = project(h, sample[:, None] + UNIT)
    reading = [verify_sprite(rgb, quad[[3, 2, 1, 0]]) for quad in quads]
    good = np.array([r is not None and r[2] >= .70 for r in reading])
    if good.sum() < max(4, .30*len(good)):
        return None
    widths = np.linalg.norm(quads - np.roll(quads, 1, axis=1), axis=-1).min(1)
    return dict(pitch=float(np.median(widths[good])), sample_count=len(good), verified=int(good.sum()),
                confidence=float(np.median([r[2] for r in reading if r is not None])))


def recipient_candidate(plane, donor_chart, proof, mask, points, sky, rgb):
    h = np.asarray(donor_chart['H'])
    inverse = np.linalg.inv(h)
    denominator = points @ inverse[2, :2] + inverse[2, 2]
    if (denominator.min() <= 0 <= denominator.max()
            or np.min(abs(denominator)) < 1e-5 * np.median(abs(denominator))):
        return None, {'reason': 'ruler crosses its horizon'}
    positions = project(inverse, points)
    if not np.isfinite(positions).all() or np.max(np.ptp(positions, axis=0)) > 180:
        return None, {'reason': 'ruler singular or too dense on recipient'}
    seed = dict(id=plane['id'], normal_camera=plane['normal_camera'],
                relative_inverse_depth=plane.get('relative_inverse_depth'), method='peer-ruler-transfer', cells=[])
    chart = resample(seed, h, mask, rgb, points)
    matched = [c for c in chart['cells'] if not c['fallback'] and c['confidence'] >= .70]
    fraction = len(matched) / max(1, len(chart['cells']))
    support = dict(recipient_candidates=len(chart['cells']), verified=len(matched), fraction=fraction,
                   transferred_from=donor_chart['id'], donor_verification=proof)
    if len(matched) < 6 or fraction < .45:
        return None, dict(support, reason='too few measured whole faces')
    good = np.array([(c['u'], c['v']) for c in matched])
    if np.min(np.ptp(good, axis=0)) < 2:
        return None, dict(support, reason='whole-face matches do not span both axes')
    chart['cells'] = matched
    chart['confidence'] = float(np.mean([c['confidence'] for c in matched]))
    return border_filter([chart], sky)[0][0], dict(support, reason='accepted')


def run(job):
    entry, ordinary, input_root, output = job
    cv2.setNumThreads(1)
    name = entry['id']
    base = read(input_root / 'case.json')
    source = Path(entry['variants']['original']['image'])
    handoff = ordinary / 'source-handoff'
    packet = read(input_root / 'charts.json')
    check_handoff(packet, handoff, entry['rgb_sha256'])
    if digest(source) != entry['rgb_sha256'] or digest(input_root / 'charts.json') != base['charts_sha256']:
        raise ValueError(f'Unverified source/chart checkpoint: {name}')
    planes = read(handoff / 'surfaces.json')['planes']
    by_id = {plane['id']: plane for plane in planes}
    present = defaultdict(list)
    for chart in packet['charts']:
        if chart.get('cells') and chart.get('normal_camera') is not None and abs(chart['normal_camera'][1]) < .67:
            present[parent(chart['id'])].append(chart)
    offered, checks = {}, {}
    with image_only(), Image.open(source) as opened:
        image = opened.convert('RGB')
        rgb = np.asarray(image)
        sky = sky_support(image)
        candidates = [p for p in planes if p['id'] not in present and p.get('normal_camera') is not None
                      and abs(p['normal_camera'][1]) < .67 and p.get('support_area', 0) >= 120]
        donors = []
        for cid, charts in present.items():
            if cid not in by_id or not candidates:
                continue
            mask = native_mask(by_id[cid], image.size)
            distance = cv2.distanceTransform((~mask).astype('B'), cv2.DIST_L2, 3)
            for chart in charts:
                proof = donor_proof(chart, rgb)
                if proof is not None:
                    donors.append((chart, proof, distance))
        scalars = [p['relative_inverse_depth'] for p in planes if p.get('relative_inverse_depth') is not None]
        depth_tolerance = max(.035, .20*np.ptp(scalars)) if scalars else .035
        for target in sorted(candidates, key=lambda p: -p['support_area'])[:14]:
            target_id = target['id']
            mask = native_mask(target, image.size) & ~sky
            checks[target_id] = []
            if mask.sum() < 150:
                continue
            sampled = np.column_stack(np.where(mask)[::-1])[::3] + .5
            tests = []
            target_depth = target.get('relative_inverse_depth')
            for c, evidence, distance in donors:
                if np.dot(c['normal_camera'], target['normal_camera']) < .96:
                    continue
                donor_depth = c.get('relative_inverse_depth')
                if donor_depth is not None and target_depth is not None and abs(target_depth-donor_depth) > depth_tolerance:
                    continue
                gap = float(np.quantile(distance[mask][::5], .15))
                if gap <= max(14., 2.25*evidence['pitch']):
                    tests.append((gap, -evidence['confidence'], c, evidence))
            choices = []
            for gap, _, chart, proof in sorted(tests, key=lambda x:(x[0], x[1]))[:3]:
                found, info = recipient_candidate(target, chart, proof, mask, sampled, sky, rgb)
                checks[target_id].append(dict(info, image_gap_px=gap, donor=chart['id']))
                if found is not None:
                    choices.append(found)
            if choices:
                offered[target_id] = max(choices, key=lambda c: (len(c['cells'])*c['confidence'], c['confidence']))
        if offered:
            names = {c['id'] for c in packet['charts']}
            charts = [offered.get(c['id'], c) for c in packet['charts']]
            charts.extend(value for key, value in offered.items() if key not in names)
            changed = dict(packet, charts=charts)
            dst = output / 'original' / name
            dst.parent.mkdir(parents=True, exist_ok=True)
            assembly = assemble_arm(changed, planes, rgb, {}, 2.5, dst, save_trace=True)
            save(dst / 'charts.json', changed)
    score = base['score']
    if offered:
        score, aligned = score_export(entry, dst / 'reconstruction.zip', assembly)
        save(dst / 'aligned-placements.json.gz', [[*p, name] for p, name in sorted(aligned.items())])
        save(dst / 'case.json', dict(base, score=score, charts_sha256=digest(dst / 'charts.json'),
              oriented_charts_sha256=digest(dst / 'oriented-charts.json'), assembly_sha256=digest(dst / 'assembly.json')))
    else:
        dst = output / 'original' / name
        dst.mkdir(parents=True)
        for filename in ('reconstruction.zip', 'charts.json', 'oriented-charts.json', 'assembly.json',
                         'aligned-placements.json.gz', 'case.json'):
            copyfile(input_root / filename, dst / filename)
    return dict(id=name, split=entry['split'], donors=len(donors), targets=len(candidates), proposed=sorted(offered),
                checks=checks, before=base['score'], after=score)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ('fixtures', 'baseline', 'out'):
        parser.add_argument('--' + arg, type=Path, required=True)
    parser.add_argument('--input', type=Path)
    parser.add_argument('--workers', type=int, default=4)
    parser.add_argument('--case', nargs='+')
    args = parser.parse_args()
    input_root = args.input or args.baseline
    jobs = [(entry, args.baseline / 'original' / entry['id'], input_root / 'original' / entry['id'], args.out)
            for entry in read(args.fixtures)['cases']
            if (not args.case or entry['id'] in args.case) and (input_root / 'original' / entry['id'] / 'case.json').is_file()]
    if not jobs:
        parser.error('No matching completed source exports')
    records = []
    with ProcessPoolExecutor(args.workers) as pool:
        for row in pool.map(run, jobs):
            records.append(row)
            save(args.out / 'audit' / (row['id'] + '.json'), row)
            print(row['id'], row['donors'], row['proposed'], row['after']['geometry']['strict'], flush=True)
    save(args.out / 'results.json', dict(fixtures_sha256=digest(args.fixtures), cases=records))


if __name__ == '__main__':
    main()
