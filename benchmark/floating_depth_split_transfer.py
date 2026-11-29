"""Replay the frozen local DA3 guard with the selected-wall orientation fallback."""
from concurrent.futures import ProcessPoolExecutor, as_completed
from functools import partial
from pathlib import Path
from unittest.mock import patch
import argparse
import cv2
import numpy as np

from benchmark import floating_plane_split_proposals as proposals
from benchmark import floating_plane_split_export as export
from benchmark import floating_plane_source_choice as gate
from benchmark import floating_plane_review as review
from benchmark import floating_plane_change_evidence as evidence
from benchmark.floating_plane_local_fit import fit_planes
from benchmark.expanded_baseline import digest, read, save

OUT = Path(__file__).resolve().parents[1] / 'runs/depth-split-transfer'
ARCHIVED_SOURCE_INPUTS = proposals.source_inputs
ARMS = ('baseline', 'local', 'local-signed', 'local-refit')


def fields(entry):
    name = entry['id']
    field_set = 'shapes-da3' if name.startswith('holdout-') else ('afternoon-da3' if name.startswith('front-') else 'da3')
    if name.startswith('native-'):
        field_set = 'native-extra-da3' if name.startswith('native-extra-') else 'native-da3'
    directory = OUT / field_set
    manifest = read(directory / 'manifest.json')
    row = next(r for r in manifest['cases'] if r['id'] == entry['id'])
    assert manifest['source_commit'] == proposals.DA3_REVISION
    assert manifest['weights_sha256'] == proposals.DA3_WEIGHTS
    path = directory / (entry['id'] + '.npz')
    assert row['sha256'] == digest(path) and row['source_sha256'] == entry['rgb_sha256']
    with np.load(path) as data:
        return data['value'].copy(), row['sha256']


def cases(secondary=False, shapes=False, native=None):
    if native:
        yield from ((native,e) for e in read(OUT/native/'fixtures.json')['cases'])
        return
    if shapes:
        yield from (('shapes',e) for e in read(OUT/'shapes/fixtures.json')['cases'])
        return
    for cohort in (('afternoon-full',) if secondary else ('new-layouts', 'additional-views')):
        for entry in read(proposals.BANK / ('guard-' + cohort) / 'appearance/fixtures.json')['cases']:
            if not any(t in entry['id'] for t in ('terrace','crane','front-080-')):
                yield cohort, entry


def run(job):
    cohort, entry = job
    for module in (proposals, export, gate, review, evidence):
        module.OUT = OUT
    proposals.da3 = export.da3 = fields
    proposals.source_inputs = export.source_inputs = ARCHIVED_SOURCE_INPUTS
    if cohort in ('shapes','native','native-extra'):
        from benchmark.floating_depth_split_shapes import inputs
        proposals.source_inputs = export.source_inputs = inputs
    folder = OUT / entry['id']
    cv2.setNumThreads(1)
    if not (folder / 'source.json').is_file():
        proposals.predict(cohort, entry)
    source = read(folder / 'source.json')
    if source['chart_id'] and not (folder/'local.npz').is_file():
        with np.load(folder / 'da3.npz') as data:
            mask = data['labels'] > 0
        labels, fits = fit_planes(fields(entry)[0], mask)
        np.savez_compressed(folder/'local.npz', labels=labels)
        save(folder/'local.json', dict(fits=fits, mask_sha256=digest(folder/'local.npz')))
    with patch.object(export, 'assemble_arm', partial(export.assemble_arm, selected_orientation=True)):
        for arm in ARMS:
            export.run((cohort,entry,arm))
    picked = gate.choose(entry, ('local-refit',), 'guard.json')
    if cohort in ('shapes','native','native-extra'):
        from benchmark.mask_blocks import decoded_pack
        from benchmark.floating_depth_split_shapes import predictor_dir
        ordinary = predictor_dir(entry)/'reconstruction.zip'
        replay = folder/'baseline/export/reconstruction.zip'
        assert decoded_pack(ordinary) == decoded_pack(replay)
        proof = dict(ordinary_pack_sha256=digest(ordinary), fresh_pack_sha256=digest(replay), decoded_identical=True)
    else:
        proof = review.verify_noop(cohort,entry)
    save(folder/'verified.json',proof)
    changed = [arm for arm in ARMS[1:] if read(folder/arm/'score.json').get('modified')]
    if changed and not (folder/'placement-provenance.json').exists():
        evidence.compare(entry, changed)
    return entry['id'], picked


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--afternoon', action='store_true')
    ap.add_argument('--shapes', action='store_true')
    ap.add_argument('--native',choices=('native','native-extra'))
    ap.add_argument('--field-inputs', type=Path, help='Write source-only DA3 inference manifest and exit')
    args = ap.parse_args()
    if args.field_inputs:
        if not args.afternoon and not args.shapes and not args.native:
            entries=[e for g in ('new-layouts','additional-views') for e in read(proposals.BANK/('guard-'+g)/'appearance/fixtures.json')['cases']]
        else:
            entries=[e for _,e in cases(args.afternoon, args.shapes, args.native)]
        save(args.field_inputs,dict(cases=[dict(id=e['id'],image=e['variants']['original']['image'],source_sha256=e['rgb_sha256']) for e in entries]))
        raise SystemExit
    with ProcessPoolExecutor(args.workers) as pool:
        futures = [pool.submit(run, job) for job in cases(args.afternoon, args.shapes,args.native)]
        for future in as_completed(futures):
            print('finished', *future.result(),flush=True)
