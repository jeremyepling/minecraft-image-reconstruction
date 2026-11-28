"""Trace Crane's chart growth and source-driven contraction with frozen upstream handoffs."""
import argparse
from contextlib import ExitStack
import os
from pathlib import Path
import shutil
from unittest.mock import patch

import cv2
import numpy as np
from PIL import Image

from benchmark import floating_expanded_run as runner, floating_v1_expanded as expanded, floating_v1_run as v1
from benchmark.expanded_baseline import digest, read, save
from benchmark.floating_selective_replay import assemble_arm
from engine import surface_fields


def describe(chart):
    cells = chart["cells"]
    h = np.array(chart["H"])
    uv = np.median([[c["u"]+.5, c["v"]+.5] for c in cells], axis=0)
    points = uv + np.array([[0, 0], [1, 0], [0, 1]])
    xyw = np.column_stack([points, np.ones(3)]) @ h.T
    xy = xyw[:, :2] / xyw[:, 2:]
    return dict(id=chart["id"], cells=len(cells), H=chart["H"],
                pitch_px=np.linalg.norm(xy[1:] - xy[0], axis=1).tolist())


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    for arg in ("pilot", "atlas", "out"):
        cli.add_argument(arg, type=Path)
    cli.add_argument("arm", choices=("noop", "candidate"))
    cli.add_argument("--case", default="front-081-crane-full-noon")
    opt = cli.parse_args()
    os.environ["MCIR_PREPARED_ATLAS_26_3"] = str(opt.atlas)
    cv2.setNumThreads(1)
    entry = next(e for e in read(opt.pilot / opt.arm / "fixtures.json")["cases"] if e["id"] == opt.case)
    source = Path(entry["variants"]["original"]["image"])
    source_hash = digest(source)
    donor = opt.pilot / opt.arm / "original" / opt.case
    root = opt.out / opt.arm / opt.case
    inputs = root / "inputs"
    handoff = inputs / "sky/input/source-handoff"
    cache = opt.pilot / opt.arm / "archive" / source_hash
    shutil.copytree(donor / "source-handoff", handoff, dirs_exist_ok=True)
    case = dict(id="input", rgb_sha256=source_hash, variants=dict(sky=dict(image=str(source), source_sha256=source_hash)))
    planes = read(handoff / "surfaces.json")["planes"]
    rgb = np.asarray(Image.open(source).convert("RGB"))
    models = dict(surface_fields.MODELS)
    if opt.arm == "candidate":
        models["depth"] = ("DA3_MONO_CHECKPOINT", "DA3MONO-LARGE", read(cache/"receipt.json")["model_sha256"]["depth"])
    target_mask = expanded.pink.native_mask(next(p for p in planes if p["id"] == "mask-0"), rgb.shape[1::-1])
    with ExitStack() as stack:
        stack.enter_context(patch.object(surface_fields, "MODELS", models))
        stack.enter_context(patch.object(v1, "OUT", inputs))
        stack.enter_context(patch.object(v1, "SOURCE", inputs))
        v1.native_charts(case)
        relative = Path("sky/input/charts.json")
        seeds = read(inputs / "seeds/connected" / relative)["charts"]
        summary = dict(seeds=[describe(c) for c in seeds], arms={})
        for mode in ["ordinary", "bypass-mask-0-contraction"]:
            events = []
            option_sets = []
            destination = root / mode
            raw_rank, raw_offers = expanded.preserve_and_rank, expanded.source_offers
            def rank(old, proposed, rgb, mask):
                result = raw_rank(old, proposed, rgb, mask)
                kind = "expanded" if old["cells"] else "contracted-option"
                events.append(dict(kind=kind, **describe(result)))
                save(destination / "chart-evidence" / (result["id"] + "-" + kind + ".json.gz"), result)
                return result
            def offers(rgb, mask, normal, linear):
                options = raw_offers(rgb, mask, normal, linear)
                chart_id = next(p["id"] for p in planes if np.array_equal(
                    mask, expanded.pink.native_mask(p, rgb.shape[1::-1])))
                winner = max((o for o in options if o["accept"]), key=lambda o:o["score"], default=None)
                option_sets.append(dict(chart_id=chart_id, count=len(options),
                                        accepted=sum(o["accept"] for o in options), winner=winner))
                save(destination / "chart-evidence" / (chart_id + "-offers.json.gz"), options)
                if mode == "bypass-mask-0-contraction" and np.array_equal(target_mask, mask):
                    return []
                return options
            with patch.object(expanded, "preserve_and_rank", rank), patch.object(expanded, "source_offers", offers):
                _, decisions = expanded.expanded_packet(case, destination, field_cache=cache)
            charts_path = destination / "split-border/charts" / relative
            packet = read(charts_path)
            packet_chart_identity = packet["charts"] == read(donor / "charts.json")["charts"]
            if mode == "ordinary" and not packet_chart_identity:
                raise ValueError("Cannot reproduce archived ordinary charts")
            out = destination / "original" / opt.case
            out.parent.mkdir(parents=True)
            assembly = assemble_arm(packet, planes, rgb, {}, 2.5, out, save_trace=True)
            score, aligned = runner.score_export(entry, out/"reconstruction.zip", assembly)
            save(out/"aligned-placements.json.gz", [[*k, v] for k,v in sorted(aligned.items())])
            save(out/"case.json", dict(id=opt.case, score=score))
            summary["arms"][mode] = dict(events=events, option_sets=option_sets, decisions=decisions, chart_identity=packet_chart_identity,
                                         final=[describe(c) for c in packet["charts"]], selected=assembly["selected"],
                                         geometry=score["geometry"], scores=score["scores"])
            print(opt.arm, mode, [(e["id"],e["kind"],e["cells"]) for e in events],
                  assembly["selected"], score["geometry"]["strict"], flush=True)
    save(root/"trace.json", summary)


if __name__ == "__main__":
    main()
