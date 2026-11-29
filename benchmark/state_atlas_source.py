"""Apply stateful full-cube hypotheses to detected chart cells with a sparse Java pack readback."""
from collections import defaultdict
import gzip
from io import BytesIO
from unittest.mock import patch
from zipfile import ZIP_DEFLATED, ZipFile

import numpy as np

from benchmark.floating_atlas_face_exposure import source_gain
from benchmark.floating_package_rechecks import native_mask
from benchmark.floating_state_atlas_probe import default_state, rank_states, sample_face
from benchmark.mobile_surface_evidence import parent
from benchmark.relative_face_assembly import axis_vector
from benchmark.state_face_atlas import state_name
from engine import floating_atlas_material as material
from engine.export import JAVA_26_3_FORMAT, write_pack
from engine.geometry import UNIT, project
from engine.nbt import read_nbt
from training.decorative_labels import NORMALS
from training.front_structures import member, template


def exposure_fallback(charts, assembly, original, rgb, planes):
    """Run the previous normalization challenger on abstentions in its real consumer."""
    pre = dict(original)
    approved = {}
    for x, y, z, before, after in assembly["projected_material"]["assignments"]:
        pos = (x, y, z)
        if pre[pos] != after:
            raise ValueError("Assembly material provenance differs from decoded baseline")
        approved[pos], pre[pos] = after, before
    main = dict(origins=assembly["selected_origins"], blocks=dict(pre))
    votes = []
    ordinary = material._agreement

    def collect(crop, mask, h, current, bank):
        accepted = ordinary(crop, mask, h, current, bank)
        votes.append((crop, mask, accepted))
        return accepted

    with patch.object(material, "_agreement", collect):
        audit = material.reassign(charts, main, rgb, planes)
    if main["blocks"] != original or audit != assembly["projected_material"]:
        raise ValueError("Material replay disagrees with baseline")
    idx = np.linspace(0, len(votes)-1, min(len(votes), 64), dtype=int)
    gain = source_gain((votes[i][0], votes[i][1]) for i in idx)
    choices = iter(votes)

    def on_abstain(crop, mask, h, current, bank):
        accepted = next(choices)[2]
        return accepted if accepted != current else ordinary(np.clip(crop * gain, 0, 255), mask, h, current, bank)

    main["blocks"] = pre
    with patch.object(material, "_agreement", on_abstain):
        material.reassign(charts, main, rgb, planes)
    if any(main["blocks"][p] != block for p, block in approved.items()):
        raise ValueError("Exposure fallback overwrote an accepted substitution")
    return main["blocks"], approved, gain.tolist()


def source_faces(charts, origins, blocks, rgb, planes):
    by_plane = {p["id"]: p for p in planes if p.get("support")}
    by_pos = defaultdict(dict)
    masks = {}
    for chart in sorted(charts, key=lambda c: -c.get("confidence", 0.)):
        cid = chart["id"]
        plane_id = parent(cid)
        if cid not in origins or plane_id not in by_plane:
            continue
        if plane_id not in masks:
            masks[plane_id] = native_mask(by_plane[plane_id], rgb.shape[1::-1])
        mask = masks[plane_id]
        u, v = (axis_vector(c) for c in chart["axes"])
        normal = axis_vector(chart["normal_axis"])
        direction = next(s for s, n in NORMALS.items() if np.array_equal(n, normal))
        corner = np.maximum(0, normal) - np.minimum(0, u) - np.minimum(0, v)
        local = corner + UNIT[:, :1]*u + UNIT[:, 1:]*v
        base = np.asarray(origins[cid]) - corner
        allowed = set(map(tuple, chart["export_uv"])) if "export_uv" in chart else None
        for cell in chart["cells"]:
            a, b = cell["u"], cell["v"]
            pos = tuple((base + a*u + b*v).tolist())
            if ((allowed is not None and (a, b) not in allowed) or pos not in blocks
                    or direction in by_pos.get(pos, {})):
                continue
            h = np.asarray(chart["H"]) @ [[1, 0, a], [0, 1, b], [0, 0, 1]]
            quad = project(h, UNIT)
            if not np.isfinite(quad).all():
                continue
            face = dict(corners_px=quad, corners_world=local, id=True, direction=direction)
            sample = sample_face(face, dict(xyz_world=[0, 0, 0]), rgb, mask)
            if sample is not None:
                sample["source_quad"] = quad.tolist()
                by_pos[pos][direction] = sample
    return by_pos


