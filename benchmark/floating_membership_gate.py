"""Measure two conservative source-only adoption gates for membership pruning."""
import argparse
from collections import Counter
from pathlib import Path

import numpy as np

from benchmark.expanded_baseline import read, save
from benchmark.floating_visible_cell_membership import select
from benchmark.typed_structures import pooled_scores


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    payload = read(args.run / "cell-summary.json")
    assert payload["protect_atlas"]
    model = [np.asarray(v) for v in payload["model"]]
    rows = read(args.run / "decoded.json.gz")
    for item in rows:
        with np.load(args.run/"features"/(item["id"]+".npz")) as bank:
            keep = select(model,bank["x"],payload["threshold"],True)
        dropped = int(np.count_nonzero(~keep))
        assert item.get("dropped_cells",0)==dropped
        selected = item.get("selected_before",[])
        after = item.get("selected_after",[])
        retains_group = set(selected) <= set(after)
        fraction = dropped / max(1,len(keep))
        item["criteria"] = dict(dropped=dropped, fraction=fraction, retains_group=retains_group)
        item["accept"] = dict(moderate=retains_group and dropped>=50 and fraction>=.35,
                              high=retains_group and dropped>=100 and fraction>=.50)
    result = {}
    for split in ("validation","test","transfer"):
        subset = [row for row in rows if row["split"] == split]
        result[split] = {"views":len(subset)}
        for key in ("unrestricted","moderate","high"):
            keep = [r["candidate"] if key=="unrestricted" or r["accept"][key] else r["baseline"]
                    for r in subset]
            selected=[r for r in subset if r.get("dropped_cells") and (key=="unrestricted" or r["accept"][key])]
            paired=Counter()
            for row in selected:
                paired.update(row["paired"])
            result[split][key]=dict(accepted=[r["id"] for r in selected], paired=dict(paired),
                                    **{k:pooled_scores([s[k] for s in keep]) for k in ("geometry","scores")})
    args.out.mkdir(parents=True,exist_ok=True)
    save(args.out/"gates.json.gz",rows)
    save(args.out/"summary.json",result)


if __name__ == "__main__":
    main()
