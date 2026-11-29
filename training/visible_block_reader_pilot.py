"""Bounded development diagnostics for the whole-wall reader. All data paths are explicit."""
import argparse
from collections import Counter, defaultdict
from pathlib import Path
from time import perf_counter

import cv2
import numpy as np
import torch
from torch.nn import functional as F

from training.visible_block_reader import WallReader, configuration, decode
from training.visible_block_reader_data import MAX_DIM, SEED, read, sha, write
from training.visible_block_reader_pilot_data import prepare
from training.visible_block_pilot_features import tensor_inputs


def pilot_sources():
    root = Path(__file__).parent
    return {name:sha(root/name) for name in ("visible_block_reader_pilot.py", "visible_block_reader_pilot_data.py",
            "visible_block_pilot_features.py", "visible_block_reader.py","visible_block_reader_data.py")}


def load_batch(index, selected):
    arrays = defaultdict(list)
    for row in selected:
        filename = index.parent/row["file"]
        if sha(filename) != row["sample_sha256"]:
            raise ValueError(f"Sample fingerprint differs: {filename}")
        with np.load(filename,allow_pickle=False) as sample:
            for k in ("image","dims","quad","support","valid","span"):
                arrays[k].append(sample[k])
    return {k:torch.from_numpy(np.stack(v)).to("cuda") for k,v in arrays.items()}


class StreamedWalls:
    """Bound VRAM regardless of how many source walls are admitted to a later fit."""
    def __init__(self,index,rows):
        self.index=index
        self.rows=rows

    def batch(self,indices):
        return load_batch(self.index,[self.rows[i] for i in indices.tolist()])


def load_examples(index, selected):
    return load_batch(index,selected) if len(selected)<=2048 else StreamedWalls(index,selected)


def choose_tiny(rows, count):
    # Round-robin through categories, families and conditions, prioritizing each distinct frame.
    pools = defaultdict(list)
    for r in rows:
        if r["valid"] and r["split"] == "train":
            pools[r["category"],r["family"],r["condition"]].append(r)
    rng = np.random.default_rng(SEED)
    for values in pools.values():
        rng.shuffle(values)
    chosen, ids = [], set()
    round_keys = []
    by_category = {category:sorted([key for key in pools if key[0]==category],key=str)
                   for category in ("neither","one","both")}
    for i in range(max(map(len,by_category.values()), default=0)):
        round_keys.extend(keys[i] for keys in by_category.values() if i<len(keys))
    while len(chosen) < count and any(pools.values()):
        for key in round_keys:
            if pools[key]:
                i = next((i for i,r in enumerate(pools[key]) if r["id"] not in ids),0)
                row = pools[key].pop(i)
                chosen.append(row)
                ids.add(row["id"])
                if len(chosen) == count:
                    break
    if len(chosen) < 16:
        raise ValueError(f"Tiny overfit needs at least 16 valid observed targets, got {len(chosen)}")
    return chosen


def pair_rank(logdims, dims):
    # Nearest pair agrees with the deployed rounded counts. Relative residuals allow
    # another count on a wide axis to compete fairly with a count on a narrow axis.
    counts = torch.arange(1,MAX_DIM+1,device=dims.device)
    estimate = logdims.clamp(0,np.log(MAX_DIM)).exp()[:,:,None]
    err = ((estimate-counts[None,None,:])/estimate)**2
    distance = (err[:,0,:,None]+err[:,1,None,:]).flatten(1)
    desired = (dims[:,0].long()-1)*MAX_DIM+dims[:,1].long()-1
    near = distance.gather(1,desired[:,None])
    return 1+(distance < near-1e-7).sum(1), (distance-near).abs().le(1e-7).sum(1)


def dimension_candidates(logdims, limit=5):
    """Return distinct pairs closest to continuous count estimates, preserving cutoff ties."""
    estimate=np.exp(np.clip(np.asarray(logdims,dtype=float),0,np.log(MAX_DIM)))
    pairs=np.indices((MAX_DIM,MAX_DIM)).reshape(2,-1).T+1
    errors=np.sum(((pairs-estimate)/estimate)**2,axis=1)
    order=np.argsort(errors,kind="stable")
    cutoff=errors[order[min(limit,len(order))-1]]
    return [dict(dimensions=pairs[i].tolist(),squared_relative_distance=float(errors[i]))
            for i in order if errors[i]<=cutoff+1e-7]


