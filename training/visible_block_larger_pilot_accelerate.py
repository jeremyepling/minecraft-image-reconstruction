"""Complete only missing frozen larger-pilot source packets with disjoint front/back partitions."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from time import time

from benchmark.expanded_baseline import read,save,digest
from benchmark.visible_block_training_score import _prepare_source, SourceWallInputs
from runtime.mode import mark_image_only


def build_one(job):
    try:
        return _prepare_source(job)
    except FileExistsError:
        # A late predecessor can win an atomic rename. Accept only a fully verified canonical packet.
        source,expected,folder,*_=job
        if SourceWallInputs.load(source,folder).source_sha256!=expected:
            raise
        return "verified_after_concurrent_completion"


def run(data,workers):
    out=data/"pilot-larger-v1"
    train=out/"train"
    cases=read(train/"fixtures.json")["cases"]
    start=time()
    def marker(c):
        return train/"original"/c["id"]/"charts.json"
    completed=[c for c in cases if marker(c).is_file()]
    todo=[c for c in cases if not marker(c).is_file()]
    recent=sum(start-300<=marker(c).stat().st_mtime<=start for c in completed)
    half=(len(todo)+1)//2
    parts=(todo[:half],todo[half:])
    proof=dict(fixture_sha256=digest(train/"fixtures.json"),completed_at_start=len(completed),
        packet_rate_per_minute_previous_five=recent/5,started=start,previous_workers=4,workers=workers,
        partitions=[[c["id"] for c in part] for part in parts])
    if len(set(proof["partitions"][0])|set(proof["partitions"][1]))!=len(todo):
        raise ValueError("Shard assignment overlaps")
    save(out/"source-acceleration-plan.json",proof)
    pools=[ProcessPoolExecutor(workers//2,initializer=mark_image_only) for _ in parts]
    try:
        futures={}
        for pool,subset in zip(pools,parts):
            for case in subset:
                key=case["id"]
                canonical=train/"original"/key
                donors=[data/"pilot-source-v2/train/original"/key,data/"census/start/incumbent-census-v2/train/original"/key]
                job=(Path(case["variants"]["original"]["image"]),case["rgb_sha256"],canonical,*donors)
                futures[pool.submit(build_one,job)]=key
        states={}
        for future in as_completed(futures):
            key=futures[future]
            states[key]=future.result()
            print(key,states[key],flush=True)
    finally:
        for pool in pools:
            pool.shutdown(wait=True)
    duration=time()-start
    result=dict(proof,elapsed_seconds=duration,packet_rate_per_minute_after=60*len(todo)/duration,
        finished_states=states,verified_complete=sum(marker(c).is_file() for c in cases))
    save(out/"source-acceleration-result.json",result)
    if result["verified_complete"]!=576:
        raise ValueError("Larger source selection incomplete")


if __name__=="__main__":
    mark_image_only()
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data",type=Path,required=True)
    parser.add_argument("--workers",type=int,choices=(6,8),default=8)
    args=parser.parse_args()
    run(args.data,args.workers)
