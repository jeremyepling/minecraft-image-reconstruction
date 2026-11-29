# Does a depth-guided wall refit transfer to other structures?

**Comparison complete. Jeremy has no action.** The frozen witness guard kept the ordinary pack on all 80 historical V1 exposures and all 42 external views. It accepted two of 85 fixed afternoon views. Observatory 036 removed 1,786 extras, gained 25 photographed placements and lost zero photographed placements. Water Tower 054 gained 158 photographed placements and lost 231. Larger chooser training sets also failed to beat the incumbent on the held-out afternoon families.

**Promotion.** Keep `d391937` as the integration baseline. Retain the DA3 local refit as an experimental proposal. Keep the trained chooser and calibrated signed displacements off the default path.

**Challenger changes.** We ran the existing DA3 local partitions on the current selected-wall orientation baseline. Four options passed through the same material matcher, component selection and decoded pack scorer. They used the incumbent, the partition with the original grid, calibrated signed depth with the original grid, and independently refitted child grids. The additional guard that preserves neighboring wall coordinates and IDs made identical selections. No predictor behavior from this branch landed on main.

**Next planned test.** Compare each refitted child's source-image full-face scale and supported footprint with the part of the incumbent it would replace. Preserve credible parent cells outside that area. Use Observatory 036 and Water Tower 054 as regression examples and verify any new rule on different families. The raw fit scores on these two examples were examined after their outcomes were known.

## Which layouts supplied independent evidence?

The 207 exposures represent 145 layouts. V1 contributed 20 non-Terrace layouts with four views apiece. Five layouts had appeared in the prior DA3 pilot. The 15 others supplied 60 exposures. Loading Dock and Switchback contributed four images across two additional structures. The external native captures contributed 38 distinct geometries. Across these 60 layouts, 25 had different decoded alternatives or orientation hints. The other 85 layouts are a separate Front afternoon lighting cohort, whose noon exposures had already been tested. These supplied changes on 57 more layouts, for 82 distinct disagreements overall. No scored cohort or training fold includes Terrace, Crane or the previously inspected Gabled Hall 080 afternoon view.

The Native Transfer archive screened 140 full-block native captures against earlier V1 and native geometry using a translation-, rotation- and reflection-invariant shape digest. The 12 previously sealed benchmark layouts were selected for supported historical camera estimates. For each of the 26 remaining geometries, this round picked the view with the smallest RGB SHA-256 regardless of its camera estimate. All selected RGB, pose and structure-readback files matched the archived hashes. The current first-hit renderer supplied the visible targets from each actual camera and readback. All 38 passed the 2% projected and visible whole-structure framing check. Four had empty Floating exports and remain in the score. These structures have historical evaluation provenance. V3 and Original-204 capture archives were unavailable locally.

## What the selected grids depict

![Observatory and Water Tower on matching source crops with local planes and incumbent and refitted grids](labeled/observatory-036-water-tower-054-depth-and-selected-grids.jpg)

The frozen guard needs at least 12 and 15% more confident, nonfallback, high-coverage cells in a selected, refitted child. Previously selected neighbors must survive. On Observatory 036, this count rose from 574 to 898 and the refit selected the central wall. Of 170 formerly correct positions lost after registration, 85 had zero native pixels from their credited block, 84 had minority support and one had poor projected face overlap. On Water Tower 054, witnesses rose from 324 to 419 while changing the extent of the wall. Every one of its 231 lost correct positions had strong photographed support. Neither receiver had another selected chart to constrain a replacement. Local texture-anchor fit scores were 0.678 on Observatory and 0.185 on Water Tower.

Photographed attribution requires at least half of the crop pixels to come from the credited block and its projected entire unit face to overlap the crop at IoU 0.50 or above. The [per-view receipts](rows.json.gz) contain that attribution for gains and losses, source and reference hashes, option pack hashes, calibration, source features and no-op checks. The [outlier crop audit](outliers.json.gz) checks every baseline with at least 900 extras. It records cell-size ratios in both native image axes, dominant first-hit plane counts, projected face overlap and cell-area ratios by selected chart.

