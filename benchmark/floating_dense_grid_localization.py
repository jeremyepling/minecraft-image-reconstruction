"""Score dense-map line readings on the exact nine-phase physical seams used by the strip models."""
import argparse
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np
import torch

from benchmark.expanded_baseline import save
from benchmark.floating_dense_grid_data import fixtures, sha
from benchmark.floating_dense_grid_reader import GridReader
from benchmark.floating_dense_grid_replay import native_fields
from benchmark.floating_learned_seams import SIZE, SeamNet, frame_pairs, gradient, predicted
from benchmark.floating_seam_localization import PHASES, localization, summarize


def line_scores(field, lines):
    # Interpolate between projected endpoints. These developed wall planes have no
    # curvature, and phase ranking compares the exact same supported line segments.
    a, b = lines[:,:,0], lines[:,:,1]
    t = np.linspace(0, 1, 24).astype(np.float32)
    xy = a[:,:,None,:]*(1-t[None,None,:,None]) + b[:,:,None,:]*t[None,None,:,None] - .5
    # Read the relevant direction head in the original screenshot.
    direction = (abs((b-a)[...,1]) > abs((b-a)[...,0])).astype(int)
    scores = np.empty(xy.shape[:-1],np.float32)
    for head in range(2):
        use = direction == head
        if use.any():
            pts = xy[use]
            scores[use] = cv2.remap(field[...,head],pts[...,0],pts[...,1],cv2.INTER_LINEAR)
    return scores.mean(2)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bank",type=Path)
    p.add_argument("out",type=Path)
    a = p.parse_args()
    cv2.setNumThreads(1)
    model = GridReader().cuda()
    model.load_state_dict(torch.load(a.out/"dense-grid.pt",weights_only=True))
    model.eval()
    previous = SeamNet().cuda()
    hard = Path(__file__).parent / "reviews/floating-learned-block-seams/seam-net-hard.pt"
    previous.load_state_dict(torch.load(hard,weights_only=True))
    previous.eval()
    totals = defaultdict(lambda:defaultdict(list))
    records = []
    for cohort, split, case, _ in fixtures(a.bank):
        if split == "train":
            continue
        lines = []
        patches, groups = frame_pairs(case,64,phases=PHASES,scan=True,native_lines=lines)
        if not len(lines):
            continue
        lines = np.asarray(lines)
        rgb = cv2.cvtColor(cv2.imread(case["variants"]["original"]["image"]),cv2.COLOR_BGR2RGB)
        field, _ = native_fields(model,rgb)
        dense = line_scores(field,lines)
        flat = patches.reshape(-1,SIZE,SIZE,3)
        for name, values in (("dense",dense), ("hard_strip",predicted(previous,flat,"cuda").reshape(dense.shape)),
                             ("gradient",gradient(flat).reshape(dense.shape))):
            score = localization(values)
            records.append(dict(id=case["id"],cohort=cohort,family=case["family"],method=name,**summarize([score])))
            for key, mask in [(split,np.ones(len(groups), bool)),(split+"/"+cohort,np.ones(len(groups),bool)),
                              *[(split+"/"+g, groups == g) for g in np.unique(groups)]]:
                totals[key][name].append({k:v[mask] for k,v in score.items()})
    metrics = {key:{m:summarize(scores) for m,scores in methods.items()} for key,methods in totals.items()}
    save(a.out/"localization.json.gz",dict(hard_strip_sha256=sha(hard),dense_sha256=sha(a.out/"dense-grid.pt"),
                                           phases=PHASES.tolist(),metrics=metrics,records=records))
    for key in ("validation","test","transfer"):
        print(key,metrics[key],flush=True)


if __name__ == "__main__":
    main()
