# V1 learning validation

The capture plan stayed at SHA-256 `d832194e75b82641fdaf4cbe2e9be79b01d6cbeb0cf6396b44f8b8e5e8912644`. The pilot selection froze after 2,842 independently verified frames, or 10.28% of the plan. Those frames contain 2,170 train images and 672 validation images. The recorded 192-image pilot has 144 train and 48 validation images from 121 layouts and all 40 development families. The smaller check used 24 walls sampled across the three measurement categories. [Snapshot audit](pilot-capture-audit.json) · [Pilot selection](pilot-selection.json)

## Source measurements and targets

The original implementation already used screenshot RGB, whole-image context, a wall crop, native-size chips, family splits, and the common assembler. The pilot uses the incumbent's actual screenshot-derived masks in training and inference. It keeps the four 32 × 32 chips as exact native texels and uses integer pixel-edge anchors for crop, padding and target projection. The four review panels use real low-contrast, mortar, oblique and decorative examples. Pink outlines show the screenshot-only support channel. Green grid lines and the occupancy map visualize supervision. The stored model input tensors and independent screenshot-only recomputations matched byte for byte. [Native preprocessing review](pilot-native-wall-preprocessing.jpg) · [Coordinates and hashes](pilot-native-wall-preprocessing.json)

The pilot marks a first hit on the wall plane as occupied, a ray clear through the plane as known empty, and nearer occlusion or unclear support as unknown. Unknowns carry no occupancy loss. Of the 3,166 prepared walls, 40 had competing plane evidence and were excluded from single-target dimensions. Twenty-nine of those exposed distinct plausible extents. A source-only prediction check on eight validation views blocked camera, readback, native target and training-cache files. No attempted reads triggered the guard. [Packed-data audit](pilot-packed-audit.json) · [Predictor input audit](pilot-predictor-input-audit.json)

| Screenshot-only incumbent measurements | Train wall masks | Validation wall masks |
| --- | ---: | ---: |
| Neither axis | 1,340 | 760 |
| One axis | 69 | 24 |
| Both axes | 799 | 253 |

A populated Appearance Grid chart can recover both axes after the raw Block Counter had left measurements blank. The completed handoff recovered 591 additional two-axis charts in this cohort, including 161 on validation. The pilot targets 55% neither-axis, 20% one-axis and 25% both-axis training draws, with uniform family weighting within each category. Its primary proposal is eligible only where Appearance Grid has neither axis. Alternate integer dimensions and their relative scores are diagnostic metadata. The baseline chart and export remain available to the assembler.

## Tiny overfit

The final run trained on 24 source-derived wall masks, including 10 neither-axis, five one-axis and nine both-axis examples. It recovered all 24 widths and heights exactly. Median corner reprojection error was 0.0094 native pixels. Occupancy precision and recall were 99.93% and 99.94% on known raster positions. On the reference-aligned grid, cell precision and recall were 100% and 95.31%, with 325 hits, zero extras and 16 misses. The RTX 4080 used 50.5 MB peak allocated VRAM over 7.62 seconds. This checks connectivity of the labels, coordinates, losses and optimizer. The family-validation fit measures transfer. [Per-objective losses and selected wall targets](pilot-overfit.json)

## Disjoint learning diagnostics

The primary pilot used fresh seeded weights, all 192 frozen source packets and 30 epochs. It took 135.1 seconds on the RTX 4080, with 143.6 MB peak allocated VRAM and 161.5 MB reserved. The optimizer processed 64,950 wall draws at 621 draws per second over its 104.5 seconds of updates. The receipt includes each objective's train and validation losses, the actual category draws, projected errors, known-pixel precision and recall, and confidence reliability. Geometry measurements nominated epochs 20 and 25 for common-assembler comparison. [Fit and checkpoint receipt](pilot-fit.json)

Epoch 25 had the best local validation proxy. The occupancy columns hold the reference grid fixed to isolate occupancy from the separate alignment and count errors.

