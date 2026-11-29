"""Freeze and run the larger development-only pilot against the original validation packets."""
import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
import shutil
from types import SimpleNamespace
from unittest.mock import patch

from benchmark.expanded_baseline import digest, read, save
from benchmark.visible_block_source_pilot import _cohort, characteristics
from benchmark.visible_block_training_score import _prepare_baseline
from runtime.mode import mark_image_only


ORIGINAL_TRAIN = "6885978bafe077ae549ba54959ba3827a0f4174553984fc13ac0fecea2d3e372"
VALIDATION = "c72c4e3d3f0e30135cdae968ba5eb2392fd934024b0d1c50a566aa87148af304"
MAX_BATCH = 66


def choose(available, original, cached):
    by_id = {view["id"]: view for view in available}
    if len(by_id) != len(available) or not set(original) <= by_id.keys():
        raise ValueError("Original pilot must be present in the admitted training snapshot")
    selected = [by_id[key] for key in original]
    used = set(original)
    families = sorted({view["family"] for view in available})
    if len(families) != 32:
        raise ValueError("Expected all 32 training families")
    attributes = {key: characteristics(view) for key,view in by_id.items()}
    ties = {key: sha256(("larger-visible-pilot-v1/"+key).encode()).hexdigest() for key in by_id}
    goals={}
    for archetype in sorted({v["archetype"] for v in available}):
        caps={}
        for family in sorted({v["family"] for v in available if v["archetype"]==archetype}):
            pool=Counter(attributes[c["id"]]["condition"] for c in available if c["family"]==family)
            kept=Counter(attributes[c["id"]]["condition"] for c in selected if c["family"]==family)
            lower=max(kept["decorative"],18-pool["full"])
            upper=min(pool["decorative"],18-kept["full"])
            if lower>upper:
                raise ValueError(f"Cannot reach 18 admitted photos for {family}")
            caps[family]=(lower,upper)
            goals[family]=min(upper,max(lower,9))
        while sum(goals[f] for f in caps)!=36:
            step=1 if sum(goals[f] for f in caps)<36 else -1
            options=[f for f,(lo,hi) in caps.items() if lo<=goals[f]+step<=hi]
            if not options:
                raise ValueError(f"Cannot fit 36 full and 36 decorated photos for {archetype}")
            goals[min(options,key=lambda f:(abs(goals[f]+step-9),f))]+=step
    for family in families:
        family_rows = [view for view in available if view["family"] == family]
        current = [view for view in selected if view["family"] == family]
        layouts = Counter(v["layout"] for v in current)
        variants = Counter((v["layout"],v["member"]) for v in current)
        styles = Counter((key,attributes[v["id"]][key]) for v in current
                         for key in ("palette_group","angle_group","light_group"))
        for condition in ("full","decorative"):
            target=goals[family] if condition=="decorative" else 18-goals[family]
            occupied = sum(attributes[v["id"]]["condition"] == condition for v in current)
            candidates = [v for v in family_rows if attributes[v["id"]]["condition"] == condition and v["id"] not in used]
            if occupied > target or len(candidates) < target-occupied:
                raise ValueError(f"Cannot balance {family}/{condition}; already {occupied} and {len(candidates)} more available")
            for _ in range(target-occupied):
                v = min(candidates,key=lambda c: (layouts[c["layout"]],variants[c["layout"],c["member"]],
                    c["id"] not in cached,
                    sum(styles[k,attributes[c["id"]][k]] for k in ("palette_group","angle_group","light_group")),ties[c["id"]]))
                candidates.remove(v)
                selected.append(v)
                used.add(v["id"])
                layouts[v["layout"]]+=1
                variants[v["layout"],v["member"]]+=1
                styles.update((k,attributes[v["id"]][k]) for k in ("palette_group","angle_group","light_group"))
    if len(used)!=576 or set(Counter(v["archetype"] for v in selected).values())!={72}:
        raise ValueError("Unbalanced larger cohort")
    return selected