def objectives(model, data):
    d,q,c,s = model(data["image"])
    valid = data["valid"]
    dims, quad, support = [data[k] for k in ("dims","quad","support")]
    den = valid.sum().clamp_min(1)
    ld = (F.smooth_l1_loss(d, dims.log(),beta=.06,reduction="none").mean(1)*valid).sum()/den
    lq = (F.smooth_l1_loss(q,quad,beta=.025,reduction="none").mean((1,2))*valid).sum()/den
    known = support >= 0
    ls = (F.binary_cross_entropy_with_logits(s,support.clamp_min(0),reduction="none")*known).sum()/known.sum().clamp_min(1)
    # Confidence is supervised by the current prediction's grid error, not just plane purity.
    counts = d.detach().clamp(0,np.log(MAX_DIM)).exp().round()
    pitch = (data["span"]/dims).min(1).values
    px = torch.linalg.vector_norm((q.detach()-quad)*data["span"][:,None,:],dim=2).mean(1)
    useful = (valid.bool() & ((counts-dims).abs().amax(1)<=1) & (px <= .35*pitch)).float()
    lc = F.binary_cross_entropy_with_logits(c,useful)
    return ld+3*lq+.35*ls+.15*lc,(ld,lq,ls,lc),(d,q,c,s)


def take(data, ix):
    if isinstance(data,StreamedWalls):
        return data.batch(ix)
    return {k:v[ix] for k,v in data.items()}


@torch.no_grad()
def inspect(model,data,rows):
    model.eval()
    groups = defaultdict(list)
    totals = np.zeros(4)
    denominators = np.zeros(4)
    for ix in torch.arange(len(rows),device="cuda").split(80):
        batch = take(data,ix)
        _,losses,(d,q,c,s) = objectives(model,batch)
        valid_count = int(batch["valid"].sum())
        mass = np.array([valid_count,valid_count,int((batch["support"]>=0).sum()),len(ix)])
        totals += np.array([v.item() for v in losses])*mass
        denominators += mass
        dims = batch["dims"]
        rank, ties = pair_rank(d,dims)
        counts = d.clamp(0,np.log(MAX_DIM)).exp().round()
        pixels = torch.linalg.vector_norm((q-batch["quad"])*batch["span"][:,None,:],dim=2).mean(1)
        positive = batch["support"]>=.5
        known = batch["support"]>=0
        pred = s.sigmoid()>=.55
        errors = (counts-dims).abs().cpu().tolist()
        confusion = torch.stack([(pred&positive&known).sum((1,2)),(pred&~positive&known).sum((1,2)),
            (~pred&positive&known).sum((1,2))],1).cpu().tolist()
        probabilities = s.sigmoid().cpu().numpy()
        for j,n in enumerate(ix.tolist()):
            cell_confusion = [0,0,0]
            if rows[n].get("cell_sites"):
                sites = np.asarray(rows[n]["cell_sites"])
                target = sites[:,2].astype(bool)
                field = np.r_[probabilities[j].ravel(),0.]
                predicted = field[sites[:,3:]].mean(axis=1)>=.55
                cell_confusion = [int((predicted&target).sum()),int((predicted&~target).sum()),
                                  int((~predicted&target).sum())]
            rec = dict(valid=rows[n]["valid"],errors=errors[j],rank=int(rank[j]),ties=int(ties[j]),
                       reprojection=float(pixels[j]),confidence=float(c[j].sigmoid()),confusion=confusion[j],
                       cell_confusion=cell_confusion,
                       quality=bool(rows[n]["valid"] and max(errors[j])<=1 and pixels[j]<=
                           .35*(batch["span"][j]/dims[j]).min()))
            for group in ("all",rows[n]["category"]):
                groups[group].append(rec)
    result = {}
    for k,values in groups.items():
        valid = [v for v in values if v["valid"]]
        if not valid:
            result[k] = dict(masks=len(values),valid=0)
            continue
        e = np.array([v["errors"] for v in valid])
        tp,fp,fn = np.sum([v["confusion"] for v in valid],axis=0)
        ctp,cfp,cfn = np.sum([v["cell_confusion"] for v in valid],axis=0)
        result[k] = dict(masks=len(values),valid=len(valid),width_exact=int((e[:,0]==0).sum()),
            height_exact=int((e[:,1]==0).sum()),both_exact=int((e.max(1)==0).sum()),
            dim_mae=e.mean(0).tolist(), pair_top1=sum(v["rank"]==1 for v in valid),
            pair_top5=sum(v["rank"]<=5 for v in valid),rank_ties=sum(v["ties"]>1 for v in valid),
            reprojection_mean_px=float(np.mean([v["reprojection"] for v in valid])),
            reprojection_median_px=float(np.median([v["reprojection"] for v in valid])),
            occupancy_tp=int(tp),occupancy_fp=int(fp),occupancy_fn=int(fn),
            occupancy_precision=float(tp/max(1,tp+fp)),occupancy_recall=float(tp/max(1,tp+fn)),
            exact_grid_cell_tp=int(ctp),exact_grid_cell_fp=int(cfp),exact_grid_cell_fn=int(cfn),
            exact_grid_cell_precision=float(ctp/max(1,ctp+cfp)),exact_grid_cell_recall=float(ctp/max(1,ctp+cfn)),
            geometry_utility=sum(1 if v["quality"] else -1 for v in values))
        reliability=[]
        for lower,upper in ((0,.1),(.1,.25),(.25,.5),(.5,.75),(.75,1.000001)):
            bucket=[v for v in values if lower<=v["confidence"]<upper]
            if bucket:
                reliability.append(dict(interval=[lower,min(1,upper)],masks=len(bucket),
                    mean_confidence=float(np.mean([v["confidence"] for v in bucket])),
                    observed_quality_fraction=float(np.mean([v["quality"] for v in bucket]))))
        result[k]["confidence_reliability"]=reliability
        result[k]["confidence_brier"]=float(np.mean([(v["confidence"]-v["quality"])**2 for v in values]))
    return dict(groups=result,objectives=dict(zip(("dimension","quad","occupancy","confidence"),
                totals/np.maximum(denominators,1))))