For the largest selected chart on Observatory, the median native width and height already measured 0.997 and 1.000 times the dominant photographed face. Its cells spanned 13 recorded planes. The refit kept those ratios at 0.999 and 1.000 while reducing the number of planes to two. Bell Tower 034 and Portico 061 instead each had a dominant chart measuring about one tenth of a native face in both axes on a single plane. Their dense grids require checking the ruler before splitting planes.

## Choosing an option from the source alone

The model reuses the prior 24 regression stumps, 0.15 learning rate and 0.03 abstention margin. Source features include native atlas evidence, RGB edges, chart density and confidence. The training target rewards photo-backed gains, penalizes equivalent losses and penalizes added extras, normalized by incumbent export size. Every eligible option must retain previously selected neighboring charts, their common relative translation and the block IDs of their credited exported cells. Otherwise the model keeps the incumbent.

Training used only original training families. All angles of each layout stayed together. We sorted the distinct training layouts with changed outputs by the SHA-256 of their layout ID and trained on the first 10, 25 and 50. A cap of 100 yielded exactly the same 50 available layouts. The 10, 25 and 50 layouts supplied 30, 73 and 147 eligible training options. The descriptive complete-cohort tables include training examples. Generalization is measured separately on original validation/test families and external structures.

On the 21 held-out afternoon views, training on 50 layouts recovered 58 more positions than training on 10, but still lost 565 versus the incumbent. It removed 411 extras, gained 165 photo-backed placements and lost 499. Every trained model lost 17 photo-backed placements on the 12 sealed native views. The 50-layout model removed 12 extras and retained the incumbent correct count on the other 26 native geometries. All models kept the incumbent on all 24 original V1 validation and test views. [Model weights and training layout IDs](models.json.gz) · [All score arms, unreviewed V1 layouts and extra-cost sensitivity](summary.json)

## Isolating the signed depth

Changing both the split graph and the normal displacement can obscure the actual depth effect. The bypass keeps the very same chart-option SHA, source-derived eligibility and sibling connections. It replaces only the calibrated normal gap with zero. Rejected or all-zero calibrations reuse their identical score. On fixed afternoon controls, 23 of 85 views yielded a nonzero calibration and 22 changed the decoded pack. Applying those gaps lost 718 net correct placements and added 718 extras. It gained 92 and lost 1,105 photo-backed placements. The other 26 native geometries provided an exception, with 10 photographed gains and zero photographed losses on tied position counts. [Matched gap controls and photo attribution](offsets.json.gz)

## Pipeline drop-off

| Cohort | Views | Qualified receiver | DA3 split | Views with a child-grid refit | Refit child selected | Guard accepted | Changed options | Empty / unresolved incumbent |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| V1, one view per layout | 20 | 19 | 5 | 1 | 0 | 0 | 4 | 0 / 0 |
| V1, three additional cameras per layout | 60 | 60 | 18 | 5 | 1 | 0 | 18 | 0 / 0 |
| New Shapes | 4 | 4 | 1 | 0 | 0 | 0 | 1 | 0 / 0 |
| Native, 12 previously sealed geometries | 12 | 8 | 6 | 1 | 0 | 0 | 6 | 0 / 0 |
| Native, 26 other eligible geometries | 26 | 14 | 6 | 2 | 1 | 0 | 6 | 4 / 0 |
| Front fixed afternoon | 85 | 84 | 61 | 20 | 8 | 2 | 57 | 2 / 0 |

## Data-size curve on held-out families

Each row uses the original family split. The reference utility is constrained to the same preserved-neighbor options as the source model. The same source never appears on both sides of training.