def freeze(data):
    out=data/"pilot-larger-v1"
    capture=data/"full"
    incumbent=data/"pilot-source-v2"
    census=data/"census/start/incumbent-census-v2/train"
    if digest(incumbent/"train/fixtures.json")!=ORIGINAL_TRAIN or digest(incumbent/"validation/fixtures.json")!=VALIDATION:
        raise ValueError("Prior pilot selection differs")
    archived_plan=capture/"lighting-continuation-v1"/"plan-original.json"
    plan_path=archived_plan if archived_plan.is_file() else capture/"plan.json"
    plan=read(plan_path)
    original=[row["id"] for row in read(incumbent/"train/fixtures.json")["cases"]]
    if (out/"selection.json").exists():
        proof=read(out/"selection.json")
        if proof["plan_sha256"]!=digest(plan_path) or proof["train"]["cohort_sha256"]!=digest(out/"train/fixtures.json"):
            raise ValueError("Frozen larger pilot receipts changed")
        return
    snapshot_path=out/"selection-snapshot.json"
    if snapshot_path.exists():
        snapshot=read(snapshot_path)
    else:
        # Capture run directories and native_attempt use one-based batch IDs.
        eligible=[v for i,batch in enumerate(plan["batches"],1) if i<=MAX_BATCH for v in batch
                  if v["split"]=="train" and (capture/"frames"/v["id"]/"frame.json").is_file()]
        cached={p.name for base in (incumbent/"train",census) for p in (base/"original").iterdir()
                if p.is_dir() and (p/"charts.json").is_file()}
        snapshot=dict(plan_sha256=digest(plan_path),max_batch=MAX_BATCH,available_ids=[v["id"] for v in eligible],
                      cached_ids=sorted(cached.intersection(v["id"] for v in eligible)))
        save(snapshot_path,snapshot)
    if snapshot["plan_sha256"]!=digest(plan_path):
        raise ValueError("Capture plan changed")
    ids=set(snapshot["available_ids"])
    available=[v for i,batch in enumerate(plan["batches"],1) if i<=MAX_BATCH for v in batch if v["id"] in ids and v["split"]=="train"]
    rows=choose(available,original,set(snapshot["cached_ids"]))
    native_batches=Counter()
    for row in rows:
        record=read(capture/"frames"/row["id"]/"frame.json")
        actual=int(record["native_attempt"].split("batch-")[1].split("-")[0])
        if actual>MAX_BATCH:
            raise ValueError(f"Selected native attempt outside allowed batches: {row['id']}")
        native_batches[actual]+=1
    rule="Preserve prior 144. Each family contributes 18 views; each archetype contributes 36 full and 36 decorative. Balance conditions within family wherever the admissible pre-incident snapshot allows. Prioritize layouts/member variants, reusable packets, appearance coverage and fixed hash."
    train=_cohort(capture,out,"train",rows,available,rule,digest(plan_path),archived_plan=archived_plan)
    save(out/"selection.json",dict(train=train,validation_baseline=str(incumbent/"validation"),
        validation_sha256=VALIDATION,original_train_sha256=ORIGINAL_TRAIN,original_retained=len(set(original)&set(train["ids"])),
        max_batch=MAX_BATCH,actual_native_batches=dict(sorted(native_batches.items())),plan_sha256=digest(plan_path),snapshot_sha256=digest(snapshot_path),
        validation_images=48,selection_rule=rule,cached_at_freeze=len(set(train["ids"])&set(snapshot["cached_ids"]))))
    print("Frozen",train["frames"],"train photos across",train["families"],"families",flush=True)


def seed_packed_cache(data):
    """Copy immutable original pilot tensors into the larger run's private incremental cache."""
    out=data/"pilot-larger-v1/examples"
    if (out/"index.json").exists():
        return
    donor=data/"pilot-v2/examples"
    old=read(donor/"index.json")
    proof=read(data/"pilot-v2/packed-audit.json")
    if not proof["passed"] or proof["index_sha256"]!=digest(donor/"index.json"):
        raise ValueError("Original packed pilot audit differs")
    for row in old["walls"]:
        source=donor/row["file"]
        target=out/row["file"]
        target.parent.mkdir(parents=True,exist_ok=True)
        if digest(source)!=row["sample_sha256"]:
            raise ValueError(f"Invalid cached tensor {source}")
        shutil.copyfile(source,target)
        if row["split"]=="train":
            row["baseline"]=str(data/"pilot-larger-v1/train")
    # prepare() revalidates per-frame source, label and handoff fingerprints before any row is reused.
    save(out/"index.json",dict(old,available_only=True))


