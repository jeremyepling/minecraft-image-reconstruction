# Source-local plane join experiments

**Decision.** Keep `experiment/floating-local-plane-joins` experimental. The reference audit found 900 primary missed blocks had a credible native grid only outside the ordinary selected component. This experiment tested how much could be recovered while leaving the photographed grid cells unchanged.

| Run | Strict correct / missed / extra | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Visible wall faces matched |
| --- | ---: | ---: | ---: | ---: |
| Expanded Split-Border, 23 distinct layouts | 1,491 / 3,905 / 1,156 | 37.08% / 38.33% | 14.55% / 15.18% | 1,094 / 4,859 |
| Locally corroborated plane joins | 1,491 / 3,905 / 1,156 | 37.08% / 38.33% | 14.55% / 15.18% | 1,094 / 4,859 |
| 5 px maximum corner tolerance | 1,542 / 3,854 / 1,182 | 37.98% / 39.26% | 14.85% / 15.49% | 1,141 / 4,859 |

The local rule requires reciprocal agreement between the two fitted wall grids near the seam, compatible signed wall normals and depths, and atlas support on each side. It adds no joins with the ordinary charts or after substituting independently fitted folded-pixel charts. The corner-distance sensitivity test raises the existing 2.5 px tolerance to 5 px, retaining the existing cell-size constraint. The affected cases gain 27 correct with 0 extras on Twinspire 1, 6 with 4 extras on Arcade 3, and 18 with 22 extras on Terrace 2. Keep extra edge tolerance behind an experiment until it can generalize to separate layouts and reliably distinguish an actual corner from an unrelated nearby edge.

The runner accepts the saved baseline or a source-only chart variant through `--input` and writes a private directory below `--out`. Use `--mode local-plane` or `--mode wide-edge`. Run `python -m benchmark.floating_local_plane_joins --help` for the atlas and source-handoff contract. [Implementation](../../floating_local_plane_joins.py)
