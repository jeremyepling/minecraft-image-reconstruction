"""Re-rank wall IDs and measure the decoded effect without moving any placed blocks."""

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference, pooled_typed
from benchmark.floating_appearance_join import attach
from benchmark.floating_appearance_join_replay import native_reference
from benchmark.floating_atlas_projection_replay import rankings
from benchmark.floating_expanded_run import score_export
from benchmark.floating_grid_atlas_checks import TEXELS
from benchmark.floating_package_rechecks import native_mask
from benchmark.front100_grid_match_provenance import attribution, audit_cells
from benchmark.mask_blocks import decoded_pack
from benchmark.mobile_surface_evidence import export_support, parent
from benchmark.relative_face_scoring import _yaw
from benchmark.typed_structures import pooled_scores
from engine.export import JAVA_26_3_FORMAT, write_pack
from engine.geometry import bilinear, project
from runtime.mode import image_only


MODES = ('projected-exposure', 'projected-consensus')


def source_crops(cells, charts, rgb, planes):
    shape = rgb.shape[:2]
    masks = {}
    for cell in cells:
        chart = charts[cell['chart']]
        cid = parent(chart['id'])
        if abs(chart['normal_axis']) == 2 or cid not in planes:
            continue
        if cid not in masks:
            masks[cid] = native_mask(planes[cid], shape[::-1])
        quad = np.asarray(cell['quad'])
        if np.linalg.norm(quad - np.roll(quad, 1, axis=0), axis=1).min() < 8:
            continue
        u, v = cell['uv']
        h = np.asarray(chart['H']) @ [[1, 0, u], [0, 1, v], [0, 0, 1]]
        xy = project(h, TEXELS)
        x, y = np.floor(xy).astype(int).transpose(2, 0, 1)
        in_image = (x >= 0) & (x < shape[1]) & (y >= 0) & (y < shape[0])
        mask = np.zeros((16, 16), dtype=bool)
        mask[in_image] = masks[cid][y[in_image], x[in_image]]
        if mask.mean() >= .90:
            yield cell, rankings(bilinear(rgb, xy), mask, h)


def choose_material(current, arms):
    exposure, image_only_rank = arms['projected-exposure'], arms['projected']
    new = exposure['block_id']
    consensus = (
        new == image_only_rank['block_id'] and (exposure['margin'] or 0.) >= .10
        and current not in exposure['same_texture_ids']
    )
    return {'projected-exposure': new or current,
            'projected-consensus': new if new and consensus else current}


def assemble_baseline(case, leaf, cached, row, size):
    receipt = read(leaf / 'case.json')
    assembly_file = leaf / 'assembly.json'
    oriented_file = leaf / 'oriented-charts.json'
    if (receipt['source_sha256'] != case['rgb_sha256']
            or digest(assembly_file) != receipt['assembly_sha256']
            or digest(oriented_file) != receipt['oriented_charts_sha256']):
        raise ValueError(f'Changed chart or assembly handoff: {leaf}')
    assembly, charts = read(assembly_file), read(oriented_file)['charts']
    before = decoded_pack(leaf / 'reconstruction.zip')
    main = dict(origins=dict(assembly['selected_origins']), blocks=before,
                assigned=set(map(tuple, assembly['assigned'])))
    checks = attach(charts, main, assembly['joins'], size, {})
    if checks != row['checks']:
        raise ValueError(f'Changed current attachment checks: {leaf}')
    folder = cached if row['accepted'] else leaf
    old_pack = folder / 'reconstruction.zip'
    normalized = {p: 'minecraft:' + block.removeprefix('minecraft:') for p, block in main['blocks'].items()}
    if (digest(old_pack) != row['candidate']['pack_sha256']
            or decoded_pack(old_pack) != normalized):
        raise ValueError(f'Current pack does not match the verified replay: {leaf}')
    assembly.update(selected=sorted(main['origins']), selected_origins=main['origins'],
                    assigned=sorted(main['assigned']), size=len(main['blocks']))
    return charts, assembly, folder, normalized


