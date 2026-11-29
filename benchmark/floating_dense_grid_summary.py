"""Collect compact paired effects and a per-image best-of-exported-packs diagnostic."""
import argparse
from collections import defaultdict
from pathlib import Path
import shutil

from benchmark.expanded_baseline import read, save
from benchmark.typed_structures import pooled_scores


def grouped(rows):
    groups = defaultdict(list)
    for row in rows:
        for label in (row["cohort"], row["split"], row["split"]+"/"+row["cohort"], row["split"]+"/family/"+row["family"]):
            groups[label].append(row)
    return groups


def summarize(rows):
    result = {}
    for group,subset in grouped(rows).items():
        arms = defaultdict(list)
        paired = defaultdict(lambda:defaultdict(int))
        for row in subset:
            base = row["baseline"]
            options = {"baseline":base, **row["candidate"]}
            for method,score in options.items():
                arms[method].append(score)
                if method != "baseline":
                    for name in ("gained","lost","extras_added","extras_removed"):
                        paired[method][name] += row["paired"].get(method,{}).get(name,0)
            # Ground truth selects by per-frame strict placement F1, then correct and fewer extras.
            best = max(options.values(),key=lambda s:(s["geometry"]["strict"]["f1"],
                       s["geometry"]["strict"]["correct"],-s["geometry"]["strict"]["extras"]))
            arms["reference_pack_choice"].append(best)
        result[group] = dict(images=len(subset),paired=dict(paired),arms={
            method:{k:pooled_scores([s[k] for s in scores]) for k in ("geometry","scores")}
            for method,scores in arms.items()})
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("out",type=Path)
    p.add_argument("--bundle",type=Path,help="Write compact review artifacts including the trained weights.")
    a = p.parse_args()
    arms = [d for d in sorted(a.out.iterdir()) if (d/"decoded.json.gz").is_file()]
    save(a.out/"paired-summary.json.gz",{d.name:summarize(read(d/"decoded.json.gz")) for d in arms})
    if not a.bundle:
        return
    a.bundle.mkdir(exist_ok=True,parents=True)
    for name in ("training.json","dense-grid.pt","native-examples.jpg","grid-overlays.jpg",
                 "native.json","localization.json.gz","paired-summary.json.gz"):
        shutil.copyfile(a.out/name,a.bundle/name)
    save(a.bundle/"manifest.json.gz",read(a.out/"manifest.json"))
    save(a.bundle/"grid-offers.json.gz",{k:read(a.out/"full-options"/(k+".json"))
         for k in ("source-options","decisions","option-metrics")})
    for directory in arms:
        save(a.bundle/(directory.name+".json.gz"),dict(metrics=read(directory/"metrics.json"),
             choices=read(directory/"choices.json.gz"),cases=read(directory/"decoded.json.gz")))


if __name__ == "__main__":
    main()