| Incumbent axes | Valid validation walls | Exact W / H / both | Joint top five | Median corner error | Known-cell precision / recall |
| --- | ---: | ---: | ---: | ---: | ---: |
| Neither | 392 | 118 / 200 / 52 | 180 | 17.98 px | 93.89% / 89.53% |
| One | 16 | 7 / 6 / 2 | 8 | 16.06 px | 96.20% / 93.83% |
| Both | 211 | 74 / 69 / 28 | 81 | 25.97 px | 88.52% / 94.02% |

On the previously uncounted Split Doorway wall, the measured target is 7 × 7 with 26 photographed cells. Epoch 25 offered a 6 × 5 grid with 12 cells and 38.4 px mean corner error. This illustrates how a reader with good grid-aligned occupancy can still send the wrong geometry to the assembler. [Failure overlay](pilot-wall-alignment.jpg) · [Frame and grid provenance](pilot-wall-alignment.json)

## Validation reconstruction decision

Both shortlisted checkpoints and five confidence gates per checkpoint went through the same 48-view assembler comparison. The best reconstruction-ranked diagnostic was epoch 25 at confidence 0.80. It offered four walls and got one pair of dimensions exactly right. Two offered cells reached 0.80 projected face IoU. The atlas filter retained neither, and the decoded build tied Appearance Grid. With the confidence gate removed, epoch 25 added three correct positions with zero extras and zero newly exact IDs. Epoch 20 offered the most photographed matches, with 19 full-cube and five decorative faces. Those charts had zero verified atlas exemplars and every matching cell was dropped before assembly. [Checkpoint selection and all gates](pilot-validation-selection.json) · [Atlas drop trace](pilot-atlas-drop-trace.json)

The source ruler gained 38 correct positions and lost seven, all on neighboring incumbent charts. It added 30 extras and had two fewer exact IDs. Its position F1 rose while its position-plus-ID F1 fell. No learned gate justified a release freeze. Keep the experiment on its feature branch and finish capture separately. The sealed test was unopened.

The two CPU-only preparation windows added 2,150 valid captures to the snapshot. The subsequent independent audit verified all 4,992 canonical frames, with 3,888 train, 1,104 validation and zero test. Capture occupied 11.45 GB including attempt evidence at this checkpoint. The next standalone capture run continues the original frozen plan. [Capture report](pilot-capture-4992-report.json) · [Independent capture audit](pilot-capture-4992-audit.json)

### Floating branch scorecard

The following rows compare the learned diagnostic on the same 48 development-validation images against integration revision `58bab0d`. The full-cube and decorated rows report the incumbent and learned result, which were identical. The per-family and axis-category outcomes are in the matched score receipt. [Best same-assembler replay](pilot-best-assembler-summary.json)

| Cohort and method | Strict / facade placement F1 | Strict / facade position + ID F1 | Correct / missed / extra |
| --- | ---: | ---: | ---: |
| 48 views · Appearance Grid | 21.00% / 21.99% | 10.19% / 10.68% | 1,940 / 11,363 / 3,234 |
| 48 views · learned diagnostic | 21.00% / 21.99% | 10.19% / 10.68% | 1,940 / 11,363 / 3,234 |
| 48 views · source ruler | 21.26% / 22.27% | 10.13% / 10.62% | 1,971 / 11,332 / 3,264 |
| 33 full cube · incumbent and learned | 21.54% / 22.82% | 9.62% / 10.16% | 1,088 / 6,993 / 932 |
| 15 decorated · incumbent and learned | 20.34% / 21.01% | 10.86% / 11.30% | 852 / 4,370 / 2,302 |

On the three matched Front 100 full-cube regression views, epoch 25 with the validation-fixed 0.80 gate made zero offers. Appearance Grid and the reader both measured 57.81% / 63.00% placement and 55.52% / 60.50% position-plus-ID F1, with 1,310 correct, 1,903 missed and nine extra blocks. The source ruler gained four correct positions and four exact IDs with zero new extras. [Front 100 replay](pilot-front100-regression.json)
