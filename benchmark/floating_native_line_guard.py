"""Independently corroborate native vanishing points using ordinary screenshot lines."""
import argparse
import gzip
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from benchmark.floating_close_wall_depth import read, sha


def evidence(segments, vps, size):
    delta = segments[:,1]-segments[:,0]
    length = np.linalg.norm(delta,axis=1)
    keep = length >= .016*max(size)
    delta, length, mid = delta[keep], length[keep], segments[keep].mean(1)
    rays = vps[None,:,:2] - mid[:,None,:]*vps[None,:,2:]
    cross = abs(rays[:,:,0]*delta[:,None,1] - rays[:,:,1]*delta[:,None,0])
    angles = np.rad2deg(np.arcsin(np.clip(cross/np.maximum(1e-10,length[:,None]*np.linalg.norm(rays,axis=2)),0,1)))
    order = np.argsort(angles,axis=1)
    col = np.arange(len(order))
    first, second = angles[col,order[:,0]], angles[col,order[:,1]]
    stats = []
    for i in range(3):
        good = (order[:,0]==i) & (first<=1.) & (second>=3.)
        bins = np.clip((mid[good]/np.asarray(size)*3).astype(int),0,2)
        stats.append(dict(lines=int(good.sum()), tiles=len(set(map(tuple,bins))),
                          total_length=float(length[good].sum()/max(size))))
    return stats


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ('fixture','line','out'):
        parser.add_argument(arg,type=Path)
    args = parser.parse_args()
    cv2.setNumThreads(1)
    with gzip.open(args.line,'rt') as f:
        line = {c['id']:c for c in json.load(f)['cases']}
    out = []
    for c in read(args.fixture)['cases']:
        record = line.get(c['id'])
        if not record:
            continue
        src = Path(c['variants']['original']['image'])
        if sha(src)!=record['source_sha256']:
            raise ValueError(src)
        with Image.open(src) as im:
            gray = cv2.cvtColor(np.asarray(im.convert('RGB')),cv2.COLOR_RGB2GRAY)
        segs = cv2.createLineSegmentDetector(cv2.LSD_REFINE_STD).detect(gray)[0].reshape(-1,2,2)
        for name,method in record['measurements'].items():
            if not method['vps']:
                continue
            witnesses=evidence(segs,np.array(method['vps']),gray.shape[::-1])
            passed = all(w['lines']>=4 and w['tiles']>=3 and w['total_length']>=.2 for w in witnesses)
            out.append(dict(id=c['id'],method=name,witnesses=witnesses,passed=passed))
    args.out.write_text(json.dumps(dict(line_sha256=sha(args.line),rows=out),indent=2))


if __name__=='__main__':
    main()
