"""Replay the anchored join on frozen panel 04 charts and verified exported packs."""
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_score_validation import _native_owners
from benchmark.expanded_scores import load_reference
from benchmark.floating_appearance_join import attach
from benchmark.floating_expanded_run import score_export
from benchmark.mask_blocks import decoded_pack
from benchmark.front100_grid_match_provenance import attribution, audit_cells
from benchmark.mobile_surface_evidence import export_support, parent
from benchmark.relative_face_scoring import _yaw
from benchmark.typed_structures import pooled_scores
from engine.export import JAVA_26_3_FORMAT, write_pack


def native_reference(case, reference):
    frame = Path(case['frame'])
    if reference.hashes != case['reference_sha256']:
        raise ValueError(f'Changed recorded reference: {frame}')
    labels = read(frame / 'labels.json')
    with np.load(frame / 'labels.npz', allow_pickle=False) as stored:
        owners = stored['face_id']
        _native_owners(labels, owners, stored['depth_z'], reference.pose)
    return owners, {face['id']: face for face in labels['faces']}, {block['id']: block for block in labels['blocks']}


def replay(job):
    src, out, case = job
    root = src / 'original' / case['id']
    packet = read(root / 'case.json')
    if packet['source_sha256'] != case['rgb_sha256']:
        raise ValueError('Source mismatch')
    for file, key in [('charts.json','charts_sha256'), ('oriented-charts.json','oriented_charts_sha256'),
                      ('assembly.json','assembly_sha256')]:
        if digest(root / file) != packet[key]:
            raise ValueError(f'Changed {file}')
    baseline = packet['score']
    if digest(root / 'reconstruction.zip') != baseline['pack_sha256']:
        raise ValueError('Pack mismatch')
    assembly = read(root / 'assembly.json')
    charts = read(root / 'oriented-charts.json')['charts']
    main = dict(origins=dict(assembly['selected_origins']), blocks=decoded_pack(root / 'reconstruction.zip'),
                assigned=set(map(tuple, assembly['assigned'])))
    source = Path(case['variants']['original']['image'])
    if digest(source) != case['rgb_sha256']:
        raise ValueError(f'Changed source image: {source}')
    with Image.open(source) as image:
        checks = attach(charts, main, assembly['joins'], image.size, {})
    candidate = baseline
    accepted = any(r.get('accepted') for r in checks)
    paired = dict(gained=0, lost=0, extra_added=0, extra_removed=0)
    native = {}
    if accepted:
        pack = out / case['id'] / 'reconstruction.zip'
        pack.parent.mkdir(parents=True, exist_ok=True)
        expected = {p: b.removeprefix('minecraft:') for p, b in main['blocks'].items()}
        write_pack(pack, expected, JAVA_26_3_FORMAT)
        if decoded_pack(pack) != {p:'minecraft:' + b for p,b in expected.items()}:
            raise ValueError('Export did not preserve placement or ID')
        reference = load_reference(case)
        candidate, aligned = score_export(case, pack, dict(assembly, size=len(expected), assigned=main['assigned']),
                                          reference=reference)
        before = {tuple(r[:3]) for r in read(root / 'aligned-placements.json.gz')}
        added, removed = aligned.keys() - before, before - aligned.keys()
        paired = dict(gained=len(added & reference.truth.keys()), lost=len(removed & reference.truth.keys()),
                      extra_added=len(added - reference.truth.keys()), extra_removed=len(removed - reference.truth.keys()))
        surfaces = {parent(c['id']):dict(exports={}, decisions=[]) for c in charts}
        export_support(surfaces, charts, 'joined', dict(assembly, selected_origins=main['origins'], folder=pack.parent))
        cells = [cell for s in surfaces.values() for cell in s['exports']['joined']['cells']]
        registered = {tuple(a+b for a,b in zip(_yaw(c['xyz'], candidate['yaw_quarters']),
                                               candidate['translation'])):c for c in cells}
        owners, faces, blocks = native_reference(case, reference)
        gained = added & reference.truth.keys()
        audited, _ = audit_cells([registered[p] for p in gained], owners, faces, blocks)
        native = attribution(gained, registered, audited, faces, blocks)['categories']
        save(pack.parent / 'aligned.json.gz', [[*p,b] for p,b in sorted(aligned.items())])
    return dict(id=case['id'], baseline=baseline, candidate=candidate, accepted=accepted, checks=checks, paired=paired,
                native=native,
                charts_sha256=packet['charts_sha256'], source_sha256=case['rgb_sha256'])


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('bank',type=Path)
    parser.add_argument('out',type=Path)
    parser.add_argument('--workers',type=int,default=4)
    opts = parser.parse_args()
    for name in ('morning-full','noon','afternoon-full','new-layouts','additional-views'):
        src = opts.bank / ('guard-' + name) / 'appearance'
        out = opts.out / name
        cases = read(src / 'fixtures.json')['cases']
        with ProcessPoolExecutor(opts.workers) as pool:
            rows = list(pool.map(replay, [(src,out,c) for c in cases]))
        summary = {arm:{field:pooled_scores([row[arm][field] for row in rows]) for field in ('geometry','scores')}
                   for arm in ('baseline','candidate')}
        summary.update(accepted=sum(r['accepted'] for r in rows), cases=len(rows),
                       reasons=dict(Counter(c['reason'] for r in rows for c in r['checks'])))
        save(out / 'rows.json.gz', rows)
        save(out / 'summary.json', summary)
        print(name,summary['accepted'],[r['id'] for r in rows if r['accepted']],flush=True)


if __name__ == '__main__':
    main()
