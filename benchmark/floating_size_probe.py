"""Test the frozen two-scale predicate in isolation on each real transfer chart."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import importlib.util
from pathlib import Path

import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_score_validation import _native_owners
from benchmark.floating_owner_size_guard import scale_evidence
from engine.geometry import UNIT, project
from runtime.mode import image_only


def predict(job):
    entry, base, out, selected = job
    cid = entry['id']
    src = base/'original'/cid/'charts.json'
    image = Path(entry['variants']['original']['image'])
    with image_only():
        if digest(image) != entry['rgb_sha256']:
            raise ValueError(f'Image mismatch: {cid}')
        rgb = np.array(Image.open(image).convert('RGB'))
        evidence = {chart['id']: scale_evidence(chart, rgb) for chart in read(src)['charts']
                    if selected is None or chart['id'] in selected}
        if selected is not None and selected != evidence:
            raise ValueError(f'Source prediction differs from assembly: {cid}')
        save(out/'predictions'/f'{cid}.json',dict(source=digest(image),charts=digest(src),evidence=evidence))


def score(job):
    entry, base, out, _, implementation = job
    spec = importlib.util.spec_from_file_location('native_overlap', implementation)
    native = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(native)
    cid = entry['id']
    folder = Path(entry['frame'])
    if any(digest(folder/name) != pin for name,pin in entry['reference_sha256'].items()):
        raise ValueError(f'Reference fingerprint mismatch: {cid}')
    labels = read(folder/'labels.json')
    faces = {f['id']:f for f in labels['faces']}
    with np.load(folder/'labels.npz',allow_pickle=False) as archive:
        ids = archive['face_id']
        _native_owners(labels, ids, archive['depth_z'],read(folder/'camera.json'))
    src = base/'original'/cid/'charts.json'
    frozen = read(out/'predictions'/f'{cid}.json')
    if frozen['charts'] != digest(src) or frozen['source'] != entry['rgb_sha256']:
        raise ValueError(f'Probe inputs mismatch: {cid}')
    records = {}
    accepted, rejected = set(), set()
    for c in read(src)['charts']:
        if c['id'] not in frozen['evidence']:
            continue
        pred = frozen['evidence'][c['id']]
        h = np.asarray(c['H'])
        allowed = set(map(tuple,c['export_uv'])) if 'export_uv' in c else None
        ratios, matches = [], set()
        for cell in c['cells']:
            uv = cell['u'],cell['v']
            if allowed is not None and uv not in allowed:
                continue
            q = project(h,UNIT+uv)
            if not (np.isfinite(q).all() and np.all(q >= 0) and np.all(q < ids.shape[::-1])):
                continue
            pixels = native.owner_counts(q,ids)
            dominant = max(pixels,key=pixels.get,default=0)
            if not dominant:
                continue
            iou, ratio = native.face_overlap(q,faces[dominant])
            if ratio is None:
                continue
            ratios.append(ratio)
            if 2*pixels[dominant] >= sum(pixels.values()) and iou >= .5:
                matches.add(dominant)
        scale = float(np.median(ratios)) if ratios else None
        category = 'no_evidence'
        if scale is not None:
            if scale >= 2:
                category = 'oversized'
            elif .75 <= scale <= 4/3:
                category = 'near_unit'
            else:
                category = 'other'
        (accepted if pred['accepted'] else rejected).update(matches)
        records[c['id']] = dict(predicate=pred, measured_native_cells=len(ratios), median_face_area_ratio=scale,
                                category=category, native_matches=len(matches))
    return cid, dict(charts=records, unique_native_faces=len(accepted|rejected),
                     unique_in_accepted=len(accepted),unique_only_in_rejected=len(rejected-accepted))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--native-audit', type=Path, required=True)
    parser.add_argument('--decisions', type=Path, help='Restrict to actual size decisions from an assembly run')
    parser.add_argument('--workers', type=int, default=3)
    args = parser.parse_args()
    # Use the same owner and polygon routines that verified the development case.
    if digest(args.native_audit) != '9049d65dae73ba30043ea096f42968dfa718f179442266f93e3daa6ddfbb0211':
        raise ValueError('Expected the lighting-round native audit from 20e3596')
    manifest = args.baseline/'fixtures.json'
    jobs = []
    for entry in read(manifest)['cases']:
        selected = None
        if args.decisions:
            decision = args.decisions/'original'/entry['id']/'size-evidence.json'
            if not decision.is_file() or not (selected := read(decision)):
                continue
        jobs.append((entry,args.baseline,args.out,selected))
    with ProcessPoolExecutor(args.workers) as pool:
        list(pool.map(predict,jobs))
        cases = dict(pool.map(score,[(*job,args.native_audit) for job in jobs]))
    counts = Counter()
    for row in cases.values():
        for c in row['charts'].values():
            counts[c['category'] + ('_accepted' if c['predicate']['accepted'] else '_rejected')] += 1
    save(args.out/'audit.json',dict(manifest_sha256=digest(manifest),source_predicate='437d390',
                                    audit_code_sha256=digest(args.native_audit),counts=counts,cases=cases))
