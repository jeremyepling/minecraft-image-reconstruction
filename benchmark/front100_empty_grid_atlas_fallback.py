"""Try a photographed full-sprite grid when ordinary Floating exported an empty build."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_wall_rulers import resample
from benchmark.floating_cloud_replay import check_handoff
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import border_filter, native_mask
from benchmark.floating_selective_replay import assemble_arm
from benchmark.front100_single_plane_fit import judge, refine, template_proposals
from benchmark.mask_blocks import decoded_pack
from engine.floating_sky import sky_support
from runtime.mode import image_only


def select_grid(rgb, mask):
    samples = np.column_stack(np.nonzero(mask)[::-1])[::4] + .5
    options = []
    for scale in (.25, .38):
        offers, _ = template_proposals(rgb, mask, scale, repeat=True)
        for label, h in offers:
            score, proof = judge(h, samples, mask, rgb)
            options.append((f'{scale}-{label}', h, score, proof))
    options.sort(key=lambda row: -row[2])
    for label, old, _, evidence in options[:3]:
        if evidence.get('verified', 0) < 3:
            continue
        h = refine(old, mask, rgb, samples)
        if h is not None:
            score, proof = judge(h, samples, mask, rgb)
            options.append((label + '-refit', h, score, proof))
    eligible = [row for row in options if row[2] >= .12
                and row[3].get('verified', 0) >= max(4, .30 * row[3].get('tested', 0))
                and row[3].get('verified_span_fraction', 0) >= .35]
    choice = max(eligible, key=lambda row: row[2], default=None)
    proof = dict(proposed=len(options), eligible=len(eligible), top=[
        dict(candidate=label, score=score, **m) for label, _, score, m in sorted(options, key=lambda row: -row[2])[:4]])
    return choice, proof


def run(job):
    entry, saved, output, verified_only = job
    cv2.setNumThreads(1)
    name = entry['id']
    original = read(saved / 'case.json')
    source = Path(entry['variants']['original']['image'])
    handoff = saved / 'source-handoff'
    pack = saved / 'reconstruction.zip'
    packet = read(saved / 'charts.json')
    check_handoff(packet, handoff, entry['rgb_sha256'])
    if (digest(source) != entry['rgb_sha256'] or digest(pack) != original['score']['pack_sha256']
            or digest(saved / 'charts.json') != original['charts_sha256']):
        raise ValueError(f'Frozen baseline fingerprint differs for {name}')
    if decoded_pack(pack):
        raise ValueError(f'Fallback fixture {name} must have an empty ordinary export')
    with image_only(), Image.open(source) as opened:
        image = opened.convert('RGB')
        rgb = np.asarray(image)
        sky = sky_support(image)
        planes = read(handoff / 'surfaces.json')['planes']
        eligible = [p for p in planes if p['support_area'] >= 750
                    and p.get('normal_camera') is not None and abs(p['normal_camera'][1]) < .67]
        eligible.sort(key=lambda p: -p['support_area'])
        old = {c['id']: c for c in packet['charts']}
        fitted, evidence = {}, {}
        for plane in eligible[:4]:
            pid = plane['id']
            supported = native_mask(plane, image.size) & ~sky
            if supported.sum() < 750:
                continue
            choice, proof = select_grid(rgb, supported)
            evidence[pid] = dict(proof, chosen=choice[0] if choice is not None else None)
            if choice is None:
                continue
            _, h, confidence, _ = choice
            seed = {k: v for k, v in old.get(pid, {}).items() if k not in ('axes', 'normal_axis', 'export_uv', 'export_cells')}
            seed.update(id=pid, method='empty-grid-native-atlas', normal_camera=plane['normal_camera'],
                        relative_inverse_depth=plane['relative_inverse_depth'], cells=[])
            if plane.get('quad') is not None:
                seed['surface_quad'] = plane['quad']
            points = np.column_stack(np.nonzero(supported)[::-1]) + .5
            chart = resample(seed, h, supported, rgb, points)
            chart['confidence'] = confidence
            if verified_only:
                chart['cells'] = [cell for cell in chart['cells'] if not cell['fallback']]
            if chart['cells']:
                fitted[pid] = border_filter([chart], sky)[0][0]
        out = output / 'original' / name
        augmented = [fitted.get(c['id'], c) for c in packet['charts']]
        augmented += [c for k, c in fitted.items() if k not in old]
        if fitted:
            out.parent.mkdir(parents=True, exist_ok=True)
            new_packet = dict(packet, charts=augmented)
            assembly = assemble_arm(new_packet, planes, rgb, {}, 2.5, out, save_trace=True)
            save(out / 'charts.json', new_packet)
    after = original['score']
    if fitted:
        after, aligned = score_export(entry, out / 'reconstruction.zip', assembly)
        save(out / 'aligned-placements.json.gz', [[*pos, block] for pos, block in sorted(aligned.items())])
        save(out / 'case.json', dict(original, score=after, assembly_sha256=digest(out / 'assembly.json'),
                                     charts_sha256=digest(out / 'charts.json'), oriented_charts_sha256=digest(out / 'oriented-charts.json')))
    return dict(id=name, before=original['score'], after=after, fitted=sorted(fitted), proof=evidence)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for path in ('baseline', 'out'):
        parser.add_argument('--' + path, required=True, type=Path)
    parser.add_argument('--case', nargs='+')
    parser.add_argument('--max-empty', type=int)
    parser.add_argument('--workers', type=int, default=2)
    parser.add_argument('--verified-only', action='store_true', help='Place only sampled cells that pass whole-sprite verification')
    args = parser.parse_args()
    manifest = args.baseline / 'fixtures.json'
    jobs = []
    for entry in read(manifest)['cases']:
        case = entry['id']
        saved = args.baseline / 'original' / case
        if (saved / 'verified-baseline.json').is_file() and (args.case is None or case in args.case):
            if read(saved / 'case.json')['score']['exported'] == 0:
                jobs.append((entry, saved, args.out, args.verified_only))
    if args.max_empty is not None:
        jobs = jobs[:args.max_empty]
    if not jobs:
        parser.error('No empty published ordinary exports in the requested frames')
    args.out.mkdir(parents=True)
    results = []
    with ProcessPoolExecutor(args.workers) as pool:
        for row in pool.map(run, jobs):
            results.append(row)
            save(args.out / 'audit' / (row['id'] + '.json'), row)
            print(row['id'], row['fitted'], row['after']['geometry']['strict'], flush=True)
    save(args.out / 'results.json', dict(fixture_sha256=digest(manifest), verified_only=args.verified_only, cases=results))


if __name__ == '__main__':
    main()
