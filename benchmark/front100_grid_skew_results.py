"""Collect numeric receipts for the native wall ruler and its matched decoded exports."""
import argparse
import hashlib
import json
from pathlib import Path

from benchmark.expanded_baseline import digest, read
from benchmark.mask_blocks import decoded_pack


def counts(row):
    return {k: row[k] for k in ("correct", "missed", "extras", "f1")}


def pooled(rows):
    out = {}
    for metric in ("placement", "position_id"):
        out[metric] = {}
        for mode in ("strict", "facade"):
            vals = {k: sum(r[metric][mode][k] for r in rows) for k in ("correct", "missed", "extras")}
            denominator = 2 * vals["correct"] + vals["missed"] + vals["extras"]
            out[metric][mode] = dict(vals, f1=2 * vals["correct"] / denominator if denominator else 0.)
    return out


def summarize(root, entries):
    cases = []
    for entry in entries:
        case_id = entry["id"]
        measure = read(root / "measure" / (case_id + ".json"))
        if measure["source_sha256"] != entry["rgb_sha256"] or measure["reference_sha256"] != entry["reference_sha256"]:
            raise ValueError("Changed input: " + case_id)
        truth = {tuple(b["xyz_world"]) for b in read(Path(entry["frame"]) / "labels.json")["blocks"]}
        arms = {}
        aligned = {}
        for folder in sorted(root.glob("*/original/" + case_id)):
            arm = folder.parents[1].name
            evidence = read(folder / "case.json")
            score = evidence["score"]
            packet_path = folder / "reconstruction.zip"
            if digest(packet_path) != score["pack_sha256"]:
                raise ValueError("Pack receipt mismatch")
            decoded = sorted([*p, block] for p, block in decoded_pack(packet_path).items())
            canonical = json.dumps(decoded, separators=(",", ":")).encode()
            local_hash = hashlib.sha256(canonical).hexdigest()
            aligned[arm] = {tuple(row[:3]) for row in read(folder / "aligned-placements.json.gz")}
            geom = score["geometry"]["strict"]
            assert (len(aligned[arm] & truth), len(aligned[arm] - truth)) == (geom["correct"], geom["extras"])
            assembly = read(folder / "assembly.json")
            chart = next(c for c in read(folder / "charts.json")["charts"] if c["id"] == measure["chart"])
            arms[arm] = dict(
                placement={m: counts(score["geometry"][m]) for m in ("strict", "facade")},
                position_id={m: counts(score["scores"][m]) for m in ("strict", "facade")},
                selected=assembly["selected"], selected_chart_cells=len(chart["cells"]),
                selected_chart_export_cells=len(chart.get("export_uv", chart["cells"])),
                assigned=score["scores"]["assigned"], fallback=score["scores"]["fallback"],
                yaw_quarters=score["yaw_quarters"], xyz_translation=score["translation"],
                aligned_sha256=digest(folder / "aligned-placements.json.gz"), decoded_pack_content_sha256=local_hash,
                charts_sha256=digest(folder / "charts.json"), assembly_sha256=digest(folder / "assembly.json"))
        for arm, row in arms.items():
            added, lost = aligned[arm]-aligned["identity"], aligned["identity"]-aligned[arm]
            row["vs_identity_geometry"] = dict(correct_gained=len(added & truth), correct_lost=len(lost & truth),
                                               extras_added=len(added-truth), extras_removed=len(lost-truth))
        cases.append(dict(measure, arms=arms))
    names = sorted(set.intersection(*(set(r["arms"]) for r in cases)))
    return dict(cases=cases, pooled={a: pooled([r["arms"][a] for r in cases]) for a in names})


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for arg in ("v2", "da3-retained", "fixtures", "out"):
        p.add_argument("--" + arg, type=Path, required=True)
    args = p.parse_args()
    entries = read(args.fixtures)["cases"]
    crane = [e for e in entries if e["id"] == "front-081-crane-full-noon"]
    if len(entries) != 12 or len(crane) != 1:
        p.error("Expected the frozen 12-view pilot with Crane 081")
    output = dict(fixture_sha256=digest(args.fixtures), measured_default="b0b6e3b",
                  benchmark_base="e5d37d6", v2=summarize(args.v2, entries),
                  da3_retained=summarize(args.da3_retained, crane))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(output, separators=(",", ":"), allow_nan=False) + "\n", encoding="utf-8")
