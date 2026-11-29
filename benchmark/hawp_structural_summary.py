"""Aggregate frame availability and micro-averaged errors without imputing abstentions."""
import argparse
from collections import Counter, defaultdict
import gzip
import json
from pathlib import Path

import numpy as np


def quality(a):
    return np.percentile(a, [50, 90]).tolist() if len(a) else None


def summarize(rows):
    result = {}
    for method in ("classical", "native", "hawp", "hawp768", "classical_then_native", "classical_then_hawp", "classical_then_hawp768", "chart"):
        covered, usable, errors, paired = 0, 0, [], []
        families = {}
        worst = []
        for r, arr in rows:
            selected = method
            if method.startswith("classical_then"):
                selected = "classical" if len(arr["classical"]) else method.split("_")[-1]
            if method == "chart":
                values = arr["chart_error"][arr["chart_covered"]]
            else:
                values = arr[selected]
            if not len(values):
                continue
            covered += 1
            quantile = quality(values)
            usable += int(quantile[1] <= 2)
            worst.append((quantile[1], r["id"]))
            errors.extend(values)
            if method != "chart":
                paired.extend(values[arr["chart_covered"]])
            families.setdefault(r["family"], []).extend(values)
        result[method] = dict(frames=covered, usable=usable, faces=len(errors), within2=int((np.array(errors) <= 2).sum()),
                              angle=quality(errors), on_chart_faces=quality(paired), worst=sorted(worst, reverse=True)[:5],
                              by_family={k: quality(v) for k,v in families.items()})
    target = Counter()
    sums = {}
    for row, _ in rows:
        target.update(row["targets"])
        for k, stats in row["counts"].items():
            sums.setdefault(k, Counter()).update(stats)
    common=defaultdict(list)
    available=0
    for _,a in rows:
        if all(len(a[m]) for m in ("classical","native","hawp","hawp768")) and a["chart_covered"].any():
            available+=1
            for m in ("classical","native","hawp","hawp768","chart_error"):
                common[m].extend(a[m][a["chart_covered"]])
    return dict(frames=len(rows), eligible=sum(r["eligible"] for r,_ in rows), directions=result,
                targets=target, hits=sums,common=dict(frames=available, faces=len(common["chart_error"]),
                angle={m:quality(v) for m,v in common.items()}))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("scores", nargs="+", type=Path)
    args = parser.parse_args()
    rows = []
    history = set()
    for i, folder in enumerate(args.scores):
        for file in sorted(folder.glob("*.json")):
            r = json.loads(file.read_text())
            if not i:
                history.add(r["id"])
            with np.load(file.with_suffix(".npz")) as data:
                rows.append((r, dict(data)))
    assert len({r["id"] for r,_ in rows}) == len(rows)
    selections = dict(all=rows, historical=[(r,a) for r,a in rows if r["id"] in history],
                      controls=[(r,a) for r,a in rows if r["id"] not in history],
                      abstentions=[(r,a) for r,a in rows if not len(a["classical"])])
    for split in ("train","validation","test"):
        selections[split]=[(r,a) for r,a in rows if r["split"]==split]
    by_id = []
    for r,a in rows:
        by_id.append(dict(**r, angles={k: quality(v[np.isfinite(v)]) for k,v in a.items() if k!="chart_covered"}))
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out/"summary.json").write_text(json.dumps({k:summarize(v) for k,v in selections.items()}, indent=2))
    with gzip.open(args.out/"frames.json.gz", "wt") as stream:
        json.dump(by_id, stream, separators=(",",":"))


if __name__ == "__main__":
    main()