| Held-out cohort | Method | Placement F1 (strict / facade) | Position + material F1 (strict / facade) | Correct / missed / extra | Photographed gained / lost |
|---|---|---:|---:|---:|---:|
| V1 validation/test (24) | Baseline | 54.87% / 56.92% | 37.71% / 39.28% | 2,530 / 3,360 / 802 | 0 / 0
| V1 validation/test (24) | Frozen witness guard | 54.87% / 56.92% | 37.71% / 39.28% | 2,530 / 3,360 / 802 | 0 / 0
| V1 validation/test (24) | Train 10 | 54.87% / 56.92% | 37.71% / 39.28% | 2,530 / 3,360 / 802 | 0 / 0
| V1 validation/test (24) | Train 25 | 54.87% / 56.92% | 37.71% / 39.28% | 2,530 / 3,360 / 802 | 0 / 0
| V1 validation/test (24) | Train 50 | 54.87% / 56.92% | 37.71% / 39.28% | 2,530 / 3,360 / 802 | 0 / 0
| V1 validation/test (24) | Reference photo utility | 54.87% / 56.92% | 37.71% / 39.28% | 2,530 / 3,360 / 802 | 0 / 0
| Afternoon validation/test (21) | Baseline | 43.72% / 46.98% | 30.20% / 32.46% | 6,421 / 15,146 / 1,385 | 0 / 0
| Afternoon validation/test (21) | Frozen witness guard | 43.37% / 46.62% | 31.49% / 33.86% | 6,348 / 15,219 / 1,357 | 158 / 231
| Afternoon validation/test (21) | Train 10 | 40.91% / 44.08% | 28.95% / 31.20% | 5,798 / 15,769 / 981 | 7 / 399
| Afternoon validation/test (21) | Train 25 | 40.91% / 44.08% | 28.95% / 31.20% | 5,798 / 15,769 / 981 | 7 / 399
| Afternoon validation/test (21) | Train 50 | 41.24% / 44.44% | 30.81% / 33.20% | 5,856 / 15,711 / 974 | 165 / 499
| Afternoon validation/test (21) | Reference photo utility | 42.59% / 45.85% | 30.37% / 32.71% | 6,089 / 15,478 / 940 | 1 / 105
| New Shapes (4) | Baseline | 33.85% / 37.21% | 18.27% / 20.08% | 176 / 571 / 117 | 0 / 0
| New Shapes (4) | Frozen witness guard | 33.85% / 37.21% | 18.27% / 20.08% | 176 / 571 / 117 | 0 / 0
| New Shapes (4) | Train 10 | 33.85% / 37.21% | 18.27% / 20.08% | 176 / 571 / 117 | 0 / 0
| New Shapes (4) | Train 25 | 33.85% / 37.21% | 18.27% / 20.08% | 176 / 571 / 117 | 0 / 0
| New Shapes (4) | Train 50 | 33.85% / 37.21% | 18.27% / 20.08% | 176 / 571 / 117 | 0 / 0
| New Shapes (4) | Reference photo utility | 33.85% / 37.21% | 18.27% / 20.08% | 176 / 571 / 117 | 0 / 0
| Native sealed (12) | Baseline | 62.70% / 71.65% | 58.47% / 67.41% | 1,081 / 1,278 / 8 | 0 / 0
| Native sealed (12) | Frozen witness guard | 62.70% / 71.65% | 58.47% / 67.41% | 1,081 / 1,278 / 8 | 0 / 0
| Native sealed (12) | Train 10 | 62.02% / 70.91% | 57.77% / 66.64% | 1,064 / 1,295 / 8 | 0 / 17
| Native sealed (12) | Train 25 | 62.02% / 70.91% | 57.77% / 66.64% | 1,064 / 1,295 / 8 | 0 / 17
| Native sealed (12) | Train 50 | 62.02% / 70.91% | 57.77% / 66.64% | 1,064 / 1,295 / 8 | 0 / 17
| Native sealed (12) | Reference photo utility | 62.56% / 71.54% | 59.02% / 67.57% | 1,077 / 1,282 / 7 | 0 / 0
| Other native (26) | Baseline | 51.07% / 55.94% | 41.66% / 46.06% | 1,314 / 2,183 / 335 | 0 / 0
| Other native (26) | Frozen witness guard | 51.07% / 55.94% | 41.66% / 46.06% | 1,314 / 2,183 / 335 | 0 / 0
| Other native (26) | Train 10 | 51.07% / 55.94% | 41.66% / 46.06% | 1,314 / 2,183 / 335 | 0 / 0
| Other native (26) | Train 25 | 51.19% / 56.08% | 41.76% / 46.18% | 1,314 / 2,183 / 323 | 0 / 0
| Other native (26) | Train 50 | 51.19% / 56.08% | 41.76% / 46.18% | 1,314 / 2,183 / 323 | 0 / 0
| Other native (26) | Reference photo utility | 51.19% / 56.08% | 41.76% / 46.18% | 1,314 / 2,183 / 323 | 10 / 0

