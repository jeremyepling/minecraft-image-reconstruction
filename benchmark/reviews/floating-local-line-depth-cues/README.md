# Native line directions and one-block wall separation

**Assignment complete.** The paired depth test covered 100 noon Front views and 12 additional frozen views. The native detector ran on every noon frame where classical LSD abstained and on all 12 previously cached pilot frames. The chart-level gates used the full 392-view placement guard. Jeremy has no action.

**Promotion.** Keep these experiments on `experiment/floating-local-line-depth-cues`. Anchored Appearance Grid at `2dfdc52` supplied the baseline. The registered depth improvement failed to transfer to a dependable source-only coplanarity decision. Neither grid fitting nor the ordinary predictor changed here.

**Challenger changes.** Carry the existing coplanar placement challenger forward without an extra depth veto. Retain DA3 for future signed relative-depth tests on candidate planes with genuinely different depths. Retire the scene-wide native DeepLSD fallback and the source-only chart confirmation gates tested here.

**Next planned test.** Compare local direction-family support at the native wall rim for the specific horizontal and vertical chart edges. A source-only rule needs to retain the better directions on Skybridge 017 and Terrace 074 while avoiding the misoriented families on Windmill 069 and Portico 089. Compare another depth rule only on a consumer that regularly proposes both coplanar and genuinely separated walls.

## What DA3 measured on nearby walls

Each region pooled visible full-cube faces with the same signed normal and plane coordinate. Regions needed at least 1,000 recorded pixels. The evaluator held out both tested wall planes and calibrated each model's inverse-depth scale and shift on other photographed planes in the same image. Rays from the recorded camera converted camera depth to world-normal displacement. Positive and negative directions were scored separately from exact signed integer offsets. A reference-depth control recovered every eligible one-block target. This test used exact masks, facing, camera and measured scale anchors. It did not place blocks.

| Views and true gap | Eligible / jointly scored pairs | V2 / DA3 correct sign | V2 / DA3 correct rounded offset | V2 median / p90 absolute error, blocks | DA3 median / p90 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 100 noon, 1 block | 503 / 503 | 465 / 477 | 327 / 389 | 0.334 / 1.136 | 0.210 / 0.891 |
| 100 noon, 2–3 blocks | 687 / 686 | 658 / 665 | 362 / 418 | 0.458 / 1.813 | 0.347 / 1.410 |
| 100 noon, 4+ blocks | 2,312 / 2,312 | 2,280 / 2,291 | 707 / 919 | 1.023 / 4.072 | 0.727 / 3.542 |
| Other 12 frozen views, 1 block | 55 / 55 | 46 / 55 | 32 / 48 | 0.376 / 1.163 | 0.151 / 0.552 |
| Original 17 cached noon fields, 1 block, subset of full noon | 62 / 62 | 55 / 58 | 39 / 46 | 0.396 / 1.083 | 0.183 / 0.946 |

Eroding the supplied masks by four pixels and keeping MoGe-2 normals within 15° of the region median retained 439 of 503 one-block noon pairs. On those identical 439 pairs, DA3 got 326 exact offsets after filtering and 344 with its original all-region samples. Median absolute error increased from 0.209 to 0.224 blocks. [Per-pair estimates and input hashes](depth.json.gz) · [Matched subsets](summary.json)

## What happened at the actual chart handoff

The scale-only rule used confident photographed unit faces in the retained anchor grid, its homography and the predictor’s assumed 70° vertical FOV. It sampled each model at the anchor and donor witness centers and measured displacement along the anchor’s inferred normal. It accepted a coplanar proposal only when every donor was within half a block. The geometry-only challenger proposed 20 donors on 16 of 392 views. Where the gate disagreed, it retained the baseline pack. Each selected output was an already decoded, scored pack verified by SHA-256. The source-only decision received chart and predicted depth data. Registered planes entered the separate diagnostic.

| Source-only rule | Accepted views / 16 proposals | Net correct / extras vs main | Gabled Hall 080 afternoon |
| --- | ---: | ---: | --- |
| Existing coplanar rule | 16 | +5,265 / +132 | Recovered 182 |
| Confirm with V2, scale only | 2 | +382 / +34 | Rejected |
| Confirm with DA3, scale only | 4 | +665 / +19 | Rejected |
| Confirm with V2, anchor affine fit | 3 | +1,848 / +72 | Rejected |
| Confirm with DA3, anchor affine fit | 10 | +3,605 / +95 | Rejected |
| Keep unless both models agree on the same nonzero integer in both spatial halves of the anchor | 15 | +5,083 / +132 | Rejected |

The affine fit used the anchor grid's expected inverse depths to estimate scale and shift from field values. Retesting it on just the largest connected witness patch on each chart produced identical pack decisions for both models. These follow-up arms were exploratory replays after inspecting the scale-only result.

![Source samples for Gabled Hall and Observatory](chart-witnesses.jpg)

Native first-hit plane votes showed **19 of 20 donor charts really are coplanar** with the anchor. The only exception was Observatory 050 afternoon. All 195 anchor witnesses hit z = 4 and all 12 donor witnesses hit z = 3. Rejecting that chart alone would remove 15 extra blocks. The DA3 scale-only rule rejected it alongside many correct walls. A signed gap estimate can reject a nonzero displacement even when it gets its sign wrong. At Observatory DA3 estimated +1.04 blocks along the facing normal, while the measured displacement was −1.

