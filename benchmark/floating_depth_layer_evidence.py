"""Check whether frozen source depth separates misplaced and already-correct wall cells."""

import argparse
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.floating_depth_before_atlas import bands, signed_residual
from benchmark.floating_package_rechecks import native_mask
from benchmark.floating_v1_run import source_fields
from benchmark.floating_wall_grid_headroom import reference
from benchmark.front100_grid_match_provenance import audit_cells, audited_export
from benchmark.mobile_surface_evidence import parent


def pixels(item, mask, depth):
    quad = np.asarray(item['quad'])
    if not np.isfinite(quad).all():
        return None
    u, v = np.meshgrid(np.linspace(.25, .75, 5), np.linspace(.25, .75, 5))
    xy = (1-u)[..., None] * ((1-v)[..., None]*quad[0] + v[..., None]*quad[3]) + \
        u[..., None] * ((1-v)[..., None]*quad[1] + v[..., None]*quad[2])
    x, y = np.floor(xy).astype(int).transpose(2, 0, 1)
    ry, rx = mask.shape
    valid = (x>=0)&(x<rx)&(y>=0)&(y<ry)
    x, y = x[valid], y[valid]
    samples = depth[y, x][mask[y, x]]
    return float(np.median(samples)) if len(samples)>=10 else None


def separation(positive, negative, candidates):
    p, n = np.sort(positive), np.sort(negative)
    lower = np.searchsorted(n, p, side='left')
    upper = np.searchsorted(n, p, side='right')
    auc = float((lower + upper).mean() / (2 * len(n)))
    options = []
    for threshold in candidates:
        for high in (False, True):
            tp = int(sum(p>threshold) if high else sum(p<=threshold))
            fp = int(sum(n>threshold) if high else sum(n<=threshold))
            if tp:
                options.append(dict(tp=tp, fp=fp, threshold=float(threshold), high=high,
                                    f1=2*tp / (len(p)+tp+fp)))
    chosen = max(options, key=lambda a:a['f1'], default=None)
    return dict(positive=len(p), already_correct=len(n), positive_median=float(np.median(p)),
                negative_median=float(np.median(n)), higher_auc=auc, best=chosen)


def job(entry, baseline, prediction, case_audit, fields):
    marker = entry['id']
    ordinary = baseline/'original'/marker
    prediction = prediction/'original'/marker
    claims = [claim for claim in case_audit['claims']
              if claim['category']=='one-normal' and claim.get('one_to_one_missing', False)]
    if not claims:
        return dict(id=marker, reason='no certified short depth offset')
    key = max({claim['chart'] for claim in claims}, key=lambda k: sum(c['chart']==k for c in claims))
    target = {tuple(c['extra']) for c in claims if c['chart']==key}
    origin = Path(entry['variants']['original']['image'])
    if digest(origin) != entry['rgb_sha256']:
        raise ValueError(f'Source hash mismatch for {marker}')
    with Image.open(origin) as image:
        size = image.size
    _, depth, hashes = source_fields(None, entry, origin, size, cache=fields)
    planes = read(ordinary/'source-handoff/surfaces.json')['planes']
    plane = next((plane for plane in planes if plane['id']==parent(key)), None)
    if not plane or not plane.get('support'):
        return dict(id=marker, chart=key, reason='saved source chart has no retained parent mask')
    mask = native_mask(plane, size)
    residual = signed_residual(depth, mask)
    field_noise = max(1.e-6, .012 * abs(float(np.median(depth[mask]))))
    thresholds = bands(residual[mask], field_noise)
    score, _, registered = audited_export(prediction, entry)
    owners, faces, blocks, _, _ = reference(entry)
    relevant = {p: cell for p, cell in registered.items() if cell['chart']==key}
    projected = audit_cells(list(relevant.values()), owners, faces, blocks)[0]
    samples = {name: ([], []) for name in ('depth', 'detrended-depth')}
    for world, cell in relevant.items():
        witness = projected[tuple(cell['xyz'])]
        if world not in target and (witness['dominant_block'] != world or witness['face_iou'] < .50 or
                                     witness['dominant_pixels'] * 2 < witness['pixels']):
            continue
        for name, field in (('depth', depth), ('detrended-depth', residual)):
            value = pixels(cell, mask, field)
            if value is not None:
                samples[name][0 if world in target else 1].append(value)
    measures = {}
    for name, (positive, negative) in samples.items():
        if min(len(positive),len(negative)) < 2:
            measures[name] = dict(positive=len(positive), already_correct=len(negative), reason='no reliable within-chart control')
            continue
        scanned = np.unique(np.concatenate((positive,negative)))
        measured = separation(positive, negative, (scanned[:-1]+scanned[1:]) / 2)
        if name=='detrended-depth':
            measured['source_valleys'] = separation(positive, negative, thresholds)['best']
        measures[name] = measured
    return dict(id=marker, chart=key, field_sha256=hashes['depth'], claimed_depth_misses=len(target), measures=measures)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ('baseline', 'prediction', 'fixture', 'claims', 'out'):
        p.add_argument('--' + key, required=True, type=Path)
    field = p.add_mutually_exclusive_group()
    field.add_argument('--field-cache', type=Path)
    field.add_argument('--field-root', type=Path)
    p.add_argument('--grid', choices=('ordinary','appearance'), required=True)
    p.add_argument('--case', nargs='+', required=True)
    args = p.parse_args()
    fixtures = {c['id']: c for c in read(args.fixture)['cases']}
    evidence = read(args.claims)
    if evidence['fixture_sha256'] != digest(args.fixture):
        raise ValueError('Depth claims use a different frozen fixture')
    audits = {c['id']:c[args.grid] for c in evidence['cases']}
    cv2.setNumThreads(1)
    result = []
    for case in args.case:
        if args.field_cache:
            fields = args.field_cache/case
        else:
            fields = (args.field_root or args.baseline)/'original'/case/'fields'
        row = job(fixtures[case], args.baseline, args.prediction, audits[case], fields)
        result.append(row)
        print(case, row.get('measures',row.get('reason')), flush=True)
    save(args.out, dict(fixture_sha256=digest(args.fixture), grid=args.grid, cases=result))


if __name__=='__main__':
    main()
