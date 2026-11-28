# Golden wall ruler on Crane 081

**Reference-only experiment complete.** Crane's original vertical grid lines lean too far, and correcting their vanishing direction removes 229 of 287 net extra placements on the ordinary V2 build. The grid still has a local phase error. On the frozen 12-view pilot, supplying both true vanishing directions removes 2,937 net extras and loses 245 net correct placements against matched resampling. Keep `experiment/front100-perfect-grid-skew` experimental. The measured ordinary predictor remains Expanded Split-Border at `b0b6e3b`. No ordinary prediction code changed.

**Next planned test.** Estimate the vertical direction from long visible wall boundaries and test the measured change against the ordinary V2 exporter and material reader. Compare local seam agreement, correct placements and extras on Crane and the other frozen views. Water Tower 054 and Gabled Hall 066 are regression cases. **Challenger changes.** These gold answers diagnose two handoffs, grid fitting and downstream component selection. They supply no source-only challenger.

## Crane's grid before assembly

V2 selected `mask-0` with 1,171 export-eligible cells. The reference plane at south-facing world z=1 owned 192,264 of its 208,882 support pixels. The source-only anchor is pixel (460.5, 323.5), the supported pixel closest to the componentwise median support location. At that pixel the original U/V directions differed from the gold tangents by 0.21°/7.28°. The original block widths were 14.56/14.50 px against 13.98/14.65 px on the reference grid.

The skew-only arm supplies both vanishing directions while preserving the original local axis lengths and the chart coordinates at the anchor. Individual U and V arms supply just one vanishing point. The local-angle arm changes only the two tangent directions at the anchor. The convergence arm changes only the two coefficients of the centered homography's projective denominator. The full-grid arm also supplies both physical pitches and the true cell-boundary phases.

| Intervention on Crane 081 V2 | Median / 90th percentile numbered corner error, px | Strict / facade placement F1 | Strict / facade position-plus-ID F1 | Correct / missed / extra |
|---|---:|---:|---:|---:|
| Ordinary build, untouched packet | 18.24 / 73.06 | 54.33% / 60.59% | 9.53% / 10.62% | 884 / 1,199 / 287 |
| Identity resampling | 18.24 / 73.06 | 54.33% / 60.59% | 1.72% / 1.92% | 884 / 1,199 / 287 |
| Gold U direction | 22.02 / 73.01 | 53.11% / 59.29% | 0.00% / 0.00% | 857 / 1,226 / 287 |
| Gold V direction | 6.98 / 15.15 | 58.73% / 66.05% | 3.04% / 3.41% | 890 / 1,193 / 58 |
| Gold local angles | 14.89 / 53.06 | 56.60% / 63.29% | 0.06% / 0.07% | 900 / 1,183 / 197 |
| Gold convergence | 17.38 / 52.74 | 55.18% / 62.03% | 0.53% / 0.59% | 839 / 1,244 / 119 |
| Gold U and V directions | 6.53 / 19.38 | 58.62% / 65.95% | 0.07% / 0.07% | 886 / 1,197 / 54 |
| Full gold grid | 0.00 / 0.00 | 60.10% / 67.52% | 49.18% / 55.25% | 919 / 1,164 / 56 |

The corner measurements use 866 visible corners with at least three distinct first-hit face owners nearby. Numbering uses a signed axis permutation and the nearest integer translation at the shared anchor. This measures accumulated displacement of corresponding corners. The median perpendicular error on numbered constant-U/constant-V seams falls from 16.97/4.66 px to 5.88/1.51 px with both vanishing directions corrected. These use 6,461 samples on 939 constant-U edges and 6,142 samples on 903 constant-V edges with two distinct coplanar first-hit neighbors.

Distance to the nearest grid intersection, allowing the wrong cell number, rises from 4.65 to 5.44 px median. With skew alone, the median best native cell-to-face intersection over union changes only from .391 to .395. The count of cells at or above .80 falls from 63 to 21. Full gold produces a median of 1.00 and 920 such cells. This distinction matters for texture crops. The inside of one block can look like a plausible part of its neighbor even after the general lean is corrected.

Across independently registered builds, both gold directions recover 86 previously missed correct positions and lose 84 previously correct ones. They add 15 extras and remove 248. The wall remains selected in every Crane arm.

## The retained DA3 wall in the reported image

The earlier DA3 contraction trace shows an expanded 1,169-cell wall and a contracted 24-cell alternative. These measurements use the archived retained wall before contraction. The current V2 build above is a separate packet. On the DA3 retained wall, median/90th-percentile numbered error is 19.28/73.22 px originally and 6.99/21.11 px after gold skew. Identity has 882 correct positions and 287 extras. Supplying just the V direction produces 890 correct and 59 extras. Both directions produce 882 correct and 56 extras. Full gold produces 917 correct and 61 extras. The identity resampler and untouched packet have identical decoded positions here.

The colors alone overstate exact block-type accuracy. For each eligible projected cell, we counted native pixel centers and compared its predicted ID to the visible face with largest pixel overlap. The unmodified DA3 wall matched 260 of 1,169 cells (22.2%). Among cells with a single face covering at least half the footprint on the measured wall it matched 204/810. The dominant faces included 888 quartz bricks, 226 polished diorite and 55 deepslate tiles. The chart predicted 36 block types. On ordinary V2 the same measures are 235/1,171 and 180/808. Of the 63 V2 cells with at least .80 overlap by intersection over union, 39 had the correct best-overlapping-face ID. With full grid and the diagnostic reader, 752/920 such cells had the correct ID. [V2 native ID counts](skew-native-ids.json) · [DA3 retained native ID counts](skew-da3-retained-native-ids.json)