def run(job):
    case, leaf, current, handoff, row, out, guard = job
    cv2.setNumThreads(1)
    name = case['id']
    source = Path(case['variants']['original']['image'])
    if digest(source) != case['rgb_sha256'] or read(handoff/'build-manifest.json')['image_sha256'] != case['rgb_sha256']:
        raise ValueError(f'Changed source: {source}')
    planes = {p['id']: p for p in read(handoff / 'surfaces.json')['planes']}
    baseline = row['candidate']
    with image_only(), Image.open(source) as image:
        rgb = np.asarray(image.convert('RGB'))
        charts, assembly, folder, blocks = assemble_baseline(case, leaf, current, row, image.size)
        donors = set()
        if guard is not None:
            receipt = read(guard/'receipt.json')
            choice = receipt['arms']['coplanar-anchor-budget']
            if receipt['source'] != case['rgb_sha256'] or receipt['baseline'] != baseline:
                raise ValueError(f'Changed coplanar evidence: {guard}')
            donors = set(choice['accepted'])
            folder = guard/'coplanar-anchor-budget'
            if not donors or digest(folder/'reconstruction.zip') != choice['score']['pack_sha256']:
                raise ValueError(f'Changed guarded placement pack: {guard}')
            blocks = decoded_pack(folder/'reconstruction.zip')
            baseline = choice['score']
            assembly.update(selected=sorted(choice['origins']), selected_origins=choice['origins'],
                            size=len(blocks))
        surfaces = {parent(c['id']): dict(exports={}, decisions=[]) for c in charts}
        export_support(surfaces, charts, 'baseline', dict(assembly, folder=folder))
        cells = [cell for surface in surfaces.values() for cell in surface['exports']['baseline']['cells']]
        if donors:
            assigned = set(map(tuple, assembly['assigned']))
            assigned.update(c['xyz'] for c in cells if c['chart'] in donors and not c['fallback'])
            assembly['assigned'] = sorted(assigned)
        candidates = {mode: {} for mode in MODES}
        available = 0
        for cell, arms in source_crops(cells, {c['id']: c for c in charts}, rgb, planes):
            available += 1
            current_id = cell['block']
            for mode, material in choose_material(current_id, arms).items():
                if material != current_id:
                    candidates[mode][cell['xyz']] = material
    result = {mode: dict(score=baseline, changed=0, gained=0, lost=0) for mode in MODES}
    reference = load_reference(case)
    before_score, before = score_export(case, folder/'reconstruction.zip', assembly, reference=reference)
    if before_score != baseline:
        raise ValueError(f'Baseline score disagrees with the checked replay: {leaf}')
    if not before or not any(candidates.values()):
        return dict(id=name, source_sha256=case['rgb_sha256'], baseline=baseline, trials=result,
                    eligible=available)
    yaw, translation = baseline['yaw_quarters'], baseline['translation']
    registered = {tuple(np.array(_yaw(cell['xyz'], yaw)) + translation): cell for cell in cells}
    owners, faces, material_blocks = native_reference(case, reference)
    for mode, changes in candidates.items():
        if not changes:
            continue
        destination = out/mode/name
        destination.mkdir(parents=True, exist_ok=True)
        pack = destination/'reconstruction.zip'
        IDs = blocks | changes
        write_pack(pack, {p: block.removeprefix('minecraft:') for p, block in IDs.items()}, JAVA_26_3_FORMAT)
        if decoded_pack(pack) != IDs:
            raise ValueError(f'Pack failed material readback: {pack}')
        score, aligned = score_export(case, pack, assembly, reference=reference)
        if (before.keys() != aligned.keys() or score['translation'] != translation
                or score['geometry'] != baseline['geometry']):
            raise ValueError(f'A material trial changed the registered geometry: {pack}')
        right_before = {p for p, b in before.items() if reference.truth.get(p) == b}
        right_after = {p for p, b in aligned.items() if reference.truth.get(p) == b}
        gains, losses = right_after-right_before, right_before-right_after
        audits, _ = audit_cells([registered[p] for p in gains | losses], owners, faces, material_blocks)
        native = {key: attribution(positions, registered, audits, faces, material_blocks)['categories']
                  for key, positions in (('gained', gains), ('lost', losses))}
        result[mode] = dict(score=score, changed=len(changes), gained=len(gains), lost=len(losses), native=native)
    return dict(id=name, source_sha256=case['rgb_sha256'], baseline=baseline, trials=result,
                eligible=available)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('runs', type=Path)
    parser.add_argument('out', type=Path)
    parser.add_argument('cohort', choices=('noon', 'new-layouts', 'additional-views', 'morning-full', 'afternoon-full'))
    parser.add_argument('--workers', type=int, default=4)
    parser.add_argument('--guard', type=Path, help='Test material only on packs changed by the matched coplanar guard.')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    headroom = args.runs/'floating-grid-headroom-round'
    original = {
        'noon': args.runs/'front100-expanded-split-border-20261128',
        **{name: headroom/'baseline'/name for name in ('new-layouts', 'additional-views')},
        **{f'{light}-full': args.runs/'front100-lighting-material-round'/f'{light}-baseline'
           for light in ('morning', 'afternoon')},
    }[args.cohort]
    bank = headroom/'grid-bank'/f'guard-{args.cohort}'/'appearance'
    current = args.runs/'floating-appearance-grid-promotion/anchored-replay-integrity'/args.cohort
    fixtures = bank/'fixtures.json'
    if digest(fixtures) != digest(original/'fixtures.json'):
        raise ValueError('Source and scored fixture manifests disagree')
    receipts = {r['id']: r for r in read(current/'rows.json.gz')}
    jobs = []
    for case in read(fixtures)['cases']:
        key = case['id']
        guard_leaf = args.guard/args.cohort/key if args.guard else None
        if guard_leaf and not read(guard_leaf/'receipt.json')['arms']['coplanar-anchor-budget']['accepted']:
            continue
        jobs.append((case, bank/'original'/key, current/key, original/'original'/key/'source-handoff',
                     receipts[key], args.out, guard_leaf))
    rows = []
    with ProcessPoolExecutor(args.workers) as pool:
        for row in pool.map(run, jobs):
            rows.append(row)
            print(row['id'], row['eligible'], {mode: (value['gained'], value['lost'])
                                              for mode, value in row['trials'].items()}, flush=True)
    summaries = {}
    for arm in ('baseline', *MODES):
        mode = None if arm == 'baseline' else arm
        scores = [row['baseline'] if mode is None else row['trials'][mode]['score'] for row in rows]
        summary = dict(geometry=pooled_scores([score['geometry'] for score in scores]),
                       typed=pooled_typed([score['scores'] for score in scores]))
        if mode:
            summary.update({k: sum(row['trials'][mode][k] for row in rows)
                            for k in ('changed', 'gained', 'lost')})
            for side in ('gained', 'lost'):
                counts = Counter()
                for row in rows:
                    counts.update(row['trials'][mode].get('native', {}).get(side, {}))
                summary['native_' + side] = dict(counts)
        summaries[arm] = summary
    save(args.out/'results.json.gz', dict(cohort=args.cohort, fixture_sha256=digest(fixtures),
                                          guarded_placement=bool(args.guard), cases=rows, summary=summaries))


if __name__ == '__main__':
    main()