## Floating branch scorecard

Integration at `d391937` carries forward its measured 392-view score of **38.24% / 40.25%** placement F1 and **28.52% / 30.05%** position-plus-material F1, with **121,843 correct / 325,361 missed / 68,132 extras**. No behavior from this experiment landed on main. The fixed-104 and decorative cohorts were not measured. Each table below compares identical images under the current strict/facade scorer. The reference chooser maximizes the specified photographed-block/extra utility across available options, which may lower registered placement F1.

### V1, one view per layout

| Method | Placement F1 (strict / facade) | Position + material F1 (strict / facade) | Correct / missed / extra | Photographed gained / lost |
|---|---:|---:|---:|---:|
| Baseline | 42.43% / 43.91% | 25.68% / 26.80% | 1,558 / 3,275 / 953 | 0 / 0
| Source split, original grid | 41.59% / 43.07% | 25.87% / 27.01% | 1,511 / 3,322 / 922 | 24 / 28
| Source split and calibrated gap | 42.76% / 44.25% | 25.95% / 27.09% | 1,570 / 3,263 / 941 | 0 / 0
| Unconditional source split and refit | 41.59% / 43.07% | 25.87% / 27.01% | 1,511 / 3,322 / 922 | 24 / 28
| Frozen witness guard | 42.43% / 43.91% | 25.68% / 26.80% | 1,558 / 3,275 / 953 | 0 / 0
| 50-layout chooser | 42.78% / 44.30% | 26.39% / 27.54% | 1,569 / 3,264 / 934 | 24 / 0
| Reference photo utility | 42.22% / 43.73% | 26.13% / 27.27% | 1,540 / 3,293 / 922 | 24 / 0

### V1, three additional cameras per layout

| Method | Placement F1 (strict / facade) | Position + material F1 (strict / facade) | Correct / missed / extra | Photographed gained / lost |
|---|---:|---:|---:|---:|
| Baseline | 43.52% / 47.05% | 26.82% / 29.56% | 4,773 / 10,412 / 1,975 | 0 / 0
| Source split, original grid | 42.47% / 45.96% | 26.34% / 29.09% | 4,574 / 10,611 / 1,783 | 135 / 286
| Source split and calibrated gap | 43.04% / 46.52% | 26.51% / 29.22% | 4,720 / 10,465 / 2,028 | 0 / 49
| Unconditional source split and refit | 42.48% / 45.97% | 26.36% / 29.10% | 4,576 / 10,609 / 1,783 | 145 / 294
| Frozen witness guard | 43.52% / 47.05% | 26.82% / 29.56% | 4,773 / 10,412 / 1,975 | 0 / 0
| 50-layout chooser | 43.62% / 47.20% | 27.76% / 30.64% | 4,738 / 10,447 / 1,803 | 129 / 78
| Reference photo utility | 43.71% / 47.31% | 27.65% / 30.51% | 4,743 / 10,442 / 1,774 | 110 / 55

### New Shapes

| Method | Placement F1 (strict / facade) | Position + material F1 (strict / facade) | Correct / missed / extra | Photographed gained / lost |
|---|---:|---:|---:|---:|
| Baseline | 33.85% / 37.21% | 18.27% / 20.08% | 176 / 571 / 117 | 0 / 0
| Source split, original grid | 33.37% / 36.69% | 17.74% / 19.51% | 173 / 574 / 117 | 0 / 3
| Source split and calibrated gap | 33.27% / 36.58% | 17.69% / 19.45% | 173 / 574 / 120 | 0 / 3
| Unconditional source split and refit | 33.37% / 36.69% | 17.74% / 19.51% | 173 / 574 / 117 | 0 / 3
| Frozen witness guard | 33.85% / 37.21% | 18.27% / 20.08% | 176 / 571 / 117 | 0 / 0
| 50-layout chooser | 33.85% / 37.21% | 18.27% / 20.08% | 176 / 571 / 117 | 0 / 0
| Reference photo utility | 33.85% / 37.21% | 18.27% / 20.08% | 176 / 571 / 117 | 0 / 0

