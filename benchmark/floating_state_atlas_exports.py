"""Replay the vanilla state atlas on source-only Floating grids and decoded packs."""
from argparse import ArgumentParser
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from benchmark.expanded_baseline import digest, read, save


def cases(root, *, all_heldout=False):
    pilot = root / "training-datasets/floating-state-atlas-dusk-v1/frames"
    curriculum = root / "training-datasets/floating-grid-curriculum-v1/full/frames"
    result = sorted(pilot.glob("*/rgb.png"))
    if len(result) != 4:
        raise ValueError("Expected four admitted decorative pilot images")
    for family in ("offset-balcony", "split-portal"):
        for palette in ("wood", "mortar"):
            for light in ("noon", "dusk"):
                result.append(curriculum / f"grid-{family}-{palette}-high-right-{light}" / "rgb.png")
    if all_heldout:
        for family in ("offset-balcony", "split-portal"):
            result.extend(sorted(curriculum.glob(f"grid-{family}-*/rgb.png")))
        result = list(dict.fromkeys(result))
        if len(result) != 52:
            raise ValueError("Expected 48 curriculum and four pilot frames")
    return result


def build(job):
    import cv2
    from engine.floating import build as predict
    cv2.setNumThreads(1)
    source, out = job
    key = source.parent.name
    checksum = digest(source)
    target = out / key
    proof = target / "baseline.json"
    if proof.exists():
        row = read(proof)
        if row["source_sha256"] != checksum or digest(target / "reconstruction.zip") != row["pack_sha256"]:
            raise ValueError(f"Changed baseline or image {key}")
        return row
    assembly = predict(source, target)
    row = dict(id=key, source_sha256=checksum, exported=assembly["size"],
               pack_sha256=digest(target / "reconstruction.zip"), assembly_sha256=digest(target / "assembly.json"),
               charts_sha256=digest(target / "oriented-charts.json"), planes_sha256=digest(target / "source-handoff/surfaces.json"))
    save(proof, row)
    print(key, row["exported"], flush=True)
    return row


def audit_changes(evidence, metrics, labels, owners, states, before, after):
    import numpy as np
    from benchmark.front100_grid_match_provenance import face_overlap, owner_counts
    from benchmark.relative_face_scoring import _yaw
    if metrics["registration_status"] != "resolved":
        return
    faces = {f["id"]: f for f in labels["faces"]}
    for change in evidence["changed"]:
        point = tuple(a+b for a, b in zip(_yaw(change["xyz"], metrics["yaw_quarters"]), metrics["translation"]))
        truth = states.get(point)
        checks = []
        for side, coords in change["source_quads"].items():
            quad = np.asarray(coords)
            counts = owner_counts(quad, owners)
            compatible = [fid for fid in counts if fid and tuple(faces[fid]["xyz_world"]) == point]
            iou = max((face_overlap(quad, faces[fid])[0] for fid in compatible), default=0.)
            fraction = sum(counts[fid] for fid in compatible) / max(1, sum(counts.values()))
            checks.append(dict(side=side, pixel_share=fraction, face_iou=iou))
        change.update(registered=point, truth=truth, was_correct=truth is not None and before[point]==truth,
                      now_correct=truth is not None and after[point]==truth, first_hit=checks,
                      strongly_supported=any(c["pixel_share"] >= .5 and c["face_iou"] >= .5 for c in checks))


