"""Decode matched source-only grid registrations with the promoted integration assembly."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import partial
from pathlib import Path
import subprocess

import cv2
import numpy as np
from PIL import Image
import benchmark
from benchmark.expanded_baseline import digest, read, save


def replay(job, args):
    # Resolve the production assembler and its imports against the measured integration checkout.
    if str(args.integration/"benchmark") not in benchmark.__path__:
        benchmark.__path__ = [str(args.integration/"benchmark"), *benchmark.__path__]
        import engine
        engine.__path__ = [str(args.integration/"engine"), *engine.__path__]
    from benchmark.floating_expanded_run import score_export
    from benchmark.floating_selective_replay import assemble_arm
    from benchmark.expanded_scores import load_reference
    from benchmark.mask_blocks import decoded_pack
    cv2.setNumThreads(1)
    case,row,prior=job
    key=case["id"]
    root=args.out/key
    root.mkdir(exist_ok=True,parents=True)
    cohort=row["cohort"]
    packet_dir=args.bank/("guard-"+cohort)/"appearance/original"/key
    packet_path=packet_dir/"charts.json"
    assert digest(packet_path)==row["chart_sha256"]
    packet=read(packet_path)
    if cohort=="noon":
        base=args.bank.parent.parent/"front100-expanded-split-border-20261128"
    elif cohort in ("morning-full","afternoon-full"):
        base=args.bank.parent.parent/"front100-lighting-material-round"/(cohort.split("-")[0]+"-baseline")
    else:
        base=args.bank.parent/"baseline"/cohort
    planes_path=base/"original"/key/"source-handoff/surfaces.json"
    assert digest(planes_path)==packet["surfaces_sha256"]
    planes=read(planes_path)["planes"]
    source=Path(case["variants"]["original"]["image"])
    assert digest(source)==row["rgb_sha256"]==prior["source_sha256"]
    rgb=np.asarray(Image.open(source).convert("RGB"))
    reference=load_reference(case)
    actions={}
    for w in row["walls"]:
        for method,name in w["chosen"].items():
            actions.setdefault(method,{})[w["id"]]=next(o for o in w["options"] if o["name"]==name)
    results={}
    visited={}
    for method,choices in [("baseline",{}),*actions.items()]:
        identity=tuple(sorted((cid,o["name"]) for cid,o in choices.items()))
        if identity in visited:
            results[method]=dict(results[visited[identity]],identical_action=visited[identity])
            continue
        charts=[dict(c,H=choices[c["id"]]["H"]) if c["id"] in choices else c for c in packet["charts"]]
        dest=root/method
        if not dest.exists():
            assembly=assemble_arm(dict(packet,charts=charts),planes,rgb,{},2.5,dest,save_trace=True,
                                  appearance_join=True,coplanar_placement=True,projected_material=True,
                                  selected_orientation=True)
        else:
            assembly=read(dest/"assembly.json")
        pack=dest/"reconstruction.zip"
        s,coordinates=score_export(case,pack,assembly,reference=reference)
        if method=="baseline":
            assert all(prior[k]==s[k] for k in ("geometry","scores","translation","source_sha256"))
            atlas=args.bank.parent.parent/"floating-grid-depth-next-round/atlas"
            frozen=[packet_dir/"reconstruction.zip",
                    args.bank.parent.parent/"floating-appearance-grid-promotion/anchored-replay-integrity"/cohort/key/"reconstruction.zip",
                    *(atlas.glob("*/projected-consensus/"+key+"/reconstruction.zip")),
                    args.integration.parent/"minecraft-image-reconstruction-worktrees/floating-independent-depth-full-guard/runs/idguard-final/noon"/key/"coplanar-anchor-budget/reconstruction.zip"]
            archived=next(p for p in frozen if p.is_file() and digest(p)==prior["pack_sha256"])
            baseline=decoded_pack(pack)
            assert baseline==decoded_pack(archived)
            base_positions=coordinates
        added=coordinates.keys()-base_positions.keys()
        removed=base_positions.keys()-coordinates.keys()
        truth=reference.truth.keys()
        results[method]=dict(geometry=s["geometry"],scores=s["scores"],selected=assembly["selected"],
                            source=key,pack_sha256=digest(pack),same_decoded=baseline==decoded_pack(pack),
                            gained=len(added & truth),lost=len(removed & truth),
                            extras_added=len(added-truth),extras_removed=len(removed-truth))
        visited[identity]=method
    save(root/"receipt.json.gz",results)
    print(key, list(results),flush=True)
    return key,results


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("bank","offers","integration","seam","out","result"):
        p.add_argument(n,type=Path)
    p.add_argument("--workers",type=int,default=5)
    p.add_argument("--archive",type=Path,help="Matched all-cohort archive for secondary replay.")
    p.add_argument("--oracle",action="store_true",help="Decode each admissible one-wall replacement independently.")
    a=p.parse_args()
    a.integration=a.integration.resolve()
    tip=subprocess.check_output(["git","-C",str(a.integration),"rev-parse","HEAD"],text=True).strip()
    if tip!="d39193754bcb62aa05bc4efe0e47c7e6a14d487c":
        raise ValueError("Use a clean checkout of the measured integration revision")
    rows=read(a.offers)["rows"]
    prior={r["case"]:r["baseline"] for r in read(a.seam/"benchmark/reviews/floating-learned-block-seams/front-noon-phase-replay.json.gz")}
    if a.archive:
        archived={}
        for group in read(a.archive)["exports"].values():
            for frame in group["cases"]:
                for score in [frame["baseline"],*(v["score"] for v in frame["trials"].values())]:
                    archived[frame["id"],score["pack_sha256"]]=score
        for frame in read(a.integration/"benchmark/reviews/floating-projected-atlas-materials/verification.json.gz")["frozen"]:
            prior[frame["id"]]=archived[frame["id"],frame["pack_sha256"]]
        for frame in read(a.integration/"benchmark/reviews/floating-selected-wall-orientation/verification.json.gz")["ordinary_replays"]:
            prior[frame["id"]]=frame["score"]
    else:
        rows=[r for r in rows if r["cohort"]=="noon"]
    if a.oracle:
        rows=[dict(r,walls=[dict(w,chosen={w["id"]+"_"+o["name"]:o["name"] for o in w["options"][1:]})
                            for w in r["walls"] if r["split"]=="test" or w["brick_edges"]>=8])
              for r in rows if r["split"] in ("test","transfer")]
    cases={c["id"]:c for cohort in {r["cohort"] for r in rows}
           for c in read(a.bank/("guard-"+cohort)/"appearance/fixtures.json")["cases"]}
    jobs=[(cases[r["id"]],r,prior[r["id"]]) for r in rows if any(w["chosen"] for w in r["walls"])]
    jobs.sort(key=lambda j:j[1]["split"]!="test")
    with ProcessPoolExecutor(a.workers) as pool:
        results=dict(pool.map(partial(replay,args=a),jobs))
    from benchmark.typed_structures import pooled_scores
    summary={}
    if a.oracle:
        save(a.result,dict(results=results,integration=tip))
        return
    for group in sorted({r["cohort"] for r in rows}|{r["split"] for r in rows}):
        cohort=[r for r in rows if group in (r["cohort"],r["split"])]
        summary[group]={}
        for method in ("baseline","classical","native","scale","point","brick","brick_gradient"):
            changed={r["id"]:results[r["id"]][method] for r in cohort if method in results.get(r["id"],{})}
            scores=[changed.get(r["id"],prior[r["id"]]) for r in cohort]
            summary[group][method]=dict(tested=len(cohort),rerun=len(changed),changed=sum(not r["same_decoded"] for r in changed.values()),
                                        geometry=pooled_scores([s["geometry"] for s in scores]),
                                        scores=pooled_scores([s["scores"] for s in scores]),
                                        paired={k:sum(r[k] for r in changed.values()) for k in ("gained","lost","extras_added","extras_removed")})
    save(a.result,dict(summary=summary,results=results,integration=tip))
if __name__=="__main__":
    main()
