"""Package a protected-preview review from saved Expanded Split-Border evidence."""
import argparse
import base64
from io import BytesIO
import json
from pathlib import Path

from PIL import Image

from benchmark.expanded_baseline import digest, read
from benchmark.floating_review_app import SINGLE_TEMPLATE, app_checkout, stage_scored_review
from benchmark.mask_blocks import decoded_pack
from benchmark.mobile_surface_evidence import add_grid, packet_grids, parent, source_surfaces


MEASURES = (
    ("geometry_strict", "Strict placement F1"),
    ("geometry_facade", "Facade placement F1"),
    ("scores_strict", "Strict position + material F1"),
    ("scores_facade", "Facade position + material F1"),
)


def saved_score(folder, source_sha, pack_sha, exported):
    case_file = folder / "case.json"
    if not case_file.exists():
        return {"status": "unmeasured"}
    case = read(case_file)
    score = case["score"]
    if (case["source_sha256"] != source_sha or score["source_sha256"] != source_sha
            or score["pack_sha256"] != pack_sha or score["exported"] != exported):
        raise ValueError(f"Saved score differs from the supplied source or decoded pack in {folder}")
    for filename, field in (("assembly.json", "assembly_sha256"), ("charts.json", "charts_sha256"),
                            ("oriented-charts.json", "oriented_charts_sha256")):
        if field in case and case[field] != digest(folder / filename):
            raise ValueError(f"Saved score references a different {filename} in {folder}")
    return dict(status="archived", case=case["id"], registration=score["registration_status"],
                strict=score["geometry"]["strict"])


def recorded_decisions(folder, assembly, source_sha):
    decisions = {key: assembly[key] for key in ("orientation", "orientation_anchor", "appearance_checks",
                 "coplanar_placement_checks") if key in assembly}
    if "projected_material" in assembly:
        material = assembly["projected_material"]
        decisions["projected_material"] = {k: material[k] for k in ("eligible", "changed") if k in material}
    path = folder / "decisions.json"
    if path.is_file():
        saved = read(path)
        if saved.get("source_sha256", source_sha) != source_sha:
            raise ValueError(f"Decisions belong to another source in {folder}")
        decisions["decisions.json"] = {k: saved[k] for k in
            ("method", "appearance_grids", "contracted", "edge", "pair", "split") if k in saved}
        if "border_dropped" in saved:
            decisions["decisions.json"]["border_dropped_counts"] = {
                chart: len(cells) for chart, cells in saved["border_dropped"].items()}
    return decisions


def run_evidence(folder, image, source_sha, label, *, summary_only=False):
    handoff = folder / "source-handoff"
    masks = handoff / "surfaces.json"
    counts = handoff / "counts.json"
    mask_doc = read(masks)
    manifest = read(handoff / "build-manifest.json")
    if manifest["image_sha256"] != source_sha or mask_doc["image_size"] != list(image.size):
        raise ValueError(f"Surface handoff differs from the supplied source in {folder}")
    count_rows = read(counts)
    proof = dict(sourceSha=source_sha, surfaceSha=digest(masks), counts=digest(counts))
    charts, _ = packet_grids(folder / "charts.json", proof, {})
    oriented = read(folder / "oriented-charts.json")["charts"]
    assembly = read(folder / "assembly.json")
    selected = set(assembly["selected"])
    blocks = decoded_pack(folder / "reconstruction.zip")
    if assembly["size"] != len(blocks) or not selected <= {chart["id"] for chart in oriented}:
        raise ValueError(f"Assembly receipt differs from the saved grid or pack in {folder}")
    oriented_ids = [chart["id"] for chart in oriented]
    counted = sum(len(row["dimensions"]["blocks"]) == 2 and None not in row["dimensions"]["blocks"]
                  for row in count_rows["surfaces"])
    pack_sha = digest(folder / "reconstruction.zip")
    totals = dict(surfaces=len(mask_doc["planes"]), counted=counted, attempted=len(charts),
                  oriented=len(oriented), selected=len(selected), unselected=len(set(oriented_ids) - selected),
                  joins=len(assembly["joins"]), exported=len(blocks))
    summary = dict(label=label, source_sha256=source_sha, pack_sha256=pack_sha, counts=totals,
                   attempted=[chart["id"] for chart in charts], oriented=oriented_ids,
                   selected=sorted(selected), unselected=sorted(set(oriented_ids) - selected),
                   decisions=recorded_decisions(folder, assembly, source_sha),
                   accuracy=saved_score(folder, source_sha, pack_sha, len(blocks)))
    if summary_only:
        return summary
    surfaces = source_surfaces(mask_doc["planes"], count_rows, image)
    for chart in charts:
        add_grid(surfaces[parent(chart["id"])], "Charts before assembly", chart)
    for chart in oriented:
        surface = surfaces[parent(chart["id"])]
        add_grid(surface, "Oriented charts", chart)
        if chart["id"] in selected:
            add_grid(surface, "Selected grids", chart, ["selected"])
    stages = [len(surfaces), counted, len(charts), len(oriented), len(selected), len(assembly["joins"]), len(blocks)]
    return dict(label=label, stages=stages, surfaces=surfaces, summary=summary)