def summarize(rows):
    from collections import Counter
    from benchmark.typed_structures import overlap, pooled_scores
    result = {}
    for cohort in sorted({r["cohort"] for r in rows}):
        cases = [r for r in rows if r["cohort"] == cohort]
        arms = {}
        for arm in ("ordinary", "exposure", "atlas"):
            count = [r["scores"][arm] for r in cases]
            geometry = pooled_scores([r["geometry"] for r in count])
            typed = pooled_scores([r["scores"] for r in count])
            states = {}
            for mode, key in (("strict", "correct"), ("facade", "facade_correct")):
                correct = sum(r["exact_states"][key] for r in count)
                g = geometry[mode]
                mismatch = g["correct"] - correct
                states[mode] = overlap(correct, g["missed"] + mismatch, g["extras"] + mismatch)
            arms[arm] = dict(geometry=geometry, typed=typed, states=states)
        changes = [c for r in cases for c in r["evidence"]["changed"]]
        result[cohort] = dict(frames=len(cases), structural_families=len({r["family"] for r in cases}),
                              exports=sum(r["source_build"]["exported"] for r in cases),
                              registration=Counter(r["scores"]["ordinary"]["registration_status"] for r in cases),
                              eligible=sum(r["evidence"]["eligible_positions"] for r in cases),
                              state_changes=len(changes), arms=arms,
                              strong_state_gains=sum(c.get("strongly_supported", False) and c["now_correct"]
                                                     and not c["was_correct"] for c in changes),
                              strict_delta={a: {k: {t: sum(r["delta"][a][k][t] for r in cases)
                                                    for t in ("gained", "lost")} for k in ("id", "state")}
                                            for a in ("exposure", "atlas")})
    return result


def score(job):
    import numpy as np
    from PIL import Image
    from benchmark.expanded_scores import load_reference
    from benchmark.floating_expanded_run import score_export
    from benchmark.floating_state_atlas_probe import default_state
    from benchmark.relative_face_scoring import _yaw
    from benchmark.state_atlas_source import read_states, source_states, state_pack
    from benchmark.state_face_atlas import state_name
    from training.decorative_labels import properties_for

    source, out = job
    key, target = source.parent.name, out / source.parent.name
    proof = read(target / "baseline.json")
    for name, field in (("reconstruction.zip", "pack_sha256"), ("assembly.json", "assembly_sha256"),
                        ("oriented-charts.json", "charts_sha256"), ("source-handoff/surfaces.json", "planes_sha256")):
        if digest(target / name) != proof[field]:
            raise ValueError("Changed baseline receipt for " + key)
    if digest(source) != proof["source_sha256"]:
        raise ValueError(f"Changed RGB for {key}")
    assembly = read(target / "assembly.json")
    original = read_states(target / "reconstruction.zip")
    with Image.open(source) as native:
        fallback, candidate, evidence = source_states(read(target / "oriented-charts.json")["charts"], assembly,
                                                     original, np.asarray(native.convert("RGB")),
                                                     read(target / "source-handoff/surfaces.json")["planes"])
    stage = target / "material"
    stage.mkdir(exist_ok=True)
    for name, cells in (("exposure", fallback), ("atlas", candidate)):
        state_pack(stage / (name + ".zip"), cells)
    # References are opened only after both prediction packs have been written and decoded.
    info = read(source.parent / "frame.json")
    expected = {n: info["files"][n] for n in ("camera.json", "labels.json", "labels.npz")}
    entry = dict(id=key, frame=str(source.parent), rgb_sha256=proof["source_sha256"], reference_sha256=expected,
                 variants=dict(original=dict(source_sha256=proof["source_sha256"])))
    truth = load_reference(entry)
    labels = read(source.parent / "labels.json")
    states = {tuple(b["xyz_world"]): state_name(b["block_id"], properties_for(b))
              for b in labels["blocks"]}
    scores = {}
    writes = {}
    for arm, path in (("ordinary", target / "reconstruction.zip"), ("exposure", stage / "exposure.zip"),
                      ("atlas", stage / "atlas.zip")):
        metrics, _ = score_export(entry, path, assembly, reference=truth)
        scores[arm] = metrics
        actual = read_states(path)
        if actual.keys() != original.keys():
            raise ValueError("Material replay moved positions")
        registered = {}
        if metrics["registration_status"] == "resolved":
            yaw = metrics["yaw_quarters"]
            for pos, state in actual.items():
                loc = tuple(v + o for v, o in zip(_yaw(pos, yaw), metrics["translation"]))
                stable = default_state(state)
                if yaw % 2 and "[axis=" in stable:
                    stable = stable.replace("axis=x", "axis=?").replace("axis=z", "axis=x").replace("axis=?", "axis=z")
                registered[loc] = stable
        writes[arm] = registered
        correct = sum(states.get(p) == s for p, s in registered.items())
        required = sum(states.get(p) == s and p not in truth.optional for p, s in registered.items())
        metrics["exact_states"] = dict(correct=correct, facade_correct=required)
    if any(scores["ordinary"]["geometry"] != row["geometry"] or scores["ordinary"]["translation"] != row["translation"]
           for row in scores.values()):
        raise ValueError("Geometry or registration changed")
    if evidence["changed"]:
        with np.load(source.parent / "labels.npz", allow_pickle=False) as raster:
            audit_changes(evidence, scores["atlas"], labels, raster["face_id"], states, writes["exposure"], writes["atlas"])
    deltas = {}
    for arm in ("exposure", "atlas"):
        a, b = writes["ordinary"], writes[arm]
        deltas[arm] = {}
        for label in ("state", "id"):
            key_for = (lambda s: s.partition("[")[0]) if label == "id" else str
            good_a = {p for p in a.keys() & states.keys() if key_for(a[p]) == key_for(states[p])}
            good_b = {p for p in b.keys() & states.keys() if key_for(b[p]) == key_for(states[p])}
            deltas[arm][label] = dict(gained=len(good_b-good_a), lost=len(good_a-good_b))
    row = dict(id=key, cohort="curriculum" if key.startswith("grid-") else "pilot", split=info["split"],
               family=info["family"], source_build=proof, evidence=evidence, scores=scores, delta=deltas)
    save(stage / "score.json", row)
    print(key, "source candidates", evidence["eligible_positions"], "changes", len(evidence["changed"]), flush=True)
    return row


