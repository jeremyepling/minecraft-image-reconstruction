"""Read-back trace of the native face owner, chart, joined component and exported position."""
import argparse
import json
from collections import Counter
from pathlib import Path

import cv2
import numpy as np

from benchmark.expanded_baseline import digest, read, save
from benchmark.typed_structures import pooled_scores
from benchmark.front100_perfect_grid_origin import CASES, chart_support
from benchmark.floating_package_rechecks import native_mask
from benchmark.expanded_wall_rulers import SAMPLES
from benchmark.shared_corner_rows import sample
from benchmark.mask_blocks import decoded_pack
from benchmark.relative_face_scoring import _yaw
from engine.geometry import UNIT, project


def face_footprint(chart, cell, face_map, by_face):
    """Compare the full projected cell to the first-hit face at its native center."""
    uv = np.array([cell["u"], cell["v"]])
    h = np.asarray(chart["H"])
    center = np.floor(project(h, uv+.5)).astype(int)
    x,y = center
    if not (0 <= x < face_map.shape[1] and 0 <= y < face_map.shape[0]):
        return None, 0.
    face = by_face.get(int(face_map[y,x]))
    if not face:
        return None, 0.
    quad = project(h, uv+UNIT).astype(np.float32)
    truth = np.asarray(face["corners_px"], dtype=np.float32)
    intersection = cv2.intersectConvexConvex(quad, truth)[0]
    union = cv2.contourArea(quad) + cv2.contourArea(truth) - intersection
    return face, float(intersection/union) if union > 0 else 0.


def audit_arm(folder, active, face_map, by_face, truth):
    row = read(folder/"case.json")
    score = row["score"]
    assembly = read(folder/"assembly.json")
    aligned = {tuple(r[:3]):r[3] for r in read(folder/"aligned-placements.json.gz")}
    by_local = decoded_pack(folder/"reconstruction.zip")
    mobile = read(folder/"surfaces.json")["surfaces"]
    charts = read(folder/"oriented-charts.json")["charts"]
    lattice = read(folder/"lattice.json") if (folder/"lattice.json").is_file() else {}
    exact = {tuple(a["uv"]):tuple(a["world"]) for a in lattice.get("visible_owners", [])}
    members = {(owner["chart"], tuple(owner["uv"])):owner for surface in mobile
               for owner in surface["exports"]["Candidate"]["cells"]}
    chart_audit = []
    world_sites = {}
    for chart in charts:
        chart_id = chart["id"]
        exported_uv = set(map(tuple,chart["export_uv"])) if "export_uv" in chart else None
        measures = Counter()
        for cell in chart["cells"]:
            uv = cell["u"],cell["v"]
            face, iou = face_footprint(chart, cell, face_map, by_face)
            geometric = exact.get(uv) if chart_id == active else None
            if geometric is None and face is not None and iou >= .8:
                geometric = tuple(face["xyz_world"])
            measures["cells"] += 1
            measures["center_hits_visible_face"] += int(face is not None)
            measures["center_face_iou_at_least_80pct"] += int(iou >= .8)
            measures["exact_lattice_visible_owners"] += int(chart_id == active and uv in exact)
            if exported_uv is not None and uv not in exported_uv:
                measures["vetoed"] += 1
            owner = members.get((chart_id,uv))
            if not owner:
                continue
            local = tuple(owner["xyz"])
            world = tuple(n+d for n,d in zip(_yaw(local,score["yaw_quarters"]), score["translation"], strict=True))
            if world in world_sites or by_local[local] != owner["block"] or aligned[world] != owner["block"]:
                raise ValueError("Decoded cell owner differs from portable source evidence")
            world_sites[world] = dict(chart=chart_id, uv=list(uv), local=list(local), block=owner["block"],
                                      center_owner=face["xyz_world"] if face is not None else None,
                                      projected_face_iou=round(iou,6),
                                      native_lattice_owner=list(exact[uv]) if chart_id==active and uv in exact else None)
            measures["exported"] += 1
            measures["landed_on_visible_target"] += int(world in truth)
            measures["landed_on_center_owner"] += int(face is not None and world == tuple(face["xyz_world"]))
            measures["landed_on_matched_footprint_owner"] += int(world == geometric)
            measures["exact_lattice_owner_landed_on_own_world_cell"] += int(chart_id == active and exact.get(uv) == world)
        chart_audit.append(dict(id=chart_id, selected=chart_id in assembly["selected"],
                                selected_origin=assembly["selected_origins"].get(chart_id), **measures))
    if set(aligned) != set(world_sites):
        raise ValueError("Unattributed world sites in exported pack")
    return (dict(source_chart_count=len(read(folder/"charts.json")["charts"]), charts=chart_audit,
                 joins=assembly["joins"], conflicts=assembly["conflicts"], selected=assembly["selected"],
                 yaw=score["yaw_quarters"], translation=score["translation"], scores=score["scores"],
                 native_owners_in_scope=len(exact), hashes=dict(pack=score["pack_sha256"],chart=row["charts_sha256"],
                 assembly=row["assembly_sha256"])), world_sites)


