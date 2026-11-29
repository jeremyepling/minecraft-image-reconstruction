"""Localize an internal seam among nine offsets with the direction and pitch supplied."""
import argparse
import json
import time
from collections import defaultdict
from pathlib import Path

import numpy as np
import torch

from benchmark.floating_learned_seams import (
    SEED, SIZE, SeamNet, cases, digest, fit, frame_pairs, gradient, predicted, write_json)

PHASES = np.arange(-4, 5, dtype=np.float32) / 8
ORIGIN = len(PHASES)//2


def samples(bank, out):
    cache = out/"nine-phase-strips"
    cache.mkdir(exist_ok=True,parents=True)
    all_rows=defaultdict(list)
    for cohort, split, case, _ in cases(bank):
        key=case["id"]
        file=cache/f"{key}.npz"
        if not file.is_file():
            strip, group=frame_pairs(case,64,phases=PHASES,scan=True)
            np.savez_compressed(file,patch=strip,group=group,
                                rgb=case["rgb_sha256"],labels=case["reference_sha256"]["labels.npz"])
        with np.load(file) as z:
            assert str(z["rgb"])==case["rgb_sha256"] and str(z["labels"])==case["reference_sha256"]["labels.npz"]
            all_rows[split].append((case,cohort,z["patch"],z["group"]))
    return all_rows


def hard_training(data, device):
    pairs=[]
    rng=np.random.default_rng(SEED)
    for case, cohort, patches, group in data["train"]:
        scores=gradient(patches.reshape(-1,SIZE,SIZE,3)).reshape(-1,len(PHASES))
        scores[:,ORIGIN]=-np.inf
        low=np.arange(len(patches))
        hard=patches[low,scores.argmax(1)]
        random=patches[low,rng.choice(np.delete(np.arange(len(PHASES)),ORIGIN),len(low))]
        for neg in (hard,random):
            pairs.append(np.stack([patches[:,ORIGIN],neg],axis=1))
    return fit([(None,None,None,p,None) for p in pairs],device,20)


def localization(scores):
    best=scores==scores.max(axis=1,keepdims=True)
    weights=best/best.sum(axis=1,keepdims=True)
    err=(weights*abs(PHASES)).sum(axis=1)
    return dict(exact=weights[:,ORIGIN],within_eighth=weights[:,ORIGIN-1:ORIGIN+2].sum(axis=1),
                absolute_error=err)


def summarize(rows):
    return {k:float(np.mean(np.concatenate([r[k] for r in rows]))) for k in rows[0]} | {
        "seams":sum(len(r["exact"]) for r in rows)}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bank",type=Path)
    parser.add_argument("out",type=Path)
    a=parser.parse_args()
    torch.manual_seed(SEED)
    torch.use_deterministic_algorithms(True)
    torch.set_num_threads(2)
    device="cuda" if torch.cuda.is_available() else "cpu"
    all_rows=samples(a.bank,a.out)
    base=SeamNet().to(device)
    base.load_state_dict(torch.load(a.out/"seam-net.pt",weights_only=True,map_location=device))
    base.eval()
    tick=time.perf_counter()
    hard=hard_training(all_rows,device)
    train_seconds=time.perf_counter()-tick
    model_path=a.out/"seam-net-hard.pt"
    torch.save(hard.state_dict(),model_path)
    metrics=defaultdict(lambda:defaultdict(list))
    per_frame=[]
    for split in ["validation","test","transfer"]:
        for case,cohort,patches,groups in all_rows[split]:
            if not len(patches):
                continue
            flat=patches.reshape(-1,SIZE,SIZE,3)
            for method, score in [("gradient",gradient(flat)),("half_block_model",predicted(base,flat,device)),
                                  ("hard_negative_model",predicted(hard,flat,device))]:
                values=localization(score.reshape(-1,len(PHASES)))
                per_frame.append(dict(case=case["id"],layout=case["layout"], family=case["family"],
                                      split=split,cohort=cohort,method=method,**summarize([values])))
                for label,mask in [(split,np.ones(len(groups),bool)), (split+"/"+case["family"],np.ones(len(groups),bool)),
                                   *[(split+"/"+g,groups==g) for g in np.unique(groups)]]:
                    metrics[label][method].append({k:v[mask] for k,v in values.items()})
    result={g:{m:summarize(v) for m,v in methods.items()} for g,methods in metrics.items()}
    write_json(a.out/"localization.json",dict(phase_offsets=PHASES.tolist(), train_seconds=train_seconds,
              train_seams=sum(len(r[2]) for r in all_rows["train"]),model_sha256=digest(model_path),
              metrics=result,frames=per_frame))
    print({k:result[k] for k in ("validation","test","transfer","transfer/brick")},flush=True)


if __name__=="__main__":
    main()