def score_after_build(job):
    from time import monotonic, sleep
    source, out = job
    receipt = out / source.parent.name / "baseline.json"
    end = monotonic() + 900
    while not receipt.exists():
        if monotonic() >= end:
            raise TimeoutError(f"Baseline did not finish for {source}")
        sleep(1)
    return score(job)

def collect(job):
    from engine.floating_fields import verify_fields
    source, out = job
    directory = out / source.parent.name
    row = read(directory / "material/score.json")
    if digest(source) != row["source_build"]["source_sha256"]:
        raise ValueError("Source image changed after score")
    fields = verify_fields(directory / "fields", row["source_build"]["source_sha256"])
    row["fields"] = read(fields / "receipt.json")
    for arm, path in (("ordinary", directory / "reconstruction.zip"), ("exposure", directory / "material/exposure.zip"),
                      ("atlas", directory / "material/atlas.zip")):
        if digest(path) != row["scores"][arm]["pack_sha256"]:
            raise ValueError(f"Changed scored pack for {source.parent.name}: {arm}")
    return row

def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("build", "score", "collect"))
    parser.add_argument("fixture_root", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--all-heldout", action="store_true", help="Add every held-out curriculum palette and angle")
    parser.add_argument("--follow-build", action="store_true", help="Wait for atomically published baseline receipts while scoring")
    args = parser.parse_args()
    work = [(source, args.out) for source in cases(args.fixture_root, all_heldout=args.all_heldout)]
    run = build if args.action == "build" else (score_after_build if args.follow_build else score)
    if args.action == "collect":
        run = collect
    with ProcessPoolExecutor(args.workers) as pool:
        rows = list(pool.map(run, work))
    save(args.out / (args.action + ".json.gz"), rows)
    if args.action in ("score", "collect"):
        save(args.out / "summary.json", summarize(rows))


if __name__ == "__main__":
    main()
