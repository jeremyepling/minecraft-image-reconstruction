# Independent placement on the full Floating guard

The 392-view replay and source-stage smoke completed. Keep `experiment/floating-independent-depth-full-guard` as experiment evidence. The frozen rule added entire walls one block out of position. The same-facing, zero-normal-offset rule with a cumulative size limit is the candidate to verify through ordinary assembly. It recovered 4,718 correct blocks with no correct blocks lost and 111 extras. Main was measured at `2dfdc52`. This experiment branch shipped no inference changes.

## What the guards check

The frozen `combined` arm from `695a9b7` estimates a detached chart's relative placement from independently scaled image-grid tangents. It uses the incumbent component's strongest eligible appearance grid as the anchor, checks agreement within 0.75 block and six degrees, and moves an ambiguous parallel normal offset toward the anchor. It preserves explicit depth splits and refuses occupied target coordinates. The prior 23-view debug and transfer result informed the decision to run the full guard. [Prior experiment](../floating-independent-depth-placement/README.md)

Three follow-up arms were set after inspecting the 392-view result. They retain the frozen source evidence thresholds and checks.

- **Zero offset** allows a donor only when it has the same signed facing as its anchor and its final normal shift is exactly zero after ambiguity handling.
- **Per-donor size limit** applies the zero-offset rule and disallows a single donor whose export exceeds the incumbent component's decoded block count.
- **Cumulative size limit** applies the zero-offset rule, then vetoes all otherwise accepted additions if their combined block count exceeds the original component's count. It preserves the frozen order and disjoint-coordinate checks before counting the accepted additions.

Placement uses frozen screenshot-derived charts and the re-created current anchored assembly. The evaluator supplies native labels only after export. The pack writer receives the same visibility mask and material IDs attached to each accepted chart. Independent source projection from the final chart origins recovered every decoded XYZ and ID on every changed pack. The six initially empty assemblies all stayed empty. The 383 resolved and three unresolved nonempty packages kept the same registration status in every arm.

## Where the extra blocks came from

**Gatehouse 009 afternoon.** The anchor `mask-1` supplied 574 full-face witnesses and donor `mask-0` supplied 853. The incumbent rejected the reciprocal offset. The independent rule estimated (−62, −16, +3). Its normal trials sat between +2.946 and +3.562, and the ambiguity rule kept the shallower +3. The native check traced all 958 majority/full-face donor cells to +1 block from their proposed positions. The run added 955 extras and hit three unrelated reference positions with zero pixels from the blocks it got credit for. The 955 extra cells covered 203,098 foreground pixels and 170 background pixels. The registration stayed yaw 0 with translation (3,525, 172, 1). In morning the donor and anchor swap roles, the estimate stays at −3 without ambiguity, and 851 cells vote for another block in the opposite direction. Morning added 854 extras and gained zero correct blocks. The zero-offset arms reject both placements. [Gatehouse 009 afternoon overlay](labeled/front-009-gatehouse-full-afternoon.jpg)

**Portico 075 noon.** The incumbent rejected `mask-1` against `mask-0` because measured depth disagreement was 0.517 block. The challenger estimated (−32, +2, 0), recovering 382 majority/full-face placements, including 345 matching material IDs, with the same yaw and translation. All 19 extras derive from donor boundary pixels whose dominant native faces belong to the foreground plane five blocks in front of the recovered wall. The quads cover 3,275 foreground pixels and zero background. Eleven cells use fallback IDs and eight have assigned IDs. The cumulative size limit retains the donor and these 19 extras. [Portico 075 noon overlay](labeled/front-075-portico-full-noon.jpg)

**Gabled Hall 066 morning.** The incumbent anchor `mask-1` exports 289 blocks from a chart with 250 qualifying witnesses. The accepted donor counts are 282 blocks for `mask-0-wall-0` with 267 witnesses, and 286 for `mask-2` with 247 witnesses. Both pass the per-donor limit. Together their 568 blocks move the geometry-selected translation from (25,356, 194, −5) to (25,368, 194, +1) at yaw 0. The scorer loses 280 previously correct cells and credits 827 new positions. All 827 have only minority native ownership, including 277 attributed to the original chart after its registration moved. Exact material matches on this view drop by one. The cumulative limit vetoes both donors, restores all 280 incumbents and discards no majority/full-face gains on this or any other view relative to the zero-offset arm.

