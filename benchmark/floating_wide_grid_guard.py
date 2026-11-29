"""Compare photographed supported cell footprints and existing chart attachments."""
import numpy as np
import cv2


def supported_cells(before, after):
    """Match each incumbent observed cell to a unique replacement in native pixels."""
    if not before["cells"]:
        return dict(original=0, preserved=0)
    cells = np.float64([[c["u"],c["v"]] for c in before["cells"]])
    offered = {(c["u"],c["v"]) for c in after["cells"]}
    H = np.asarray(before["H"],np.float64)
    T = np.linalg.solve(np.asarray(after["H"],np.float64),H)
    center = np.floor(cv2.perspectiveTransform((cells+.5)[:,None],T)[:,0]).astype(int)
    unit = np.float64([[0,0],[1,0],[1,1],[0,1]])
    polygons = cv2.perspectiveTransform((cells[:,None]+unit).reshape(-1,1,2),H).reshape(-1,4,2)
    candidates = cv2.perspectiveTransform((center[:,None]+unit).reshape(-1,1,2),np.asarray(after["H"])).reshape(-1,4,2)
    supported = set()
    for uv, a, b in zip(center, polygons.astype('f'), candidates.astype('f')):
        key = tuple(uv)
        if key in offered:
            area, _ = cv2.intersectConvexConvex(a,b)
            union = cv2.contourArea(a) + cv2.contourArea(b) - area
            if area >= .65*max(1,union):
                supported.add(key)
    return dict(original=len(cells), preserved=len(supported))


def stable_assembly(before, after, unchanged):
    selected = set(before["selected"])
    retained = selected <= set(after["selected"])
    def edges(r):
        return {tuple(sorted(j["chart_ids"])) for j in r["joins"] if set(j["chart_ids"]) <= selected}
    kept_edges = edges(before) <= edges(after)
    # Absolute local pack origin may move. Compare all unmodified chart origins
    # up to the same translation, and retain the orientation needed for export.
    fixed = sorted(selected.intersection(unchanged))
    shifts = set()
    if retained:
        for cid in fixed:
            a=np.asarray(before["selected_origins"][cid])
            b=np.asarray(after["selected_origins"][cid])
            shifts.add(tuple((b-a).tolist()))
    report = dict(selected_retained=retained, joins_retained=kept_edges,
                  relative_origins_retained=len(shifts)<=1, orientation_retained=before["orientation"]==after["orientation"])
    return report