### Native, 12 previously sealed geometries

| Method | Placement F1 (strict / facade) | Position + material F1 (strict / facade) | Correct / missed / extra | Photographed gained / lost |
|---|---:|---:|---:|---:|
| Baseline | 62.70% / 71.65% | 58.47% / 67.41% | 1,081 / 1,278 / 8 | 0 / 0
| Source split, original grid | 54.24% / 62.43% | 51.09% / 58.89% | 880 / 1,479 / 6 | 0 / 196
| Source split and calibrated gap | 56.84% / 64.85% | 52.96% / 61.01% | 980 / 1,379 / 109 | 0 / 100
| Unconditional source split and refit | 54.24% / 62.43% | 51.09% / 58.89% | 880 / 1,479 / 6 | 0 / 196
| Frozen witness guard | 62.70% / 71.65% | 58.47% / 67.41% | 1,081 / 1,278 / 8 | 0 / 0
| 50-layout chooser | 62.02% / 70.91% | 57.77% / 66.64% | 1,064 / 1,295 / 8 | 0 / 17
| Reference photo utility | 62.56% / 71.54% | 59.02% / 67.57% | 1,077 / 1,282 / 7 | 0 / 0

### Native, 26 other eligible geometries

| Method | Placement F1 (strict / facade) | Position + material F1 (strict / facade) | Correct / missed / extra | Photographed gained / lost |
|---|---:|---:|---:|---:|
| Baseline | 51.07% / 55.94% | 41.66% / 46.06% | 1,314 / 2,183 / 335 | 0 / 0
| Source split, original grid | 46.03% / 50.55% | 36.92% / 40.98% | 1,142 / 2,355 / 323 | 0 / 165
| Source split and calibrated gap | 51.07% / 55.94% | 41.66% / 46.06% | 1,314 / 2,183 / 335 | 10 / 0
| Unconditional source split and refit | 46.09% / 50.61% | 37.19% / 41.27% | 1,144 / 2,353 / 323 | 6 / 165
| Frozen witness guard | 51.07% / 55.94% | 41.66% / 46.06% | 1,314 / 2,183 / 335 | 0 / 0
| 50-layout chooser | 51.19% / 56.08% | 41.76% / 46.18% | 1,314 / 2,183 / 323 | 0 / 0
| Reference photo utility | 51.19% / 56.08% | 41.76% / 46.18% | 1,314 / 2,183 / 323 | 10 / 0

### Front fixed afternoon

| Method | Placement F1 (strict / facade) | Position + material F1 (strict / facade) | Correct / missed / extra | Photographed gained / lost |
|---|---:|---:|---:|---:|
| Baseline | 38.93% / 40.93% | 30.52% / 32.10% | 34,246 / 92,775 / 14,685 | 0 / 0
| Source split, original grid | 33.64% / 35.47% | 25.94% / 27.36% | 28,006 / 99,015 / 11,485 | 248 / 5,935
| Source split and calibrated gap | 38.11% / 40.07% | 29.50% / 31.03% | 33,527 / 93,494 / 15,401 | 92 / 1,105
| Unconditional source split and refit | 32.69% / 34.50% | 26.32% / 27.77% | 26,976 / 100,045 / 11,023 | 653 / 7,641
| Frozen witness guard | 39.13% / 41.17% | 31.76% / 33.42% | 34,028 / 92,993 / 12,871 | 183 / 231
| 50-layout chooser | 38.11% / 40.13% | 31.70% / 33.39% | 32,562 / 94,459 / 11,323 | 432 / 1,373
| Reference photo utility | 39.20% / 41.27% | 32.35% / 34.06% | 33,739 / 93,282 / 11,370 | 356 / 169

[Reproduction steps](REPLAY.md) · [Fixture, field manifest and scoring code fingerprints](provenance.json)