def occupancy_trace(baseline, products, cid, active, face_ids):
    """Compare actual pre-export decisions with the sampler's individual native guards."""
    src = baseline/"original"/cid
    chart = next(c for c in read(src/"charts.json")["charts"] if c["id"] == active)
    native = next(p for p in read(src/"source-handoff/surfaces.json")["planes"] if p["id"] == active)
    domain = chart_support(chart, native_mask(native, face_ids.shape[::-1]))
    full = products/"lattice-visible-cells/original"/cid
    ordinary = products/"lattice-owned/original"/cid
    eligible = read(full/"lattice.json")["visible_owners"]
    support = domain & np.isin(face_ids, [f["face_id"] for f in eligible])
    sampled = next(c for c in read(ordinary/"charts.json")["charts"] if c["id"] == active)
    selected = set((c["u"],c["v"]) for c in sampled["cells"])
    h = np.asarray(sampled["H"])
    rows=[]
    for f in eligible:
        uv = np.asarray(f["uv"])
        quad = project(h, uv+UNIT)
        length = float(np.linalg.norm(quad - np.roll(quad,1,axis=0),axis=1).min())
        votes = sample(support,project(h,uv+SAMPLES),1)
        center = bool(sample(support,project(h,uv+.5),1))
        if center != bool(votes[3,3]):
            raise ValueError("Sampler's center votes disagree")
        coverage = float(votes.mean())
        kept = center and coverage >= .78 and length >= 3.5
        if kept != (tuple(uv) in selected):
            raise ValueError("Reconstructed occupancy guard differs from sampled chart")
        rows.append(dict(f, projected_min_edge_pixels=length, coverage=coverage,
                         native_center_supported=center, kept=kept))
    return dict(owners=rows, retained=len(selected), missed=sum(not r["kept"] for r in rows),
                missing_center=sum(not r["native_center_supported"] for r in rows),
                center_passed_but_coverage_failed=sum(r["native_center_supported"] and r["coverage"]<.78 for r in rows),
                insufficient_size=sum(r["projected_min_edge_pixels"]<3.5 for r in rows))


def differences(a, b, truth, active):
    changes=[]
    counts=Counter()
    for world in sorted(a.keys() | b.keys()):
        before, after = a.get(world),b.get(world)
        old = before["block"] if before else None
        new = after["block"] if after else None
        if old == new:
            continue
        expected = truth.get(world)
        if before and after:
            kind = "id_change_at_kept_position"
        elif after:
            kind = "correct_gained" if expected else "extra_added"
        else:
            kind = "correct_lost" if expected else "extra_removed"
        counts[kind] += 1
        if old == expected and expected and new != expected:
            counts["exact_id_lost"] += 1
        if new == expected and expected and old != expected:
            counts["exact_id_gained"] += 1
        if any(cell and cell["chart"] != active for cell in (before,after)):
            counts["changes_with_unrelated_export_owner"] += 1
        changes.append(dict(world=list(world), kind=kind, visible_id=expected, before=before, after=after))
    return dict(counts=counts, changed_sites=changes)


