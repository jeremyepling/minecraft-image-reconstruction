"""Evaluate classical and native DeepLSD scene directions and photographed wall rims."""
import argparse
import gzip
import json
from itertools import permutations
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from benchmark.floating_close_wall_depth import frame_planes, read, sha
from engine.cube_axes import fit_axes


def axes(lines, size):
    return fit_axes([{'p': a, 'q': b} for a,b in lines
                     if np.linalg.norm(a-b) >= .016*max(size)], size)


def errors(vps, quads):
    if len(vps) != 3 or len(quads) == 0:
        return []
    directions = np.asarray(vps)[None,:,:2] - np.asarray(vps)[None,:,2:] * quads[:,0,None,:]
    angles = []
    for j in (1,3):
        edge = quads[:,j]-quads[:,0]
        sine = np.abs(directions[:,:,0]*edge[:,None,1] - directions[:,:,1]*edge[:,None,0])
        sine /= np.maximum(1e-9, np.linalg.norm(directions, axis=2)*np.linalg.norm(edge,axis=1)[:,None])
        angles.append(np.rad2deg(np.arcsin(np.clip(sine, 0, 1))))
    pairs = np.array(list(permutations(range(3),2)))
    left, right = angles[0][:,pairs[:,0]], angles[1][:,pairs[:,1]]
    best = (left+right).argmin(axis=1)
    return np.maximum(left,right)[np.arange(len(quads)),best].tolist()


def rim_targets(faces, owners):
    # External sky-side or lateral silhouette only. Neighbour planes, enclosed
    # openings and internal gaps do not count as rims.
    foreground = owners != 0
    h,w = owners.shape
    xlo = np.where(foreground.any(1), foreground.argmax(1), w)
    xhi = np.where(foreground.any(1), w-1-foreground[:,::-1].argmax(1), -1)
    ylo = np.where(foreground.any(0), foreground.argmax(0), h)
    points, angles = [], []
    for face in faces:
        quad = np.asarray(face['corners_px'])
        for a,b in zip(quad,np.roll(quad,-1,axis=0)):
            edge = b-a
            length = np.linalg.norm(edge)
            if length < 8:
                continue
            normal = np.array([-edge[1],edge[0]]) / length
            samples = a + np.linspace(.18,.82,5)[:,None]*edge
            p, q = [(samples+s*normal).astype(int) for s in (-2.,2.)]
            inside = ((p[:,0]>=0)&(p[:,0]<w)&(p[:,1]>=0)&(p[:,1]<h)
                      &(q[:,0]>=0)&(q[:,0]<w)&(q[:,1]>=0)&(q[:,1]<h))
            if not inside.any():
                continue
            p, q = p[inside], q[inside]
            hits = np.zeros(len(p),bool)
            for mine,outer in [(p,q),(q,p)]:
                x,y = outer.T
                hits |= ((owners[mine[:,1],mine[:,0]] == face['id']) & (owners[y,x]==0)
                         & ((x<xlo[y]) | (x>xhi[y]) | (y<ylo[x])))
            if hits.any():
                angle = np.rad2deg(np.arctan2(edge[1],edge[0])) % 180
                points.extend(samples[inside][hits])
                angles.extend([angle]*hits.sum())
    return np.asarray(points).reshape(-1,2), np.asarray(angles)


def supported(lines, targets, angles):
    # Native continuous coordinates. Shortlist finite segments by tangent then
    # measure shortest distance to their endpoints or interior.
    if not len(targets):
        return 0
    start = lines[:,0].astype(float)
    delta = lines[:,1] - start
    length_sq = (delta*delta).sum(1)
    direction = np.rad2deg(np.arctan2(delta[:,1],delta[:,0]))%180
    score = 0
    for p,angle in zip(targets,angles):
        use = (abs((direction-angle+90)%180-90) <= 3.) & (length_sq >= 8.**2)
        if not use.any():
            continue
        r = p-start[use]
        d = delta[use]
        closest = np.clip((r*d).sum(1)/length_sq[use],0,1)
        distance_sq = ((r-closest[:,None]*d)**2).sum(1)
        score += int(distance_sq.min() <= 4.)
    return score


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ('fixture','segments','prior','out'):
        parser.add_argument(arg,type=Path)
    args = parser.parse_args()
    cv2.setNumThreads(1)
    receipt = read(args.segments/'manifest.json')
    cached = {r['id']:r for r in receipt['cases']}
    with gzip.open(args.prior,'rt') as f:
        previous = {r['id']:r for r in json.load(f)['cases'] if r['group']=='front-100-noon'}
    rows = []
    for case in read(args.fixture)['cases']:
        key = case['id']
        if key not in cached:
            continue
        source = Path(case['variants']['original']['image'])
        row = cached[key]
        blob = args.segments / (key+'.npz')
        if sha(source) != row['source_sha256'] or sha(blob) != row['sha256']:
            raise ValueError(key)
        with Image.open(source) as im:
            gray = cv2.cvtColor(np.asarray(im.convert('RGB')),cv2.COLOR_RGB2GRAY)
        classical = cv2.createLineSegmentDetector(cv2.LSD_REFINE_STD).detect(gray)[0].reshape(-1,2,2)
        with np.load(blob) as data:
            native = data['xy']
        labels, owners, _, _, _ = frame_planes(case)
        blocks = {b['id']: b for b in labels['blocks']}
        walls = [f for f in labels['faces'] if f['normal_world'][1]==0 and
                 blocks[f['block']].get('geometry_kind','full_cube')=='full_cube']
        quads = np.array([f['corners_px'] for f in walls])
        eligible = quads[np.linalg.norm(quads[:,1]-quads[:,0],axis=1)>=8]
        points, angle = rim_targets(walls, owners)
        measurements = {}
        for name, lines in [('classical',classical),('native',native)]:
            vps = axes(lines,gray.shape[::-1])
            result = errors(vps,eligible)
            measurements[name] = dict(segments=len(lines), vps=np.asarray(vps).tolist(), errors=result,
                                      rim_hits=supported(lines,points,angle))
        classical_errors = measurements['classical']['errors']
        if not np.allclose(sorted(previous[key]['axes']['LSD']), sorted(classical_errors), atol=1e-4):
            raise ValueError('Classical axis replay disagrees with frozen comparator '+key)
        rows.append(dict(id=key, family=case['family'], split=case['split'], eligible=len(eligible),
                         rim_targets=len(points), measurements=measurements, source_sha256=row['source_sha256'],
                         field_sha256=row['field_sha256'], segment_sha256=row['sha256'], evaluator_sha256=case['reference_sha256']))
        print(key, len(classical_errors), len(measurements['native']['errors']), len(points), flush=True)
    with gzip.open(args.out,'wt') as f:
        json.dump(dict(revision='2dfdc52', fixture_sha256=sha(args.fixture), comparator_sha256=sha(args.prior),
                       extraction=receipt, cases=rows), f,separators=(',',':'))


if __name__ == '__main__':
    main()