class BudgetedSampling:
    """The original fitter sees its original draw count while sampling the complete new weight vector."""
    def __init__(self, torch_module, rows, draws):
        self.torch=torch_module
        self.rows=rows
        self.draws=draws
        self.usage=Counter()
        self.epochs=0

    def __getattr__(self, name):
        return getattr(self.torch,name)

    def multinomial(self, weights, requested, *, replacement):
        if len(weights)!=len(self.rows) or requested!=len(weights) or not replacement:
            raise ValueError("Unexpected sampler invocation; check matched-budget fitter")
        indices=self.torch.multinomial(weights,self.draws,replacement=True)
        self.usage.update(indices.tolist())
        self.epochs+=1
        return indices


def fit(data):
    from training import visible_block_reader_pilot as pilot
    out=data/"pilot-larger-v1"
    original=read(data/"pilot-v2/fit/shortlist.json")
    prior_index=data/"pilot-v2/examples/index.json"
    if digest(prior_index)!=original["dataset_index_sha256"] or original["source_sha256"]!=pilot.pilot_sources():
        raise ValueError("Older pilot source or data differs; cannot compare with the same fitter")
    epochs=original["history"][-1]["epoch"]
    draws=sum(original["training_draws_by_category"].values())//epochs
    if draws*epochs!=sum(original["training_draws_by_category"].values()) or epochs!=30 or draws!=2165:
        raise ValueError("Unexpected original epoch sampling schedule")
    audit=read(out/"packed-audit.json")
    index_path=out/"examples/index.json"
    if audit["frames"]!={"train":576,"validation":48} or not audit["passed"] or digest(index_path)!=audit["index_sha256"]:
        raise ValueError("An independently audited complete larger cohort is required")
    rows=[row for row in read(index_path)["walls"] if row["split"]=="train"]
    sampling=BudgetedSampling(pilot.torch,rows,draws)
    config=dict(draws_per_epoch=draws,epochs=epochs,batch_size=48,optimizer_updates=((draws+47)//48)*epochs,
        original_fit_sha256=digest(data/"pilot-v2/fit/shortlist.json"),index_sha256=digest(index_path),
        wrapper_sha256=digest(Path(__file__)),sampler="Same original per-axis-category/family weights, sample with replacement across the complete larger train index")
    save(out/"fit-budget.json",config)
    # Narrow process-local adapter. Every optimizer, loss, seed, LR update, candidate checkpoint
    # and validation call still executes in the byte-identical original fit function.
    with patch.object(pilot,"torch",sampling):
        pilot.train(SimpleNamespace(index=index_path,out=out/"fit",epochs=epochs,initial=None),False)
    if sampling.epochs!=epochs or sampling.usage.total()!=draws*epochs:
        raise ValueError("Optimizer budget differs from the original")
    used=[rows[i] for i in sampling.usage]
    by_category=Counter(row["category"] for row in used)
    save(out/"sampled-coverage.json",dict(config,fit_sha256=digest(out/"fit/shortlist.json"),
        train_walls=len(rows),unique_sampled_walls=len(used),unique_sampled_frames=len({r["id"] for r in used}),
        unique_sampled_families=len({r["family"] for r in used}),unique_sampled_walls_by_category=dict(by_category),
        total_draws=sampling.usage.total()))


def audit_pack(data):
    from training.visible_block_reader_pilot_audit import audit
    out=data/"pilot-larger-v1"
    path=out/"examples/index.json"
    proof=audit(path,[out/"train",data/"pilot-source-v2/validation"])
    old=read(data/"pilot-v2/examples/index.json")
    current=read(path)
    def val(rows):
        return {(row["id"],row["wall"]):row for row in rows if row["split"]=="validation"}
    if val(old["walls"])!=val(current["walls"]):
        raise ValueError("Validation features, targets, metadata or source handoffs differ from the original")
    proof["original_validation_walls_identical"]=len(val(old["walls"]))
    proof["original_index_sha256"]=digest(data/"pilot-v2/examples/index.json")
    save(out/"packed-audit.json",proof)


def compare_native(data):
    """Compare the original and larger proxy winners on every identical valid uncounted wall."""
    import torch
    import numpy as np
    from training.visible_block_reader_pilot import load_batch, pair_rank
    from training.visible_block_reader import WallReader
    out=data/"pilot-larger-v1"
    index=out/"examples/index.json"
    rows=[row for row in read(index)["walls"] if row["split"]=="validation" and row["category"]=="neither" and row["valid"]]
    if len(rows)!=392:
        raise ValueError("Expected the original 392 valid uncounted validation masks")
    cases={r["id"]:r for r in read(data/"pilot-source-v2/validation/fixtures.json")["cases"]}
    batches=[rows[i:i+64] for i in range(0,len(rows),64)]
    measurements={}
    checkpoints={}
    with torch.inference_mode():
        for name,folder in (("original",data/"pilot-v2/fit"),("larger",out/"fit")):
            checkpoint=read(folder/"shortlist.json")["shortlist"][0]
            weights=folder/checkpoint["path"]
            if digest(weights)!=checkpoint["sha256"]:
                raise ValueError("Candidate checkpoint changed")
            model=WallReader().cuda().eval()
            model.load_state_dict(torch.load(weights,weights_only=True))
            checkpoints[name]=checkpoint
            per_wall=[]
            for batch_rows in batches:
                batch=load_batch(index,batch_rows)
                d,q,_,_=model(batch["image"])
                predicted=d.clamp(0,np.log(48)).exp().round()
                error=(predicted-batch["dims"]).abs().cpu().numpy()
                rank,_=pair_rank(d,batch["dims"])
                pixels=torch.linalg.vector_norm((q-batch["quad"])*batch["span"][:,None,:],dim=2).mean(1).cpu().numpy()
                for dif,r,px in zip(error,rank.tolist(),pixels,strict=True):
                    per_wall.append(dict(exact=bool(max(dif)==0),top_five=r<=5,corner_px=float(px),
                                         width_error=int(dif[0]),height_error=int(dif[1])))
            measurements[name]=per_wall
    groups={}
    for field in ("all","condition","palette_group","angle_group"):
        values=["all"] if field=="all" else sorted({cases[r["id"]][field] for r in rows})
        for value in values:
            ids=[i for i,r in enumerate(rows) if field=="all" or cases[r["id"]][field]==value]
            rec={}
            for name,items in measurements.items():
                subset=[items[i] for i in ids]
                rec[name]=dict(exact=sum(w["exact"] for w in subset),top_five=sum(w["top_five"] for w in subset),
                    median_corner_px=float(np.median([w["corner_px"] for w in subset])),
                    width_mae=float(np.mean([w["width_error"] for w in subset])),
                    height_mae=float(np.mean([w["height_error"] for w in subset])))
            gains=sum(not measurements["original"][i]["exact"] and measurements["larger"][i]["exact"] for i in ids)
            losses=sum(measurements["original"][i]["exact"] and not measurements["larger"][i]["exact"] for i in ids)
            groups[f"{field}/{value}"]=dict(rec,masks=len(ids),gained_exact=gains,lost_exact=losses)
    if groups["all/all"]["original"]["exact"]!=52 or groups["all/all"]["original"]["top_five"]!=180:
        raise ValueError("Original 52/392 exact and 180 top-five control failed to reproduce")
    save(out/"native-paired.json",dict(checkpoints=checkpoints,validation_sha256=VALIDATION,
        larger_index_sha256=digest(index),groups=groups,selection="Original and larger top validation geometry-proxy checkpoints"))


def main():
    mark_image_only()
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode",choices=("freeze","source","prepare","audit","fit","compare"))
    p.add_argument("--data",required=True,type=Path)
    p.add_argument("--workers",type=int,default=4)
    p.add_argument("--available",action="store_true")
    a=p.parse_args()
    data=a.data
    out=data/"pilot-larger-v1"
    if a.mode in {"freeze","source","prepare","fit"} and (data/"full/lighting-dusk-replacement-v2/prepared.json").is_file():
        raise ValueError("The historical larger pilot included dusk images. Freeze a new development cohort from the current capture plan in a separate output directory for daytime training.")
    if a.mode=="freeze":
        freeze(data)
    elif a.mode=="source":
        _prepare_baseline(out/"train",a.workers,[data/"pilot-source-v2/train",data/"census/start/incumbent-census-v2/train"])
    elif a.mode=="prepare":
        from training.visible_block_reader_pilot_data import prepare
        seed_packed_cache(data)
        prepare([out/"train",data/"pilot-source-v2/validation"],out/"examples",a.available)
    elif a.mode=="audit":
        audit_pack(data)
    elif a.mode=="fit":
        fit(data)
    else:
        compare_native(data)


if __name__=="__main__":
    main()

