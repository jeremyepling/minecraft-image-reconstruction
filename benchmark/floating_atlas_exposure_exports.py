"""Decode a paired material-only replay on frozen image-only Floating placements."""

from argparse import ArgumentParser
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from time import monotonic
from unittest.mock import patch

import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference
from benchmark.floating_appearance_join import attach as anchored_attach
from benchmark.floating_atlas_face_exposure import selected, source_gain
from benchmark.floating_expanded_run import score_export
from benchmark.floating_appearance_join_replay import native_reference
from benchmark.front100_grid_match_provenance import attribution, audit_cells
from benchmark.mask_blocks import decoded_pack
from benchmark.mobile_surface_evidence import export_support, parent
from benchmark.relative_face_scoring import _yaw
from benchmark.relative_face_assembly import selected_wall_orientation
from benchmark.typed_structures import pooled_scores
from engine import floating_atlas_material as material
from engine.export import JAVA_26_3_FORMAT, write_pack
from engine.floating_coplanar_placement import attach
from runtime.mode import image_only


def run(job):
    runs, case, expected, out, keep_ordinary = job
    name = case['id']
    light = case.get('lighting', 'additional-views' if expected['cohort'] == 'additional-views' else 'distinct-layouts')
    cohort = expected['cohort']
    base = runs / 'floating-grid-headroom-round/grid-bank' / ('guard-' + cohort) / 'appearance/original' / name
    historical = {'noon': runs / 'front100-expanded-split-border-20261128',
                  'distinct-layouts': runs / 'floating-grid-headroom-round/baseline/new-layouts',
                  'additional-views': runs / 'floating-grid-headroom-round/baseline/additional-views'}
    older = historical.get(light, runs / 'front100-lighting-material-round' / (light + '-baseline'))
    planes_file = older / 'original' / name / 'source-handoff/surfaces.json'
    source = Path(case['variants']['original']['image'])
    assert digest(source) == case['rgb_sha256']
    receipt = read(base / 'case.json')
    assert digest(base / 'assembly.json') == receipt['assembly_sha256']
    assert digest(base / 'oriented-charts.json') == receipt['oriented_charts_sha256']
    assert digest(base / 'reconstruction.zip') == receipt['score']['pack_sha256']
    archive = runs / 'floating-grid-depth-next-round/atlas'
    fixed_name = 'layouts' if light == 'distinct-layouts' else light
    paths = [archive / ('fixed-' + fixed_name) / 'projected-consensus' / name / 'reconstruction.zip',
             archive / ('combined-' + cohort) / 'projected-consensus' / name / 'reconstruction.zip',
             runs / 'floating-appearance-grid-promotion/anchored-replay-integrity' / cohort / name / 'reconstruction.zip',
             base / 'reconstruction.zip']
    target = next((path for path in paths if path.is_file() and digest(path) == expected['pack_sha256']), None)
    if target is None:
        raise ValueError(f'Missing pinned baseline pack for {name}')
    charts = read(base / 'oriented-charts.json')['charts']
    assembly = read(base / 'assembly.json')
    planes = read(planes_file)['planes']
    main = dict(origins=dict(assembly['selected_origins']), blocks=decoded_pack(base / 'reconstruction.zip'),
                assigned=set(map(tuple, assembly['assigned'])))
    with image_only(), Image.open(source) as image:
        rgb = np.asarray(image.convert('RGB'))
        anchored_attach(charts, main, assembly['joins'], image.size, {})
        attach(charts, main, assembly['joins'], image.size)
        pre = dict(main['blocks'])
        offered = []
        first_choices = []
        ordinary = material._agreement

        def collecting(crop, mask, h, current, catalog):
            offered.append((crop, mask))
            result = ordinary(crop, mask, h, current, catalog)
            first_choices.append((current, result))
            return result

        with patch.object(material, '_agreement', collecting):
            baseline = material.reassign(charts, main, rgb, planes)
        normalize_id = lambda value: 'minecraft:' + value.removeprefix('minecraft:')
        assert {p: normalize_id(v) for p, v in main['blocks'].items()} == decoded_pack(target)
        assert baseline['eligible'] == expected['eligible'] and baseline['changed'] == expected['changed']
        started = monotonic()
        # Cap redundant same-wall anchors. Production supplies only detected and selected wall cells.
        indices = np.linspace(0, len(offered)-1, min(64, len(offered)), dtype=int)
        gain = source_gain(offered[i] for i in indices)
        main['blocks'] = pre

        choices = iter(first_choices)

        def normalized(crop, mask, h, current, catalog):
            prior, choice = next(choices)
            if current != prior:
                raise ValueError('Replayed source cell order changed.')
            if keep_ordinary and choice != prior:
                return choice
            return ordinary(np.clip(crop * gain, 0, 255), mask, h, current, catalog)

        with patch.object(material, '_agreement', normalized):
            changed = material.reassign(charts, main, rgb, planes)
        runtime = monotonic() - started
    out = out / name
    out.mkdir(parents=True, exist_ok=True)
    pack = out / 'reconstruction.zip'
    write_pack(pack, {p: v.removeprefix('minecraft:') for p, v in main['blocks'].items()}, JAVA_26_3_FORMAT)
    written = decoded_pack(pack)
    assert written == {p: normalize_id(v) for p, v in main['blocks'].items()}
    assert written.keys() == decoded_pack(target).keys()
    updated = dict(assembly, size=len(written), assigned=list(main['assigned']))
    if updated['orientation'] is None:
        updated['orientation'], _ = selected_wall_orientation(charts, main['origins'])
    reference = load_reference(case)
    before, before_map = score_export(case, target, updated, reference=reference)
    after, after_map = score_export(case, pack, updated, reference=reference)
    assert before['geometry'] == after['geometry'] and before['translation'] == after['translation']
    assert before_map.keys() == after_map.keys()
    matched = reference.truth.keys() & before_map.keys()
    gains = {p for p in matched if before_map[p] != reference.truth[p] == after_map[p]}
    losses = {p for p in matched if before_map[p] == reference.truth[p] != after_map[p]}
    native = {}
    if gains or losses:
        surfaces = {parent(c['id']): dict(exports={}, decisions=[]) for c in charts}
        evidence = dict(updated, selected_origins=main['origins'], folder=out, projected_material=changed)
        export_support(surfaces, charts, 'normalized', evidence)
        cells = [cell for s in surfaces.values() for cell in s['exports']['normalized']['cells']]
        registered = {tuple(np.array(_yaw(c['xyz'], after['yaw_quarters'])) + after['translation']): c
                      for c in cells}
        owners, faces, blocks = native_reference(case, reference)
        audits, _ = audit_cells([registered[p] for p in gains | losses], owners, faces, blocks)
        for key, positions in [('gained', gains), ('lost', losses)]:
            native[key] = attribution(positions, registered, audits, faces, blocks)['categories']
    row = dict(id=name, split=case['split'], light=light, eligible=baseline['eligible'], gain=gain.tolist(),
               ordinary_changes=baseline['changed'], normalized_changes=changed['changed'], seconds=runtime,
               gained=len(gains), lost=len(losses), native=native, baseline=before, candidate=after, source_handoff=digest(planes_file),
               oriented_charts=receipt['oriented_charts_sha256'], assembly=receipt['assembly_sha256'])
    save(out / 'receipt.json', row)
    return row


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('runs', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--workers', type=int, default=3)
    parser.add_argument('--all-heldout', action='store_true', help='Replay every validation and test layout.')
    parser.add_argument('--keep-ordinary', action='store_true',
                        help='Keep accepted ordinary replacements and normalize only on abstentions.')
    cohort = parser.add_mutually_exclusive_group()
    cohort.add_argument('--distinct-layouts', action='store_true', help='Use 23 independent non-Front layouts.')
    cohort.add_argument('--additional-views', action='store_true', help='Use 69 alternate views of the distinct layouts.')
    args = parser.parse_args()
    bank = args.runs / 'floating-grid-headroom-round/grid-bank'
    _, layouts = selected(bank, per_family=None if args.all_heldout else 2)
    expected = {r['id']: r for r in read(Path('benchmark/reviews/floating-projected-atlas-materials/verification.json.gz'))['frozen']}
    cases = [c for group in layouts for c in group if c['split'] != 'train']
    if args.distinct_layouts:
        cases = read(bank / 'guard-new-layouts/appearance/fixtures.json')['cases']
    if args.additional_views:
        cases = read(bank / 'guard-additional-views/appearance/fixtures.json')['cases']
    jobs = [(args.runs, c, expected[c['id']], args.output, args.keep_ordinary) for c in cases]
    with ProcessPoolExecutor(args.workers) as pool:
        rows = list(pool.map(run, jobs))
    grouped = {}
    for light in ['all', *sorted({r['light'] for r in rows})]:
        subset = [r for r in rows if light == 'all' or r['light'] == light]
        grouped[light] = {a: {k: pooled_scores([r[a][k] for r in subset]) for k in ('geometry','scores')}
                          for a in ('baseline', 'candidate')}
        grouped[light].update(gained=sum(r['gained'] for r in subset),lost=sum(r['lost'] for r in subset))
    save(args.output / 'summary.json', grouped)
    save(args.output / 'cases.json.gz', rows)


if __name__ == '__main__':
    main()
