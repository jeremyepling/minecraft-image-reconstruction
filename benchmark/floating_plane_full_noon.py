"""Source-only follow-up on all noon families with the frozen DA3 local-plane adoption rule."""
from concurrent.futures import ProcessPoolExecutor,as_completed
import argparse
import numpy as np
import cv2
from benchmark.floating_plane_split_proposals import OUT,BANK,predict,da3,read,save,digest
from benchmark.floating_plane_local_fit import fit_planes
from benchmark.floating_plane_split_export import run
from benchmark.floating_plane_source_choice import choose

def worker(entry):
    cv2.setNumThreads(1)
    out=OUT/entry['id']
    if not (out/'source.json').exists():
        predict('noon',entry)
    src=read(out/'source.json')
    if src['chart_id'] and not (out/'local.npz').exists():
        with np.load(out/'da3.npz') as data:
            mask=data['labels']>0
        result,fits=fit_planes(da3(entry)[0],mask)
        np.savez_compressed(out/'local.npz',labels=result)
        save(out/'local.json',dict(source_sha256=entry['rgb_sha256'],mask_sha256=digest(out/'local.npz'),fits=fits))
    for name in ('baseline','local-refit'):
        run(('noon',entry,name))
    return entry['id'],choose(entry,('local-refit',),'source-choice-local.json')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--workers',type=int,default=6)
    cfg=parser.parse_args()
    entries=read(BANK/'guard-noon/appearance/fixtures.json')['cases']
    # Interleave the original ordering to cover all families early.
    entries.sort(key=lambda e:int(e['id'].split('-')[1])*37%101)
    with ProcessPoolExecutor(cfg.workers) as pool:
        jobs=[pool.submit(worker,e) for e in entries]
        for job in as_completed(jobs):
            print(*job.result(),flush=True)