def train(args,tiny):
    if (args.out/"overfit.json").exists() or (args.out/"shortlist.json").exists():
        raise ValueError("Choose a fresh experiment directory")
    index = read(args.index)
    if not tiny and index.get("available_only"):
        raise ValueError("Fitting requires the complete frozen source selection; rerun prepare without --available")
    rows = index["walls"]
    train_rows = choose_tiny(rows,args.count) if tiny else [r for r in rows if r["split"]=="train"]
    val_rows = [] if tiny else [r for r in rows if r["split"]=="validation"]
    if not tiny and (not val_rows or not train_rows):
        raise ValueError("The pilot requires disjoint train and validation frames")
    torch.manual_seed(SEED)
    cv2.setNumThreads(1)
    torch.cuda.reset_peak_memory_stats()
    started = perf_counter()
    train_set = load_examples(args.index,train_rows)
    val_set = load_examples(args.index,val_rows) if val_rows else None
    torch.cuda.synchronize()
    input_seconds = perf_counter()-started
    update_seconds, metric_seconds = 0.,0.
    model = WallReader().cuda()
    if args.initial:
        previous_receipt=args.initial.with_name("frozen.json")
        if previous_receipt.is_file() and read(previous_receipt)["checkpoint_sha256"]!=sha(args.initial):
            raise ValueError("Warm-start bytes differ from their frozen receipt")
        model.load_state_dict(torch.load(args.initial,weights_only=True))
    optimizer = torch.optim.AdamW(model.parameters(),lr=.001 if tiny else .00065,weight_decay=.0001)
    args.out.mkdir(parents=True,exist_ok=True)
    hist, candidates, drawn_categories = [], [], Counter()
    epochs = args.steps if tiny else args.epochs
    category_counts = Counter(r["category"] for r in train_rows)
    family_counts = Counter((r["category"],r["family"]) for r in train_rows)
    sample_weights = torch.tensor([({"neither":.55,"one":.20,"both":.25}[r["category"]] /
         (sum(c==r["category"] for c,f in family_counts)*family_counts[r["category"],r["family"]]))
        for r in train_rows],device="cuda",dtype=torch.float32)
    for epoch in range(1,epochs+1):
        step_start=perf_counter()
        # Disable dropout just for the tiny memorization diagnostic.
        model.train(not tiny)
        schedule = .15 + .85*(.5+.5*np.cos(np.pi*(epoch-1)/epochs))
        optimizer.param_groups[0]["lr"] = (.001 if tiny else .00065)*schedule
        if tiny:
            batches = [None]
        else:
            draws = torch.multinomial(sample_weights,max(96,len(train_rows)),replacement=True)
            drawn_categories.update(train_rows[i]["category"] for i in draws.tolist())
            batches = draws.split(48)
        for ix in batches:
            batch = train_set if ix is None else take(train_set,ix)
            loss,_,_ = objectives(model,batch)
            optimizer.zero_grad(set_to_none=True)
            loss.backward()
            optimizer.step()
        torch.cuda.synchronize()
        update_seconds += perf_counter()-step_start
        interval = 50 if tiny else max(1,epochs//6)
        if epoch%interval and epoch not in (1,epochs):
            continue
        metric_start=perf_counter()
        train_metric = inspect(model,train_set,train_rows)
        val_metric = inspect(model,val_set,val_rows) if val_set is not None else None
        metric_seconds+=perf_counter()-metric_start
        hist.append(dict(epoch=epoch,train=train_metric,validation=val_metric))
        m = train_metric["groups"]["all"]
        print(f"Epoch {epoch}: {m['both_exact']}/{m['valid']} train dimensions, {m['reprojection_median_px']:.2f}px median",flush=True)
        if not tiny and (epoch % interval == 0 or epoch==epochs):
            path = args.out/f"epoch-{epoch:03}.pt"
            torch.save(model.state_dict(),path)
            v=val_metric["groups"].get("neither",{})
            candidates.append(dict(epoch=epoch,path=path.name,sha256=sha(path),
                validation_target_quality_proxy=v.get("geometry_utility",-1e9),
                validation_corner_px=v.get("reprojection_median_px",1e9)))
    facts = dict(dataset_index_sha256=sha(args.index),source_fixtures_sha256=index["source_fixtures_sha256"],
        source_sha256=pilot_sources(),seed=SEED,seconds=perf_counter()-started,
        peak_vram_bytes=torch.cuda.max_memory_allocated(),peak_reserved_vram_bytes=torch.cuda.max_memory_reserved(),
        timing_seconds=dict(input_loading=input_seconds,training_updates=update_seconds,
                            train_validation_metrics=metric_seconds),gpu=torch.cuda.get_device_name(),
        sampling_categories=dict(category_counts),training_draws_by_category=dict(drawn_categories),
        target_category_weights={"neither":.55,"one":.20,"both":.25} if not tiny else {},
        target_family_weights="Uniform within each axis category" if not tiny else "fixed overfit examples",
        initial_checkpoint_sha256=sha(args.initial) if args.initial else None,
        history=hist)
    if tiny:
        path=args.out/"reader.pt"
        torch.save(model.state_dict(),path)
        acceptance = dict(exact_dimensions_fraction=.90,median_corner_reprojection_px=2,
                          occupancy_precision=.90,occupancy_recall=.90)
        passed = m["both_exact"]/m["valid"]>=.90 and m["reprojection_median_px"]<=2 and min(
            m["occupancy_precision"],m["occupancy_recall"])>=.90
        write(args.out/"overfit.json",dict(facts,passed=bool(passed),acceptance=acceptance,target_count=len(train_rows),
            checkpoint_sha256=sha(path),metrics=m,selected_walls=[{k:r[k] for k in ("id","wall","family","category")}
            for r in train_rows]))
    else:
        ranked = sorted(candidates,key=lambda v:(-v["validation_target_quality_proxy"],v["validation_corner_px"]))
        write(args.out/"shortlist.json",dict(facts,candidates=ranked,shortlist=ranked[:2],
            selection="Uncounted validation walls within one cell on both axes and mean reprojection <= 0.35 pitch, minus other masks. Break ties on median reprojection. Final policy chosen on independent assembler replays."))

def source_proposals(model, baseline, timings=None):
    from benchmark.visible_block_training_score import SourceWallInputs
    fixtures=read(baseline/"fixtures.json")
    cases={}
    profile=Counter()
    with torch.inference_mode():
        for row in fixtures["cases"]:
            fid=row["id"]
            source=Path(row["variants"]["original"]["image"])
            started=perf_counter()
            inputs=SourceWallInputs.load(source,baseline/"original"/fid)
            profile["source_loading_seconds"]+=perf_counter()-started
            if inputs.source_sha256 != row["rgb_sha256"]:
                raise ValueError(f"Source receipt differs for {fid}")
            proposals={}
            for key in inputs.walls:
                mask=inputs.masks[key]
                started=perf_counter()
                raster=tensor_inputs(inputs.rgb,mask)
                profile["feature_seconds"]+=perf_counter()-started
                if raster is None:
                    continue
                image,lo,span=raster
                started=perf_counter()
                d,q,c,s=model(torch.from_numpy(image[None]).cuda())
                proposal=decode(mask,lo,span,d[0].cpu().numpy(),q[0].cpu().numpy(),
                                s[0].sigmoid().cpu().numpy(),float(c[0].sigmoid()),0.)
                if proposal:
                    proposal["dimension_candidates"]=dimension_candidates(d[0].cpu().numpy())
                    proposals[key]=proposal
                profile["forward_and_decode_seconds"]+=perf_counter()-started
                profile["network_inputs"]+=1
            cases[fid]=proposals
    if timings is not None:
        timings.update(profile)
    return cases


def export(args):
    if any(r["split"]!="validation" for r in read(args.baseline/"fixtures.json")["cases"]):
        raise ValueError("Development shortlist exports require validation fixtures")
    shortlist=read(args.model/"shortlist.json")
    if shortlist["source_sha256"]!=pilot_sources():
        raise ValueError("Proposal code differs from the fitted pilot")
    for candidate in shortlist["shortlist"]:
        path=args.model/candidate["path"]
        if sha(path)!=candidate["sha256"]:
            raise ValueError("Candidate checkpoint changed")
        model=WallReader().cuda()
        model.load_state_dict(torch.load(path,weights_only=True))
        timings={}
        cases=source_proposals(model.eval(),args.baseline,timings)
        conf = [wall["confidence"] for walls in cases.values() for wall in walls.values()]
        quantiles = [float(np.quantile(conf,q,method="linear")) if conf else 1. for q in (.75,.90)]
        for label,threshold in (("all",0.),("half",.50),("high",.80),("q75",quantiles[0]),("q90",quantiles[1])):
            selected={fid:{k:v for k,v in walls.items() if v["confidence"]>=threshold} for fid,walls in cases.items()}
            write(args.out/path.stem/f"gate-{label}.json",dict(cases=selected,epoch=candidate["epoch"],
                threshold=threshold,checkpoint_sha256=candidate["sha256"],source_sha256=pilot_sources(),
                fixtures_sha256=sha(args.baseline/"fixtures.json"),timing=timings))


def freeze(args):
    import shutil
    selection=read(args.selection)
    chosen=selection["selected"]
    if not selection["passed"] or chosen is None or not chosen["passed"]:
        raise ValueError("Validation did not authorize a promoted pilot policy")
    shortlist_path=args.model/"shortlist.json"
    if selection["shortlist_sha256"]!=sha(shortlist_path) or sha(args.selection.parent/chosen["score_path"])!=chosen["score_sha256"]:
        raise ValueError("Shortlist or selected same-assembler scoring receipt changed")
    shortlist=read(shortlist_path)
    if shortlist["source_sha256"]!=pilot_sources():
        raise ValueError("Pilot code differs from the fitted shortlist")
    candidate=next(r for r in shortlist["shortlist"] if r["epoch"]==chosen["epoch"])
    source=args.model/candidate["path"]
    if sha(source)!=chosen["checkpoint_sha256"] or candidate["sha256"]!=chosen["checkpoint_sha256"]:
        raise ValueError("Selected checkpoint does not match evaluated bytes")
    if (args.out/"frozen.json").exists():
        raise ValueError("Existing freeze is immutable; choose a fresh directory")
    args.out.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(source,args.out/"reader.pt")
    write(args.out/"frozen.json",dict(checkpoint_sha256=sha(source),threshold=chosen["threshold"],
        configuration=configuration(),pilot_source_sha256=pilot_sources(),selection_sha256=sha(args.selection),
        shortlist_sha256=sha(args.model/"shortlist.json"),selected=chosen))


def predict(args):
    frozen=read(args.model/"frozen.json")
    if frozen["pilot_source_sha256"]!=pilot_sources() or sha(args.model/"reader.pt")!=frozen["checkpoint_sha256"]:
        raise ValueError("Pilot checkpoint or preprocessing changed since freeze")
    fixtures=read(args.baseline/"fixtures.json")
    receipt_sha=sha(args.model/"frozen.json")
    if any(row.get("split")=="test" for row in fixtures["cases"]) and fixtures.get("frozen_receipt_sha256")!=receipt_sha:
        raise ValueError("Sealed selection must name this exact frozen pilot")
    model=WallReader().cuda()
    model.load_state_dict(torch.load(args.model/"reader.pt",weights_only=True))
    cases=source_proposals(model.eval(),args.baseline)
    selected={fid:{k:v for k,v in walls.items() if v["confidence"]>=frozen["threshold"]} for fid,walls in cases.items()}
    write(args.out,dict(cases=selected,ungated_diagnostic_cases=cases,frozen_receipt_sha256=receipt_sha))


def regression(args):
    """Apply one validation-selected operating point to the established regression views without retuning."""
    reference=Path(__file__).with_name("visible-block-v1-evidence")/"front100-independent-replay.json"
    if sha(args.baseline/"fixtures.json")!=read(reference)["fixture_manifest_sha256"]:
        raise ValueError("Use the verified three-frame Front 100 regression selection")
    decision=read(args.selection)
    shortlist=args.model/"shortlist.json"
    if decision["shortlist_sha256"]!=sha(shortlist):
        raise ValueError("Validation score does not describe this shortlist")
    choice=decision["selected"] or decision["best_offering"] or decision["best"]
    candidate=next(row for row in read(shortlist)["shortlist"] if row["epoch"]==choice["epoch"])
    weights=args.model/candidate["path"]
    if sha(weights)!=choice["checkpoint_sha256"] or sha(args.selection.parent/choice["score_path"])!=choice["score_sha256"]:
        raise ValueError("Candidate checkpoint or same-assembler score changed")
    model=WallReader().cuda()
    model.load_state_dict(torch.load(weights,weights_only=True))
    timings={}
    cases=source_proposals(model.eval(),args.baseline,timings)
    selected={fid:{k:v for k,v in walls.items() if v["confidence"]>=choice["threshold"]} for fid,walls in cases.items()}
    write(args.out,dict(cases=selected,diagnostic_only=not decision["passed"],selection_sha256=sha(args.selection),
        checkpoint_sha256=sha(weights),threshold=choice["threshold"],epoch=choice["epoch"],timing=timings,
        source_sha256=pilot_sources(),fixtures_sha256=sha(args.baseline/"fixtures.json")))


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="mode",required=True)
    prep=sub.add_parser("prepare")
    prep.add_argument("--baseline", required=True,action="append",type=Path)
    prep.add_argument("--available",action="store_true",help="Use only finished packets in the frozen cohort")
    overfit=sub.add_parser("overfit")
    overfit.add_argument("--steps",type=int,default=600)
    overfit.add_argument("--count",type=int,choices=range(16,33),default=24)
    fit=sub.add_parser("fit")
    fit.add_argument("--epochs",type=int,default=30)
    propose=sub.add_parser("propose")
    lock=sub.add_parser("freeze")
    lock.add_argument("--selection",required=True,type=Path)
    ordinary=sub.add_parser("predict")
    control=sub.add_parser("regression",help="Apply the validation choice to the frozen Front 100 control")
    control.add_argument("--selection",required=True,type=Path)
    for p in (fit,overfit):
        p.add_argument("--index",required=True,type=Path)
        p.add_argument("--initial",type=Path,help="Optional previously development-trained checkpoint")
    for p in (ordinary,propose,lock,control):
        p.add_argument("--model",required=True,type=Path)
    for p in (propose,ordinary,control):
        p.add_argument("--baseline",required=True,type=Path)
    for p in (prep,overfit,fit,propose,lock,ordinary,control):
        p.add_argument("--out",required=True,type=Path)
    args=parser.parse_args(argv)
    if args.mode=="prepare":
        prepare(args.baseline,args.out,args.available)
    elif args.mode in ("overfit","fit"):
        train(args,args.mode=="overfit")
    elif args.mode=="propose":
        export(args)
    elif args.mode=="freeze":
        freeze(args)
    elif args.mode=="regression":
        regression(args)
    else:
        predict(args)


if __name__=="__main__":
    main()


