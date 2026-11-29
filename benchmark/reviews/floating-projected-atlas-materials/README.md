# Projected atlas material agreement

After placing the visible wall cells, the material pass samples an atlas candidate through the same native screenshot locations as the photographed crop. It compares a grayscale score with an exposure-adjusted RGB score among textures compatible with a wall face. Both have to prefer the same replacement. The exposure-adjusted score must lead the next distinct ID by at least 0.10. A current ID compatible with the winning texture keeps its identity.

The ranker uses the frozen Java 26.3 atlas and placement index. It needs at least an eight-pixel shortest edge and 90% coverage by the predicted visible surface. It reads only existing selected wall cells. The exported coordinates, chart origins, and whether a cell came from an already verified read stay fixed. The ordinary trace records eligible and changed counts in `assembly.json`.

The trace includes changed coordinates and each before/after ID. The review exporter checks the original ID against the owning source chart and the replacement against the decoded pack. An ordinary Water Tower 012 noon build generated review data for all 216 material substitutions and reproduced the previous decoded pack and scores.

On exact reference crops from Front 100 noon, projected exposure ranked 3,683 of 4,528 IDs correctly, compared with 3,395 for the earlier atlas ranker. The exact-crop test isolates material discrimination. The end-to-end tests below instead used source-estimated crops, the existing guarded placements, and the decoded output pack. Requiring agreement preserved most of the gains from the exposure-only score while limiting losses from 980 to 48. [Ablations, fixed-output replays, and labeled Water Tower 012](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/c596861/benchmark/reviews/floating-atlas-and-corner-checks)

The production pass reproduced the paired material replay on 392 saved handoffs. The same ordinary build starting from the screenshots and pinned vision fields matched on four controls, including the 182-block coplanar Gabled Hall recovery. [Verification](verification.json.gz)

## Floating branch scorecard

The previous baseline is guarded coplanar placement at `a53f2c9`. All rows use the same decoded coordinates before and after the new material pass. 8,004 of the 8,345 exact ID gains had majority first-hit photo support and projected face IoU of at least 0.50. Twenty-three of the 48 losses had the same support.

| Matched cohort | Position + material F1 before strict / facade | Position + material F1 after strict / facade | Exact IDs gained / lost |
| --- | ---: | ---: | ---: |
| Front 100 noon | 34.21% / 36.03% | 36.31% / 38.23% | 2,084 / 14 |
| Front 100 morning | 18.66% / 19.61% | 20.46% / 21.51% | 1,874 / 17 |
| Front 100 afternoon | 25.23% / 26.55% | 29.43% / 30.97% | 4,234 / 10 |
| Distinct layouts, 23 | 19.95% / 20.82% | 21.93% / 22.89% | 80 / 1 |
| Additional angles and palettes, 69 | 24.62% / 27.08% | 25.16% / 27.68% | 73 / 6 |
| All 392 | 25.81% / 27.20% | 28.41% / 29.94% | 8,345 / 48 |

Placement F1 on Front 100 noon is **41.16% strict / 43.33% facade**, with **40,763 correct / 100,809 missed / 15,719 extras**. The pooled 392 placement figures are **38.14% / 40.14%**, with **121,504 correct / 325,700 missed / 68,471 extras**. Decorated noon was unmeasured.
