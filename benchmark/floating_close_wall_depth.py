"""Paired depth diagnostic on measured, visible, same-facing wall regions.

Registered masks, camera, and other observed planes supply diagnostic anchors.
The two planes under test are excluded from every scale/shift calibration.
"""
import argparse
import gzip
import hashlib
import json
from itertools import combinations
from pathlib import Path

import cv2
import numpy as np


def read(path):
    return json.loads(path.read_text())


def sha(path):
    with path.open('rb') as file:
        return hashlib.file_digest(file, 'sha256').hexdigest()


def frame_planes(case):
    frame = Path(case['frame'])
    for name, fingerprint in case['reference_sha256'].items():
        if sha(frame / name) != fingerprint:
            raise ValueError(frame / name)
    labels = read(frame / 'labels.json')
    with np.load(frame/'labels.npz') as f:
        owners, z = f['face_id'], f['depth_z']
    blocks = {b['id']: b for b in labels['blocks']}
    index = np.zeros(len(labels['faces']) + 1, np.int32)
    keys = {}
    for face in labels['faces']:
        if blocks[face['block']].get('geometry_kind', 'full_cube') != 'full_cube':
            continue
        n = tuple(face['normal_world'])
        axis = next(i for i in range(3) if n[i])
        coord = face['corners_world'][0][axis]
        key = (axis, n[axis], coord)
        index[face['id']] = keys.setdefault(key, len(keys)+1)
    return labels, owners, z, index[owners], keys


def samples(labels, z, plane_map, keys, fields, normal):
    camera = labels['camera']
    rotation = np.asarray(camera['world_to_camera_rotation'])
    rays = np.linalg.inv(camera['K']).T @ rotation
    eye = np.asarray(camera['eye_world'])
    output = []
    for (axis, facing, coord), idx in keys.items():
        mask = (plane_map == idx).astype(np.uint8)
        if mask.sum() < 1000:
            continue
        interior = cv2.erode(mask, np.ones((9,9), np.uint8))
        indices = np.flatnonzero(mask)
        ids = indices[np.linspace(0, len(indices)-1, min(1024, len(indices)), dtype=int)]
        y, x = np.unravel_index(ids, z.shape)
        uv = np.column_stack((x+.5, y+.5, np.ones_like(x)))
        ray_axis = uv @ rays[:, axis]
        truth = z[y, x]
        residual = np.abs(eye[axis] + ray_axis*truth - coord)
        if np.max(residual) > .01:
            raise ValueError('Invalid camera-to-plane registration')
        eroded = interior[y, x].astype(bool)
        measured = normal[y,x]
        direction = np.median(measured[eroded if eroded.any() else np.ones_like(eroded)], axis=0)
        dot = (measured @ direction) / np.maximum(1e-10, np.linalg.norm(measured, axis=1)*np.linalg.norm(direction))
        output.append(dict(axis=axis, facing=facing, coord=coord, pixels=int(len(indices)),
                           inverse=1./truth, ray=ray_axis, values={k:v[y,x] for k,v in fields.items()},
                           keep={'all': np.ones_like(eroded), 'interior': eroded,
                                 'interior_normal': eroded & (dot >= np.cos(np.deg2rad(15))) }))
    return output


def calibrate(others, model):
    if len(others) < 2:
        return None
    predicted = np.concatenate([p['values'][model][::4] for p in others])
    target = np.concatenate([p['inverse'][::4] for p in others])
    x = np.column_stack((predicted, np.ones(len(predicted))))
    # Equal per-plane sample budget. Huber iteration limits isolated bad anchors.
    w = np.ones(len(x))
    for _ in range(3):
        a, b = np.linalg.lstsq(x*w[:,None], target*w, rcond=None)[0]
        residual = np.abs(a*predicted+b-target)
        w = np.sqrt(np.minimum(1., max(1e-7, 2*np.median(residual))/np.maximum(1e-12,residual)))
    if a <= 0:
        return None
    return a, b


def wall_estimate(plane, model, calibration, mode):
    values = plane['values'][model]
    inverse = calibration[0]*values+calibration[1]
    allowed = plane['keep'][mode]
    keep = allowed & (inverse>0)
    if keep.sum() < 32 or keep.sum() < .9*allowed.sum():
        return None
    return float(np.median(plane['ray'][keep]/inverse[keep]))