def run(fixtures, baseline, products):
    known = read(products/"eligibility.json")
    if len([e for e in known["cases"] if e["active"]]) != 2:
        raise ValueError("Unexpected cohort gate")
    arms = sorted(p.name for p in products.iterdir() if (p/"fixtures.json").is_file())
    rows={}
    for e in read(fixtures)["cases"]:
        cid=e["id"]
        if cid not in CASES:
            continue
        active=CASES[cid]
        frame=Path(e["frame"])
        labels=read(frame/"labels.json")
        truth={tuple(b["xyz_world"]):b["block_id"] for b in labels["blocks"]}
        by_face={f["id"]:f for f in labels["faces"]}
        with np.load(frame/"labels.npz") as evidence:
            face_map=evidence["face_id"]
        summaries={}
        worlds={}
        for arm,root in [("baseline",baseline)]+[(arm,products/arm) for arm in arms]:
            summaries[arm],worlds[arm]=audit_arm(root/"original"/cid,active,face_map,by_face,truth)
        comparisons = {}
        for arm in arms:
            comparisons["baseline_"+arm]=differences(worlds["baseline"],worlds[arm],truth,active)
        for before,after in [("identity","half"),("identity","origin"),("half","half-mask"),("origin","origin-mask"),
                             ("lattice","lattice-owned"),("lattice-owned","lattice-visible-cells"),
                             ("lattice-visible-cells","lattice-whole-visible-wall"),("identity","identity-55"),
                             ("lattice-owned","lattice-owned-55")]:
            if before in arms and after in arms:
                comparisons[before+"_"+after]=differences(worlds[before],worlds[after],truth,active)
        occupancy = occupancy_trace(baseline, products, cid, active, face_map)
        save(products/"trace"/(cid+".json"), dict(arms=summaries, paired_sites=comparisons, occupancy=occupancy))
        rows[cid]=dict(arms=summaries,paired_counts={k:v["counts"] for k,v in comparisons.items()},occupancy=occupancy)
    save(products/"trace-summary.json", rows)


def portable_summary(fixtures, baseline, products, destination):
    """Package only numeric results, hashes, ownership and gate decisions for Git."""
    cases = read(fixtures)["cases"]
    eligibility = read(products/"eligibility.json")
    if eligibility["fixtures_sha256"] != digest(fixtures):
        raise ValueError("Eligibility receipt belongs to a different cohort")
    traces = read(products/"trace-summary.json")
    arms = list(next(iter(traces.values()))["arms"])
    ordinary = {e["id"]: read(baseline/"original"/e["id"]/"case.json") for e in cases}
    summary = dict(fixture_sha256=digest(fixtures), replay_base="b7ce32d", integration="e5d37d6",
                   measured_baseline="b0b6e3b", dataset=cases[0]["dataset"],
                   dataset_manifest_sha256=cases[0]["dataset_manifest_sha256"], active=CASES,
                   eligibility=eligibility["cases"], measurements={}, arms={}, traces={})
    for arm in arms:
        scores = dict(ordinary)
        if arm != "baseline":
            for cid in CASES:
                scores[cid]=read(products/arm/"original"/cid/"case.json")
        def aggregate(cids):
            rows = [scores[c]["score"] for c in cids]
            return dict(placement=pooled_scores([r["geometry"] for r in rows]),
                        position_and_id=pooled_scores([r["scores"] for r in rows]))
        summary["arms"][arm] = dict(active_two=aggregate(CASES), pilot_twelve=aggregate(scores),
                                    changed={cid: dict(geometry=scores[cid]["score"]["geometry"],
                                    scores=scores[cid]["score"]["scores"]) for cid in CASES})
    for cid, trace in traces.items():
        measurement=read(products/"measure"/(cid+".json"))
        summary["measurements"][cid]={k:v for k,v in measurement.items() if k != "seam_edges"}
        # Each UV, owner, sampled area, and final position can be recovered in the full local trace.
        summary["traces"][cid] = trace
    destination.parent.mkdir(parents=True,exist_ok=True)
    destination.write_text(json.dumps(summary,indent=2,allow_nan=False)+"\n",encoding="utf-8")


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("fixtures","baseline","products"):
        p.add_argument("--"+key, type=Path, required=True)
    p.add_argument("--review-json", type=Path, help="Write numeric-only branch evidence")
    args=p.parse_args()
    run(args.fixtures,args.baseline,args.products)
    if args.review_json:
        portable_summary(args.fixtures,args.baseline,args.products,args.review_json)