**Observatory 050 afternoon.** The cumulative arm's sole strict F1 regression is −0.52 percentage point, with no gains and 15 extras. Two independent tangents straddle the boundary between −1 and 0. The ambiguity rule pulls a raw −0.819 offset onto the anchor plane. All 15 chart cells have majority/full-face owners one block from that proposed plane. This case explains why same-facing and estimated zero depth can still be wrong.

Sawtooth 072 afternoon adds 611 extras in the frozen arm even with placement spread 0.334. All 611 native votes demand a one-layer correction. Skybridge 003 noon's frozen arm recovers 568 cells with `mask-1` but adds 574 extras across `mask-1` and `mask-2`. The zero-offset arms keep the good donor and eight boundary errors. Across the cumulative arm, the largest per-view strict gains were Gatehouse 065 noon (+24.25 points, +212 correct), Gabled Hall 080 afternoon (+23.73, +182), Skybridge 003 afternoon (+21.48, +559), and Skybridge 003 noon (+21.46, +568). Among the other Front 100 families, the largest cumulative gains were Crane 081 noon (+3.80 points, +84 correct) and afternoon (+3.39, +76). The package has all matched per-view placements, ownership counts and translations. [Paired receipts and case manifest](measurements.json.gz)

## Transfer and extra-block sensitivity

The five inspected Front families were Gatehouse, Gabled Hall, Portico, Sawtooth and Skybridge. In the other 192 Front views, the frozen arm gained 453 new correct blocks and 148 extras. The cumulative rule gained 160, all with majority/full-face evidence, and added 15 extras. No rule changed the 23 layout-transfer or 69 additional-angle views. The follow-up limits were evaluated after the outliers were known. These subsets show where the effects occurred. A new eligible layout is still needed to measure independent transfer.

The following table counts one less miss as one point and subtracts the chosen penalty per net extra. The accumulation limit preserves +4,274 at a four-to-one extra cost. The frozen arm becomes negative when an extra costs more than 1.387 misses.

| Arm | 0.25× | 0.5× | 1× | 2× | 4× |
|---|---:|---:|---:|---:|---:|
| Frozen combined | +5,059.5 | +3,947 | +1,722 | −2,728 | −11,628 |
| Zero offset or per-donor limit | +5,232 | +5,199 | +5,133 | +5,001 | +4,737 |
| Cumulative limit | +4,690.25 | +4,662.5 | +4,607 | +4,496 | +4,274 |

| Arm | Views changed | Gross correct gains / losses | Extras added / removed | Majority full-face / minority / zero native ownership on gains | Translation changes |
|---|---:|---:|---:|---:|---:|
| Frozen combined | 44 | 6,456 / 284 | 4,459 / 9 | 5,588 / 843 / 25 | 3 |
| Zero offset or per-donor limit | 16 | 5,545 / 280 | 141 / 9 | 4,702 / 843 / 0 | 1 |
| Cumulative limit | 15 | 4,718 / 0 | 111 / 0 | 4,702 / 16 / 0 | 0 |

## Replay and verification

The replay verified all 392 source, reference, chart, assembly and incumbent pack hashes, and reproduced the current anchored-assembly decisions. It freshly decoded every baseline and candidate. The scorer reproduced every changed case and 13 additional baseline samples, 57 baseline cases in all, including the corresponding aligned position maps. Repeated runs reproduced every earlier frozen and zero-offset case result. The output manifest stores SHA-256 digests of sorted local XYZ and material IDs independently of ZIP timestamps.

The ordinary Gatehouse 009 afternoon smoke used the pinned atlas and cached fields. Both field hashes, chart packet hashes, decoded XYZ and material IDs, aligned position map and scores matched the baseline archive. The only semantic difference from the pre-attachment assembly receipt was the ordinary `appearance_checks` entry with the expected reciprocal rejection. Use a short private Windows output path for this smoke. Sixteen existing attachment, assembly and scoring unit tests passed.

