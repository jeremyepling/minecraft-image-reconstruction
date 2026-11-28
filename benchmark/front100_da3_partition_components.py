"""Compare actual disconnected assembly components with the ordinary winner retained."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from unittest.mock import patch

import cv2
import numpy as np
from PIL import Image

from benchmark import floating_v1_expanded as expanded
from benchmark.expanded_baseline import read, save
from benchmark.expanded_scores import load_reference
from benchmark.floating_expanded_run import score_export
from benchmark.floating_selective_replay import assemble_arm
from benchmark.mask_blocks import decoded_pack
from engine.export import JAVA_26_3_FORMAT, write_pack


def run(job):
    entry, folder, out = job
    marker = entry["id"]
    rgb = np.asarray(Image.open(entry["variants"]["original"]["image"]).convert("RGB"))
    packet = read(folder / "charts.json")
    planes = read(folder / "source-handoff/surfaces.json")["planes"]
    actual_components = []
    actual_export = expanded.with_visible_export

    def capture(base):
        run_original = actual_export(base)
        def collect(*args, **kwargs):
            result = run_original(*args, **kwargs)
            actual_components.extend(result["groups"])
            return result
        return collect

    cv2.setNumThreads(1)
    out.mkdir(parents=True)
    with patch.object(expanded, "with_visible_export", capture):
        incumbent = assemble_arm(packet, planes, rgb, {}, 2.5, out / "incumbent", save_trace=True)
    if (read(out / "incumbent/assembly.json") != read(folder / "assembly.json") or
        decoded_pack(out / "incumbent/reconstruction.zip") != decoded_pack(folder / "reconstruction.zip")):
        raise ValueError("Ordinary selected component did not reproduce")
    ref = load_reference(entry)
    rows = []
    for i, group in enumerate(actual_components):
        pack = out / ("component-" + str(i) + ".zip")
        blocks = group["blocks"]
        write_pack(pack, {p:b.removeprefix("minecraft:") for p,b in blocks.items()}, JAVA_26_3_FORMAT)
        record = dict(size=len(blocks), assigned=sorted(group["assigned"]), orientation=incumbent["orientation"])
        score, aligned = score_export(entry, pack, record, reference=ref)
        if i == 0 and score["geometry"] != read(folder / "case.json")["score"]["geometry"]:
            raise ValueError("Component zero does not score identically to ordinary")
        save(out / ("component-" + str(i) + "-aligned.json.gz"),
             [[*cell,block] for cell,block in sorted(aligned.items())])
        rows.append(dict(group=i, charts=sorted(group["origins"]), origins=group["origins"],
                         exported=len(blocks), geometry=score["geometry"], scores=score["scores"],
                         translation=score["translation"], yaw=score["yaw_quarters"]))
    # Stable first maximum preserves the incumbent when its strict F1 ties.
    winner = max(range(len(rows)), key=lambda i:rows[i]["geometry"]["strict"]["f1"])
    def load(i):
        return {tuple(row[:3]):row[3] for row in read(out / ("component-" + str(i) + "-aligned.json.gz"))}
    base = load(0)
    truth = ref.truth.keys()
    for option in rows:
        picked = load(option["group"])
        gained = picked.keys() - base.keys()
        lost = base.keys() - picked.keys()
        option["vs_incumbent"] = dict(correct_gain=len(gained & truth), correct_loss=len(lost & truth),
                                      extra_gain=len(gained - truth), extra_loss=len(lost - truth))
    row = dict(id=marker, split=entry["split"], options=rows, strict_winner=winner,
               changes=rows[winner]["vs_incumbent"])
    save(out / "choices.json", row)
    return row


def summarize(rows):
    winners = [r["options"][r["strict_winner"]] for r in rows]
    result = {}
    for score in ("geometry","scores"):
        result[score] = {}
        for mode in ("strict","facade"):
            totals = {k:sum(w[score][mode][k] for w in winners) for k in ("correct","missed","extras")}
            correct = totals["correct"]
            denominator = 2*correct + totals["missed"] + totals["extras"]
            result[score][mode] = dict(**totals, f1=2*correct / denominator)
    return dict(frames=len(rows), offers=sum(len(r["options"]) for r in rows),
                switches=sum(r["strict_winner"] != 0 for r in rows), **result)


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("root",type=Path)
    cli.add_argument("--workers",type=int,default=3)
    cli.add_argument("--out",type=Path)
    opts=cli.parse_args()
    cases=read(opts.root/"noop/fixtures.json")["cases"]
    priority=("front-066","front-014","front-049")
    cases.sort(key=lambda e:next((i for i,p in enumerate(priority) if e["id"].startswith(p)), len(priority)))
    destination = opts.out or opts.root/"components"
    jobs=[(e,opts.root/arm/"original"/e["id"],destination/arm/e["id"])
          for e in cases for arm in ("noop","da3")]
    with ProcessPoolExecutor(opts.workers) as pool:
        rows = list(pool.map(run, jobs))
    assigned = {arm: [row for row, (_, folder, _) in zip(rows, jobs) if folder.parent.parent.name == arm]
                for arm in ("noop","da3")}
    save(destination/"bounded-components.json", dict(
        protocol="Highest strict F1 per frame among complete ordinary components, incumbent first at tied F1",
        summary={arm:summarize(data) for arm,data in assigned.items()}, cases=assigned))


if __name__=="__main__":
    main()