def source_states(charts, assembly, original, rgb, planes):
    fallback, protected, gain = exposure_fallback(charts, assembly, original, rgb, planes)
    candidate = dict(fallback)
    evidence = []
    by_pos = source_faces(charts, assembly["selected_origins"], candidate, rgb, planes)
    for pos, by_direction in by_pos.items():
        scores = rank_states(list(by_direction.values()))
        # Source charts describe unit faces. Partial-block hypotheses require
        # source-derived partial bounds before they can become export candidates.
        full = {s: v for s, v in scores.items() if "_stairs[" not in s and "_slab[" not in s}
        if not full:
            continue
        if pos in protected:
            full = {s: v for s, v in full.items() if s.partition("[")[0] == protected[pos]}
        if not full:
            continue
        ranked = sorted(full, key=lambda k: -full[k])
        state = ranked[0]
        margin = full[state] - full[ranked[1]] if len(ranked) > 1 else 0.
        if (state == default_state(fallback[pos]) or "[axis=" not in state
                or full[state] < .58 or margin < .12):
            continue
        candidate[pos] = state
        evidence.append(dict(xyz=list(pos), before=fallback[pos], after=state, score=full[state],
                             margin=margin, sides=sorted(by_direction), protected=pos in protected,
                             source_quads={s: f["source_quad"] for s, f in by_direction.items()}))
    return fallback, candidate, dict(eligible_positions=len(by_pos), changed=evidence, source_gain=gain,
                                    original_substitutions=len(protected))


def parts(bundle):
    script = bundle.read("data/reconstruction/function/build.mcfunction").decode()
    for line in script.splitlines():
        if not line:
            continue
        place, kind, target, *offset = line.split()
        if (place, kind) != ("place", "template"):
            raise ValueError(f"Invalid template placement {line}")
        base = tuple(int(s.removeprefix("~") or "0") for s in offset)
        name = f"data/reconstruction/structure/{target.partition(':')[2]}.nbt"
        data = read_nbt(gzip.decompress(bundle.read(name)))
        yield name, base, data


def state_pack(path, blocks):
    """Use the ordinary tiler and the native fixture writer's checked 26.3 palette encoding."""
    tmp = BytesIO()
    write_pack(tmp, {p: s.partition("[")[0].removeprefix("minecraft:") for p, s in blocks.items()}, JAVA_26_3_FORMAT)
    with ZipFile(tmp) as base, ZipFile(path, "w", ZIP_DEFLATED) as out:
        for name in ("pack.mcmeta", "data/reconstruction/function/build.mcfunction"):
            member(out, name, base.read(name))
        for name, origin, data in parts(base):
            rows = []
            for b in data["blocks"]:
                pos = tuple(v + o for v, o in zip(b["pos"], origin))
                id_ = data["palette"][b["state"]]["id"]
                rows.append(dict(zip("xyz", pos), block_id=id_, state=blocks[pos]))
            payload, receipt = template(rows, data["DataVersion"])
            if receipt["origin_world"] != list(origin):
                raise ValueError("Changed sparse tile origin")
            member(out, name, payload)
    decoded = read_states(path)
    if decoded != blocks:
        raise ValueError("Decoded stateful sparse pack differs from predicted placements")


def read_states(path):
    result = {}
    with ZipFile(path) as bundle:
        for _, origin, data in parts(bundle):
            for b in data["blocks"]:
                p = tuple(v+o for v, o in zip(b["pos"], origin))
                state = data["palette"][b["state"]]
                if p in result:
                    raise ValueError("Overlapping sparse tiles")
                result[p] = state_name(state["id"], state.get("properties", {}))
    return result

