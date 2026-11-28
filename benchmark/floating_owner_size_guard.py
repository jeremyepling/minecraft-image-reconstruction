"""Compare native whole-sprite evidence at two pitches on identical owner pixels."""

import numpy as np

from benchmark.full_block_lattice import verify_sprite
from engine.geometry import UNIT, project


def scale_evidence(chart, rgb):
    allowed = set(map(tuple, chart['export_uv'])) if 'export_uv' in chart else None
    cells = sorted({(c['u'], c['v']) for c in chart['cells']
                    if allowed is None or (c['u'], c['v']) in allowed})
    indices = np.linspace(0, len(cells) - 1, min(40, len(cells)), dtype=int)
    transform = np.asarray(chart['H'])
    quad = UNIT[[3, 2, 1, 0]]
    whole_scores, quarter_scores, repeated_tiles = [], [], 0
    for i in indices:
        origin = np.asarray(cells[i])
        corners = project(transform, origin + quad)
        if not (np.isfinite(corners).all() and np.all(corners >= 0)
                and np.all(corners < rgb.shape[1::-1])):
            continue
        full = verify_sprite(rgb, corners)
        quarters = [verify_sprite(rgb, project(transform, origin + (offset + quad) / 2))
                    for offset in UNIT]
        repeated_tiles += sum(hit is not None for hit in quarters) >= 3
        whole_scores.append(full[2] if full else 0.)
        quarter_scores.append(np.mean([hit[2] if hit else 0. for hit in quarters]))
    n = len(whole_scores)
    whole = float(np.mean(whole_scores)) if n else 0.
    quarters = float(np.mean(quarter_scores)) if n else 0.
    hits = int(np.count_nonzero(whole_scores))
    return dict(tested=n, whole_hits=hits, whole_mean=whole, quarters_mean=quarters,
                repeated_tiles=repeated_tiles,
                accepted=bool(n >= 4 and hits >= max(4, n / 3) and whole >= quarters + .10
                              and repeated_tiles < max(3, n / 4)))