## Source, reference and replay boundaries

The frozen pilot contains 12 full-block noon views from Floating Front 100. On each, choose the ordinary selected local-atlas wall with the most export-eligible cells. For a depth fragment, intersect the parent native surface with the fragment's own cell footprint. Freeze this source support and every other chart. Select the reference plane with the most first-hit pixels in this support. Fit the gold homography directly from the recorded camera and axis-aligned block coordinate basis, then validate it against recorded projected corners. Maximum discrepancy over all 12 planes is below 5 × 10⁻¹⁰ native pixels. Actual first-hit owners and depth are independently validated.

Every replacement uses the same native-mask center, 3.5 px minimum side and 78% coverage checks, sprite verification, sky-border filter, assembly and Java pack decoding. Identity uses the same homography as the ordinary packet. It repeats the diagnostic sprite verification used on changed homographies. On Crane it assigns IDs confidently to just 35 of 1,171 cells, while all 1,171 have an assignment in the ordinary packet. Compare skew to identity for the geometric intervention and keep this material handoff visible. All 12 untouched packets reproduced the ordinary serialized assemblies and local decoded positions and IDs. A second 48-arm replay reproduced every chart, oriented packet, assembly, registered placement file and decoded pack.

Six full-grid replacements displaced the original primary from the winning component. These were Observatory 008, Bell Tower 034, Water Tower 040, Viaduct 049, Gabled Hall 066 and Vault 070. Water Tower 054 illustrates a different failure. Its source pitches were already about twice the projected block width. Holding them fixed with exact skew lost 150 correct positions and removed 56 extras. The full grid gained 545 correct positions and added 444 extras over identity. Gabled Hall 066 had only 51.4% of support on its dominant plane. Correcting skew lost a selected neighbor and 81 correct positions while removing 222 extras. Together those two cases account for 231 of the 245 net lost correct positions. [Per-view metrics, alignments, native samples, decoded digests and selections](results.json)

## Reproduction

Use the shared Java 26.3 atlas through `MCIR_PREPARED_ATLAS_26_3` and the OpenCV and ONNX Runtime fixture packages in `PYTHONPATH`. The commands use the stable checkout's private saved runs. Choose a fresh output directory.

```powershell
$runs = 'C:/code/minecraft/minecraft-image-reconstruction/runs'
$ordinary = "$runs/front100-expanded-split-border-20261128"
$da3 = "$runs/front100-perfect-handoffs/contraction-neighbor-guard/da3"
$frames = "$runs/front100-perfect-handoffs/grid/lattice/fixtures.json"
$testRun = "$runs/front100-grid-skew-round/reproduction"
python -m benchmark.front100_grid_skew --baseline $ordinary --fixtures $frames --out "$testRun/v2" --arm noop identity skew exact --workers 4
python -m benchmark.front100_grid_skew --baseline $ordinary --case front-081-crane-full-noon --out "$testRun/v2" --arm skew-u skew-v center-tilt convergence
python -m benchmark.front100_grid_skew --baseline $da3 --case front-081-crane-full-noon --out "$testRun/da3" --arm noop identity skew-u skew-v skew center-tilt convergence exact
python -m benchmark.front100_grid_skew_results --v2 "$testRun/v2" --da3-retained "$testRun/da3" --fixtures $frames --out "$testRun/results.json"
python -m benchmark.front100_crane_native_ids --fixtures $frames --arms "$testRun/v2" --out "$testRun/v2-native-ids.json"
python -m benchmark.front100_crane_native_ids --fixtures $frames --arms "$testRun/da3" --out "$testRun/da3-native-ids.json"
python -m benchmark.front100_crane_grid_sheet --baseline $ordinary --experiment "$testRun/v2" --title "Expanded Split-Border (V2)" --output "$testRun/v2/labeled/front-081-crane-full-noon/golden-grid-crops.png"
python -m benchmark.front100_crane_grid_sheet --baseline $da3 --experiment "$testRun/da3" --title "DA3 retained grid before contraction" --output "$testRun/da3/labeled/front-081-crane-full-noon/golden-grid-crops.png"
```

## Floating branch scorecard

Expanded Split-Border on `main` is the integration baseline, measured at `b0b6e3b`. The benchmark scripts use `e5d37d6` as their base. All 12 views here are from the frozen diagnostic pilot, and every row uses the same views. Correct, missed and extra columns count strict placements. The intervention delta columns use matched identity resampling. Production behavior stayed on `main`; reference-only tools and numbers belong on the experiment branch.

| Role and intervention | Strict / facade placement F1 | Strict / facade position-plus-ID F1 | Correct | Missed | Extra | Δ correct / extra vs identity |
|---|---:|---:|---:|---:|---:|---:|
| Baseline, verified ordinary packet | 18.61% / 19.11% | 2.25% / 2.31% | 2,510 | 7,856 | 14,100 | +1 / +3 |
| Experiment, identity resampling | 18.60% / 19.10% | 0.31% / 0.32% | 2,509 | 7,857 | 14,097 | 0 / 0 |
| Experiment, gold skew | 19.03% / 19.60% | 0.04% / 0.04% | 2,264 | 8,102 | 11,160 | −245 / −2,937 |
| Experiment, full gold grid | 33.80% / 35.25% | 18.62% / 19.45% | 2,834 | 7,532 | 3,569 | +325 / −10,528 |