def scorecard(label, path):
    report = read(path)
    cohort = report["cohorts"]["Visible Builds"]
    scores = []
    for key, arm in cohort["scores"].items():
        strict = arm["geometry_strict"]
        scores.append(dict(name=report["names"][key],
                           f1=[arm[metric]["f1_percent"] for metric, _ in MEASURES],
                           counts=[strict[key] for key in ("correct", "missed", "extras")]))
    return dict(label=label, views=cohort["views"], scores=scores)


def prepare(args):
    with Image.open(args.source) as opened:
        image = opened.convert("RGB")
    source_sha = digest(args.source)
    arms = [run_evidence(args.baseline, image, source_sha, args.baseline_name, summary_only=args.summary_only)]
    if args.candidate:
        arms.append(run_evidence(args.candidate, image, source_sha, args.candidate_name, summary_only=args.summary_only))
    if args.summary_only:
        result = dict(revision=args.revision, runs=arms)
        if args.candidate:
            result["identical_pack"] = arms[0]["pack_sha256"] == arms[1]["pack_sha256"]
        print(json.dumps(result, indent=2))
        return
    rendered = BytesIO()
    image.save(rendered, "WEBP", quality=91, method=5)
    blob = dict(title=args.title, revision=args.revision, credit=args.credit, size=image.size,
                image="data:image/webp;base64," + base64.b64encode(rendered.getvalue()).decode("ascii"),
                sourceSha256=source_sha, arms=arms, measures=[label for _, label in MEASURES],
                scorecards=[scorecard(label, Path(path)) for label, path in args.scorecard])
    score_blob = {key: blob[key] for key in ("title", "revision", "measures", "scorecards")}
    score_blob["arms"] = [{key: arm[key] for key in ("label", "stages")} for arm in arms]
    app = app_checkout(args.app_root)
    template = (app / SINGLE_TEMPLATE).read_text(encoding="utf-8")
    if args.out.exists() and any(args.out.iterdir()):
        raise ValueError("Choose a new or empty directory for the protected review bundle")
    stage_scored_review(app, args.out, single_title=args.title)
    single = args.out / "single"
    single.mkdir()
    for view, data in (("review", blob), ("scores", score_blob)):
        encoded = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", r"<\/")
        page = template.replace("%%VIEW%%", view).replace("%%EVIDENCE%%", encoded)
        (single / f"{view}.html").write_text(page, encoding="utf-8")
    config_path = args.out / "vercel.json"
    config = read(config_path)
    config.setdefault("rewrites", []).extend(
        dict(source=f"/{view}", destination=f"/single/{view}") for view in ("review", "scores"))
    config.setdefault("headers", []).append(
        dict(source="/(.*)", headers=[{"key": "X-Robots-Tag", "value": "noindex, nofollow"}]))
    config_path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for option in ("source", "baseline"):
        parser.add_argument("--" + option, type=Path, required=True)
    output = parser.add_mutually_exclusive_group(required=True)
    output.add_argument("--out", type=Path)
    output.add_argument("--summary-only", action="store_true", help="Print verified run receipts as JSON")
    parser.add_argument("--app-root", type=Path, help="Review app checkout")
    parser.add_argument("--candidate", type=Path)
    parser.add_argument("--baseline-name", default="Default")
    parser.add_argument("--candidate-name", default="Candidate")
    parser.add_argument("--title", default="Floating reconstruction")
    parser.add_argument("--revision", required=True)
    parser.add_argument("--credit")
    parser.add_argument("--scorecard", action="append", nargs=2, metavar=("LABEL", "STAGE_REPORT"), default=[])
    prepare(parser.parse_args())


if __name__ == "__main__":
    main()
