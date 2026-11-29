# Anchoring an isolated appearance grid

**Round complete.** Compared the saved panel 04 appearance grids and block IDs across all 392 images. Jeremy has no action on this experiment.

**Promotion.** Anchored placement follows the panel 04 grid promotion on main. It gained 2,008 correct placements with 32 new extras and zero lost placements. [Original grid promotion](../floating-appearance-grid-promotion/README.md)

**Challenger changes.** The sole treatment runs after ordinary assembly, using the selected component and every existing join as constraints. All 13 accepted cases retained the original registered translation. Across all gains, 2,003 projected donor faces covered the credited block with majority first-hit pixel ownership and at least 0.50 face IoU. The other five, on noon Portico 075, showed minority ownership. The net result favors the attachment up to an extra-block penalty of 62.75 times a missed block.

**Next planned test.** Combine this attachment with recoverable perpendicular edges, beginning with Cloister 3 cool high-right. Replay the combined consumer on the same charts and audit extra placements in the 69 repeated views.

## What the exporter receives

A chart has an image homography, signed unit axes, and observed UV cells with block IDs. UV specifies a face's position within its chart. To export, the assembler also needs the integer XYZ origin relative to the selected component. For an eligible singleton with the same face orientation as an anchored chart, transform donor centers into the anchor's local system and repeat in reverse. Commit only if both directions identify one integer offset, the nearest six full-face witnesses on each side agree within 0.15 block on both axes, and the worst disagreement over sampled full faces stays within 0.375 block. Each chart must have at least 12 high-confidence, high-coverage cells spanning three rows and three columns.

Each grid supplies two independent estimates of camera-space distance from the projected size of its unit axes and the existing centered 70-degree lens assumption. Test depth separation along both chart normals over both sets of visible cells. Each estimate must stay within 0.35 block. The rule excludes explicit sibling splits, occupied coordinates and competing surviving placements. It appends only the donor's export-eligible cells with their existing IDs and records the edge and relative offset in assembly.json. Skipped cells and image gaps remain unknown.

## Cases

- Gabled Hall 080 morning supplied 184 and 170 full-face witnesses. Reciprocal offsets selected (−4, −17, 0). Maximum measured normal separation was 0.308 block. The normal assembler preserved all 203 anchor placements and added 177 correct cells with zero extras. Noon gained 181/0. Afternoon's two independently rounded translations disagreed by one block and it abstained.
- Twinspire 1 earth low-left gained 24 correct cells and 24 exact IDs, with zero extras. The 23 distinct-layout views saw no eligible accepted change.
- Gatehouse 051 morning gained 582 correct cells and zero extras. Noon Portico 033 gained 400 correct with 19 extras and Portico 075 gained 351 with 13 extras. These two cases accounted for every new extra.
- Cloister 3 cool high-right retained a 170-cell anchor. The 114-cell perpendicular wall is already joined to another chart, outside the winning component. A previous independent transport of five traced corner segments recovered 112 correct with zero extras on these appearance grids, and gained 209 correct with 47 extras across the 69 repeated views. This is a separate measured comparator. [Prior source-seam comparison](https://github.com/jeremyepling/minecraft-image-reconstruction/blob/7d82973/benchmark/reviews/floating-relaxed-joining/README.md)
- Terrace 060 afternoon passed just one 294-cell chart to assembly. There was no second grid to test.

The rule was developed on Gabled Hall. On initial replay two Crane candidates crossed explicit sibling wall splits. The final pass enforces the repository's existing split-preservation rule and excludes both. All 392 inputs were rescored. A second eligible offer on noon Portico 005 became unambiguous once the invalid sibling offer was removed and gained 29 correct with zero extras.

Five normal predictor builds from the original screenshots and pinned source feature caches reproduced the paired export and scores. The controls covered Gabled Hall morning, noon and afternoon, Portico 075 noon, and Terrace 060 afternoon.

Run `python -m benchmark.floating_appearance_join_replay <grid-bank> <private-output>` using the reconstruction runtime. Each accepted pack is decoded and rescored, and unchanged outputs reuse their verified baseline. To run focused checks, use `python -m unittest tests.test_floating_appearance_join tests.test_relative_face_assembly`. The paired receipt records chart, source, fixture and pack digests, individual decisions, native support, counts and scores for each cohort. [Paired receipt](paired-evidence.json.gz)

## Floating branch scorecard

Measured the `b2a4fce` assembler on exact saved panel 04 grids against the same charts with `8e1fc11` attachment. The fixed suites each contain the same 100 full-block layouts. The repeated views are additional angles on the 23 distinct layouts.

| Cohort | Arm | Placement strict | Placement facade | Position + ID strict | Position + ID facade | Strict correct / missed / extras | Facade correct / missed / extras |
|---|---|---:|---:|---:|---:|---:|---:|
| 23 distinct layouts | Baseline and attachment | 38.68% | 40.03% | 19.95% | 20.82% | 1,547 / 3,849 / 1,056 | 1,534 / 3,540 / 1,056 |
| 69 repeated views | Baseline | 41.49% | 44.91% | 24.45% | 26.90% | 5,100 / 11,992 / 2,392 | 4,996 / 9,864 / 2,392 |
| 69 repeated views | Attachment | 41.64% | 45.08% | 24.62% | 27.08% | 5,124 / 11,968 / 2,392 | 5,020 / 9,840 / 2,392 |
| Fixed morning | Baseline | 33.93% | 35.66% | 17.79% | 18.70% | 34,614 / 106,958 / 27,845 | 34,599 / 97,009 / 27,845 |
| Fixed morning | Attachment | 34.59% | 36.34% | 17.92% | 18.84% | 35,424 / 106,148 / 27,845 | 35,409 / 96,199 / 27,845 |
| Fixed noon | Baseline | 38.76% | 40.84% | 32.17% | 33.90% | 37,798 / 103,774 / 15,660 | 37,786 / 93,822 / 15,660 |
| Fixed noon | Attachment | 39.70% | 41.82% | 33.11% | 34.88% | 38,950 / 102,622 / 15,692 | 38,938 / 92,670 / 15,692 |
| Fixed afternoon | Baseline | 35.96% | 37.85% | 23.66% | 24.91% | 35,719 / 105,853 / 21,375 | 35,709 / 95,899 / 21,375 |
| Fixed afternoon | Attachment | 35.98% | 37.87% | 23.68% | 24.93% | 35,741 / 105,831 / 21,375 | 35,731 / 95,877 / 21,375 |