```powershell
$base = 'C:/code/minecraft/minecraft-image-reconstruction/runs'
$shared = 'C:/code/minecraft/workspace/artifacts/reconstruction-fixtures'
$runtime = "$shared/runtime"
$python = 'C:/Users/jerem/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
$env:PYTHONPATH = "$runtime/onnxruntime-1.23.2;$runtime/opencv-4.12.0.88"
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$bank = "$base/floating-grid-headroom-round/grid-bank"
$baseline = "$base/floating-appearance-grid-promotion/anchored-replay-integrity"
& $python -m benchmark.floating_independent_depth_placement $bank $baseline runs/full-guard guard --workers 4
& $python -m benchmark.floating_independent_depth_guard_report runs/full-guard runs/full-guard/measurements.json.gz --bank $bank
& $python -m unittest tests.test_floating_appearance_join tests.test_relative_face_assembly tests.test_relative_face_scoring tests.test_floating_expanded_run
.\Invoke-FloatingReplay.ps1 -FixtureRoot "$shared/floating-front-100-v1-java26.3" `
    -ModelRoot "$runtime/surface-models" -FieldArchive "$base/front100-main-loop-20261128/baseline" `
    -RunDirectory 'C:/code/minecraft/gate009-depth-guard-smoke' -Lighting afternoon `
    -Case front-009-gatehouse-full-afternoon -Python $python
```

**Promotion.** Keep the frozen rule and the two follow-up arms without a cumulative limit experimental. The cumulative limit is the narrower promotion candidate because it preserves all 4,702 majority/full-face gains of the zero-offset rule, eliminates its incumbent placement loss, and changes no whole-build registration. The ordinary production comparison is owned separately.

**Next planned test.** Run the cumulative limit through ordinary picture-to-pack reconstruction on a recovered view, the two Gatehouse regressions, Gabled Hall 066, and an originally empty view. Compare the decoded IDs and placements with the pinned receipts. For remaining mistakes, test foreground ownership in Portico and seek an independent close-plane cue on Observatory, Gatehouse and Sawtooth.

## Floating branch scorecard

Integration baseline `2dfdc52` and all arms were measured on matching guard views. Scores are percentages. Strict counts are correct / missed / extra. Position-plus-material F1 uses exact block IDs after the same geometry-selected registration. The cumulative candidate improves strict/facade placement by 1.20/1.25 percentage points, adds 4,718 correct placements and 111 extras, and adds 4,039 exact IDs. Decorative noon was unmeasured. This report compares the Floating guard cohorts.

| Cohort | Measured arm | Strict / facade placement F1 | Strict / facade position-plus-ID F1 | Strict counts |
|---|---|---:|---:|---:|
| All guards, 392/392 | Baseline | 36.94 / 38.89 | 24.73 / 26.07 | 116,786 / 330,418 / 68,360 |
| | Frozen combined | 38.25 / 40.24 | 25.82 / 27.19 | 122,958 / 324,246 / 72,810 |
| | Zero offset or per-donor limit | 38.28 / 40.29 | 25.79 / 27.17 | 122,051 / 325,153 / 68,492 |
| | Cumulative limit | 38.14 / 40.14 | 25.81 / 27.20 | 121,504 / 325,700 / 68,471 |
| Front noon, 100/100 | Baseline | 39.70 / 41.82 | 33.11 / 34.88 | 38,950 / 102,622 / 15,692 |
| | Frozen combined | 41.33 / 43.50 | 34.37 / 36.18 | 41,137 / 100,435 / 16,352 |
| | All zero-offset arms | 41.16 / 43.33 | 34.21 / 36.03 | 40,763 / 100,809 / 15,719 |
| Front morning, 100/100 | Baseline | 34.59 / 36.34 | 17.92 / 18.84 | 35,424 / 106,148 / 27,845 |
| | Frozen combined | 35.71 / 37.50 | 18.69 / 19.64 | 37,149 / 104,423 / 29,317 |
| | Zero offset or per-donor limit | 35.72 / 37.52 | 18.61 / 19.55 | 36,851 / 104,721 / 27,888 |
| | Cumulative limit | 35.29 / 37.07 | 18.66 / 19.61 | 36,304 / 105,268 / 27,867 |
| Front afternoon, 100/100 | Baseline | 35.98 / 37.87 | 23.68 / 24.93 | 35,741 / 105,831 / 21,375 |
| | Frozen combined | 37.39 / 39.31 | 25.12 / 26.41 | 38,001 / 103,571 / 23,693 |
| | All zero-offset arms | 37.62 / 39.58 | 25.23 / 26.55 | 37,766 / 103,806 / 21,437 |
| New layouts, 23/23 | Baseline and all arms | 38.68 / 40.03 | 19.95 / 20.82 | 1,547 / 3,849 / 1,056 |
| Additional angles, 69/69 | Baseline and all arms | 41.65 / 45.08 | 24.62 / 27.08 | 5,124 / 11,968 / 2,392 |
