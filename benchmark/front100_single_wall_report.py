"""Read frozen exports and compare projected cell footprints to recorded first-hit faces."""
import argparse
from pathlib import Path

import cv2
import numpy as np

from benchmark.expanded_baseline import SOURCE, read, save, digest
from benchmark.front100_single_wall_replay import FRAMES, CONTROLS
from engine.geometry import UNIT, project


def footprint(chart, cell, owner, faces):
    uv = np.array([cell['u'], cell['v']])
    h = np.asarray(chart['H'])
    x,y = np.floor(project(h, uv+.5)).astype(int)
    if not (0 <= x < owner.shape[1] and 0 <= y < owner.shape[0]):
        return 0.
    face = faces.get(int(owner[y,x]))
    if face is None:
        return 0.
    quad = project(h, uv+UNIT).astype('f')
    ref = np.asarray(face['corners_px'], dtype='f')
    inter = cv2.intersectConvexConvex(quad, ref)[0]
    return max(0., float(inter/(cv2.contourArea(quad)+cv2.contourArea(ref)-inter)))


def report(out, arms):
    result = {}
    for entry in read(out/'selected/fixtures.json')['cases']:
        cid = entry['id']
        if cid not in FRAMES+CONTROLS or not (out/'predictions'/(cid+'.json')).exists():
            continue
        frame = Path(entry['frame'])
        with np.load(frame/'labels.npz') as data:
            owner = data['face_id']
        faces = {f['id']:f for f in read(frame/'labels.json')['faces']}
        prediction = read(out/'predictions'/(cid+'.json'))
        record = dict(source_sha256=entry['rgb_sha256'], native_proposals=prediction['native_proposals'],
                      partition=prediction['partition'], choices=prediction['choices'], arms={})
        for arm in arms:
            directory = out/arm/'original'/cid
            if not directory.is_dir():
                continue
            chart = next(c for c in read(directory/'charts.json')['charts'] if c['id']==prediction['active'])
            ious = [footprint(chart,c,owner,faces) for c in chart['cells']]
            s = read(directory/'case.json')['score']
            record['arms'][arm] = dict(geometry=s['geometry'], scores=s['scores'], cells=len(ious),
                face_iou_at_least_80=sum(v>=.8 for v in ious), median_iou=float(np.median(ious)),
                selected=read(directory/'assembly.json')['selected'], translation=s['translation'],
                pack_sha256=s['pack_sha256'], charts_sha256=digest(directory/'charts.json'))
        result[cid] = record
    return result


if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--products', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--arms', nargs='+', required=True)
    args=p.parse_args()
    save(args.output, report(args.products, args.arms))