At Gabled Hall 080 afternoon, 156 of 170 anchor samples and all 171 donor samples hit the z = 1 wall. Substituting true depth into the source grid gave +0.42 block, within the zero-offset decision. Ordinary DA3 estimated −1.54 blocks. An affine fit on the source anchor yielded +0.526 block and still missed the boundary. With the recorded pose, normal and anchor sample depths, an affine fit yielded +0.01 block. The existing geometric challenger recovered 182 correct positions with zero extras here. The two-model split-anchor veto rejected this correct attachment alone. [392-view pack decisions](confirmation.json.gz) · [Reference diagnostics on all 20 donors](chart-trace.json)

## What native DeepLSD added

We decoded the MegaDepth model’s distance **and angle** fields with pinned upstream PyTLSD, the official normal segment filter and gradients used in false-alarm scoring. This produced independent segments. Classical and native segments then passed through the same three-axis solver. Existing angular error arrays reproduced on the 33 rechecked views. Face quality is the larger error of the two distinct fitted axes at a photographed unit face. Usable frames in this table have a 90th percentile of at most 2° over their eligible wall faces.

| 100 noon views | Frames with 3 axes | Usable frames | Wall faces with axes / 129,987 eligible | Faces within 2° | Median / p90 on covered faces |
| --- | ---: | ---: | ---: | ---: | ---: |
| Classical LSD | 75 | 68 | 95,887 | 94,754 | 0.212° / 0.533° |
| Native DeepLSD after classical abstention | 79 | 70 | 99,858 | 97,592 | 0.216° / 0.618° |
| Require independent classical support for each supplied native axis | 75 | 68 | 95,887 | 94,754 | 0.212° / 0.533° |

Among all 25 classical abstentions the native method recovered Skybridge 017 (p90 1.25°) and Terrace 074 (0.66°). It also returned a misleading frame on Windmill 069 (21.08°) and Portico 089 (16.60°). Those four frames added 3,971 covered faces. Only 2,838 of the additional faces met the 2° target. On all four frames the third family lacked independent classical segments meeting the 1° agreement and 3° separation requirements. A guard requiring four such lines in three tiles and 0.2 image widths of total support for each axis abstained on all four.

For outer top and side wall rims, 22,706 sampled edge points had the recorded unit face on one side and external sky on the other. The test excluded openings, edges adjacent to other occupied planes and edges shorter than eight pixels. We required a detected segment within two pixels and three degrees. Native lines supported 17,790 samples (78.35%), classical lines 19,423 (85.54%) on the same 33 frames. They comprised all 25 classical abstentions and eight additional pilot views, so this rim comparison is concentrated on difficult camera frames. [Angles, rim counts and segment checksums](line.json.gz) · [Ordinary-line corroboration](line-guard.json)

## Replay and provenance

Use the benchmark environment, frozen guard manifests, pretrained-model runtime and the exact source revisions in the [replay instructions](REPLAY.md). New inference used 21 native-resolution DeepLSD fields and 105 DA3 fields. Another 12 DeepLSD and 17 DA3 fields came from the existing verified cache. New DA3 forward passes took a median 0.064 seconds on the first 95 frames after model loading. Native field-to-line extraction took a median 0.61 seconds on 33 frames. Times exclude reading the cached fields. Per-family IDs, field hashes, score receipts, source splits and the additional lighting/layout cohorts are included in the linked receipts. Decorated noon was unmeasured.

## Floating branch scorecard

Integration baseline `2dfdc52`, Anchored Appearance Grid. The five guard cohorts cover 100 clean noon, 100 morning, 100 afternoon, 23 new-layout and 69 additional views. Each source-only row selects already verified packs on exactly these 392 views. The degree and wall-pair diagnostics changed no exported geometry.

| 392 paired views | Strict / facade placement F1 | Strict / facade position + material F1 | Correct / missed / extra |
| --- | ---: | ---: | ---: |
| Baseline | 36.94% / 38.89% | 24.73% / 26.07% | 116,786 / 330,418 / 68,360 |
| Existing coplanar challenger | 38.28% / 40.29% | 25.79% / 27.17% | 122,051 / 325,153 / 68,492 |
| Experiment, DA3 scale-only confirmation | 37.11% / 39.07% | 24.89% / 26.24% | 117,451 / 329,753 / 68,379 |
| Experiment, DA3 affine confirmation | 37.86% / 39.85% | 25.57% / 26.95% | 120,391 / 326,813 / 68,455 |
| Experiment, split-anchor two-model veto | 38.23% / 40.24% | 25.74% / 27.12% | 121,869 / 325,335 / 68,492 |

The 100-noon subset measured 39.70% / 41.82% placement F1 and 33.11% / 34.88% position + material F1 for main, with 38,950 correct, 102,622 missed and 15,692 extra. Scale-only DA3 on those same images produced 40.08% / 42.21%, 33.45% / 35.24% and 39,416 / 102,156 / 15,711. The existing coplanar challenger produced 41.16% / 43.33%, 34.21% / 36.03% and 40,763 / 100,809 / 15,719. No line or depth behavior from this experiment landed on the integration branch. [Per-cohort scores for all arms](summary.json)
