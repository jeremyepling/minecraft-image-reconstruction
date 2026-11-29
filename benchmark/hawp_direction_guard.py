"""Source-only guards for HAWP direction estimates on classical LSD abstentions."""
from itertools import permutations
import argparse
import gzip
import json
from pathlib import Path

import numpy as np


def optics(vps, size):
    # Default client FOV hypothesis, independent of recorded camera or any face.
    w,h = size
    focal = .5*h / np.tan(np.deg2rad(35))
    k = np.array([[focal,0,w/2],[0,focal,h/2],[0,0,1]])
    axes = np.linalg.solve(k,np.array(vps).T)
    axes /= np.linalg.norm(axes,axis=0)
    return float(np.max(np.degrees(np.arcsin(np.clip(abs(axes.T@axes-np.eye(3)),0,1)))))


def same_frame(first, second, size):
    # Require agreement about all three families across the image, under one permutation.
    sites = np.array([[x,y] for x in (.2,.5,.8) for y in (.2,.5,.8)]) * size
    def rays(w):
        v = np.asarray(w)
        d = v[None,:,:2] - sites[:,None] * v[None,:,2:]
        return d / np.maximum(1e-12,np.linalg.norm(d,axis=2,keepdims=True))
    a,b = rays(first),rays(second)
    return min(float(np.degrees(np.arccos(np.clip(abs((a*b[:,p]).sum(axis=2)),0,1))).max())
               for p in permutations(range(3)))


def main():
    from PIL import Image
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ("fixture","scores","control","out"):
        p.add_argument(arg,type=Path)
    args=p.parse_args()
    options = []
    for c in json.loads(args.fixture.read_text())["cases"]:
        key = c["id"]
        path = next(d/(key+".json") for d in (args.scores,args.control) if (d/(key+".json")).is_file())
        row = json.loads(path.read_text())
        with Image.open(c["variants"]["original"]["image"]) as image:
            size = np.array(image.size)
        vps = row["vp"]
        chosen = {}
        for k in ("hawp","hawp768"):
            for rule in ("unguarded","70fov","two_resolutions","native_agrees"):
                name = k+"_"+rule
                choice = "classical" if vps["classical"] else None
                if choice is None and vps[k]:
                    other = "hawp768" if k == "hawp" else "hawp"
                    if (rule == "unguarded" or (rule=="70fov" and optics(vps[k],size)<=3) or
                        (rule=="two_resolutions" and vps[other] and same_frame(vps[k],vps[other],size)<=2) or
                        (rule=="native_agrees" and vps["native"] and same_frame(vps[k],vps["native"],size)<=2)):
                        choice = k
                chosen[name] = choice
        # Load reference-derived angular errors after selection.
        with np.load(path.with_suffix(".npz")) as errors:
            quality={m:np.percentile(errors[m],[50,90]).tolist() if len(errors[m]) else None for m in vps}
        options.append(dict(id=key, selected=chosen, quality=quality))
    args.out.write_text(json.dumps(options,indent=2))


if __name__=="__main__":
    main()