def compare(planes):
    rows = []
    for (i,a),(j,b) in combinations(enumerate(planes), 2):
        if a['axis'] == 1 or (a['axis'],a['facing']) != (b['axis'],b['facing']):
            continue
        truth = float(b['coord']-a['coord'])
        anchors = [p for k,p in enumerate(planes) if k not in (i,j)]
        item = dict(axis=a['axis'], facing=a['facing'], planes=[a['coord'],b['coord']],
                    pixels=[a['pixels'],b['pixels']], target=truth, anchor_planes=len(anchors), predictions={})
        for model in ('v2','da3','oracle'):
            calibrated = calibrate(anchors, model)
            for mode in ('all','interior','interior_normal'):
                pred = None
                if calibrated is not None:
                    left = wall_estimate(a, model, calibrated, mode)
                    right = wall_estimate(b, model, calibrated, mode)
                    if left is not None and right is not None:
                        pred = right-left
                item['predictions'][model+'_'+mode] = pred
        rows.append(item)
    return rows


def field_dirs(runs, case_id, layouts):
    if case_id.endswith('-noon'):
        return runs / 'front100-main-loop-20261128/baseline/original' / case_id / 'fields'
    for light in ('afternoon', 'morning'):
        if case_id.endswith(light):
            return runs / 'front100-lighting-material-round' / (light+'-baseline') / 'original' / case_id / 'fields'
    return layouts / case_id


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ('runs','models','fresh','layout_fields','out'):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    frozen_path = args.runs / 'floating-boundary-depth-round/baseline/frozen.json'
    frozen = read(frozen_path)
    dirs = [args.models/'depth-anything-3-mono-large'/k for k in
            ('front100-pilot-noon','front100-contraction-transfer-noon')] + [args.fresh]
    fields = {r['id']: (d, r) for d in dirs for r in read(d/'manifest.json')['cases']}
    cv2.setNumThreads(1)
    rows = []
    for group in frozen['cohorts']:
        path = args.runs/'floating-grid-headroom-round/grid-bank'/('guard-'+group)/'appearance/fixtures.json'
        if sha(path) != frozen['cohorts'][group]['fixtures_sha256']:
            raise ValueError(path)
        for case in read(path)['cases']:
            key = case['id']
            if group != 'noon' and key not in frozen['debug'].get(group, []) + frozen['transfer'].get(group, []):
                continue
            if key not in fields:
                continue
            directory, meta = fields[key]
            source = Path(case['variants']['original']['image'])
            v2 = field_dirs(args.runs, key, args.layout_fields)
            rec = read(v2/'receipt.json')
            source_sha = sha(source)
            if source_sha != meta['source_sha256'] or source_sha != case['rgb_sha256'] or source_sha != rec.get('source_sha256',rec.get('image_sha256')):
                raise ValueError('Source provenance '+key)
            labels, owners, z, plane_map, keys = frame_planes(case)
            arrays = {}
            for name, blob, check in [('v2',v2/'depth.npz',rec['fields_sha256']['depth']),
                                      ('normal',v2/'normal.npz',rec['fields_sha256']['normal']),
                                      ('da3',directory/(key+'.npz'),meta['sha256'])]:
                if sha(blob) != check:
                    raise ValueError(blob)
                with np.load(blob) as data:
                    arrays[name] = cv2.resize(data['value'].astype(np.float32), z.shape[::-1])
            normal = arrays.pop('normal')
            arrays['oracle'] = 1./z
            planes = samples(labels, z, plane_map, keys, arrays, normal)
            pairs = compare(planes)
            rows.append(dict(id=key, family=case['family'], split=case['split'], group=group,
                input_set=directory.name, rgb_sha256=source_sha, evaluator_sha256=case['reference_sha256'],
                da3_sha256=meta['sha256'], baseline_fields_sha256=rec['fields_sha256'], pairs=pairs))
            print(group, key, len(pairs), flush=True)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(args.out, 'wt', encoding='utf8') as f:
        json.dump(dict(revision='2dfdc52', frozen_sha256=sha(frozen_path), cases=rows), f, separators=(',',':'))


if __name__ == '__main__':
    main()
