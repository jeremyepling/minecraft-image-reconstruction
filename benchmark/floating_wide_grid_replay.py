"""Decode source-only wide-reader offers, with a paired footprint and join guard."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import time

import numpy as np
from benchmark.expanded_baseline import read, save
from benchmark.floating_dense_grid_data import fixtures, sha
from benchmark.floating_dense_grid_replay import current_rebuild
from benchmark.floating_dense_grid_summary import summarize
from benchmark.floating_seam_options import handoff
from benchmark.floating_wide_grid_options import choose


def proposals(bank, out, mode, selected):
    table=read(out/"source.json.gz")
    config=read(out/"options.json")
    records={}
    for r in table["records"]:
        records.setdefault(r["case"],[]).append(r)
    rows=[]
    for cohort,split,case in selected:
        key=case["id"]
        folder=bank/("guard-"+cohort)/"appearance/original"/key
        route=folder/"charts.json"
        packet=read(route)
        assert sha(route)==read(folder/"case.json")["charts_sha256"]
        source=handoff(bank,cohort,key)
        assert sha(source)==packet["surfaces_sha256"] and case["rgb_sha256"]==packet["source_sha256"]
        charts={c["id"]:c for c in packet["charts"]}
        offered_file=bank/cohort/"original"/key/"prediction-options.json"
        offers=read(offered_file)["planes"]
        actions=[]
        for r in records.get(key,[]):
            assert r["offers_sha256"]==sha(offered_file) and r["source_sha256"]==case["rgb_sha256"]
            cid=r["plane"]
            if cid not in charts or charts[cid]["method"] not in ("independent-texture-fold","local-texture-anchors"):
                continue
            options={o["name"]:o for o in offers[cid]["options"]}
            base=r["base"]
            H=np.asarray(options[base]["H"])
            actual=np.asarray(charts[cid]["H"])
            if not np.allclose(H/H[2,2],actual/actual[2,2],rtol=1e-6,atol=1e-5):
                continue
            chosen=choose(r,config["field" if mode=="field" else "tuned"]) if mode in ("field","offered") else base
            if mode=="direct" and r["generated"]["loss"]+.15<r["options"][base]["loss"]:
                choice=dict(name="generated",H=r["generated"]["H"])
            else:
                choice=dict(name=chosen,H=options[chosen]["H"]) if chosen!=base else [0,0]
            actions.append(dict(chart=cid,shifts=dict(network=choice,gradient=choice)))
        rows.append(dict(case=key,cohort=cohort,split=split,family=case["family"],actions=actions,
                         chart_sha256=sha(route),source_sha256=case["rgb_sha256"],handoff=str(source),
                         handoff_sha256=sha(source),model=table["model"],footprint_guard=["gradient"]))
    return rows


def cached_rebuild(job):
    bank,out,row,case,baseline=job
    receipt=out/"cases"/(case["id"]+".json.gz")
    if receipt.is_file():
        return read(receipt)
    result=current_rebuild(job)
    save(receipt,result)
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("bank",type=Path)
    p.add_argument("out",type=Path)
    p.add_argument("mode",choices=["offered","field","direct","curriculum"])
    p.add_argument("--curriculum-options",type=Path)
    p.add_argument("--neighbors",action="store_true",help="Use selected charts, relative origins and orientation as the guard.")
    p.add_argument("--workers",type=int,default=4)
    p.add_argument("--cases",nargs="+")
    a=p.parse_args()
    selected=[(g,s,c) for g,s,c,_ in fixtures(a.bank) if s!="train" and (not a.cases or c["id"] in a.cases)]
    if a.mode == "curriculum":
        from benchmark.floating_dense_grid_replay import offer_proposals
        if not a.curriculum_options:
            p.error("curriculum replay requires the native fine-tune's source option cache")
        rows=offer_proposals(a.bank,selected,a.curriculum_options,pure=True)
        for row in rows:
            row["footprint_guard"]=["gradient"]
            for action in row["actions"]:
                action["shifts"]["gradient"]=action["shifts"]["network"]
    else:
        rows=proposals(a.bank,a.out,a.mode,selected)
    if a.neighbors:
        for row in rows:
            row["neighbor_guard"]=row.pop("footprint_guard")
    out=a.out/(a.mode+"-neighbors" if a.neighbors else a.mode)
    out.mkdir(exist_ok=True)
    save(out/"choices.json.gz",rows)
    # Frozen baseline only enters here, after screenshot-only inference is complete.
    prior=read(Path(__file__).parent/"reviews/floating-dense-grid-reader/heldout-pure.json.gz")["cases"]
    baselines={r["case"]:r["baseline"] for r in prior}
    jobs=[(a.bank,out,r,c,baselines[c["id"]]) for r,(_,_,c) in zip(rows,selected)]
    jobs.sort(key=lambda job:job[2]["case"]!="test-twinspire1-earth-low-left")
    changed=sum(any(any(action["shifts"]["network"]) for action in j[2]["actions"]) for j in jobs)
    print(a.mode, "queued", len(jobs),"views,",changed,"with proposals",flush=True)
    start=time.perf_counter()
    with ProcessPoolExecutor(a.workers) as pool:
        scored=list(pool.map(cached_rebuild,jobs))
    save(out/"decoded.json.gz",scored)
    summary=summarize(scored)
    save(out/"summary.json.gz",summary)
    print("completed",a.mode,time.perf_counter()-start,flush=True)
    for cohort in ("validation","test","transfer"):
        if cohort in summary:
            print(cohort,{k:v["geometry"]["strict"] for k,v in summary[cohort]["arms"].items()},flush=True)


if __name__=="__main__":
    main()
