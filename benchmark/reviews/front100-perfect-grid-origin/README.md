# Front 100 visible grid origin and owner cells

**Decision for the next round**

Keep Expanded Split-Border on `main`. Keep this branch experimental. Moving the current grid origin alone loses eight net correct blocks on the two selected images, even when the shift is fitted to the measured native seams. The complete visible lattice and wall membership together gain 21 correct positions, eliminate 102 extras and recover 94 additional exact block IDs. Test whether a source-only cue distinguishes the complete 2D lattice from texture repeats, then test whether photographed boundary cells survive sampling. No reconstruction behavior landed on `main`.

## What moved on the photographed walls

Replayed the frozen 12-frame clean noon pilot using the benchmark code from `b7ce32d`. The engine, runtime, assembly, resampler and scorer at that base match integration revision `e5d37d6`. Checked the original source eligibility on all 12 hash-matched DeepLSD fields. It selected only the two test images below. The archived identity assembly matched the ordinary assembly and decoded export on all 12. On the ten inactive cases the archived source chart, assembly and decoded coordinates and IDs also matched. Those ten exports are carried forward in every pilot-wide score. [Measurements, per-arm scores, hashes and eligibility](results.json)

Both interventions selected the vertical chart axis. At each supported native pixel, the recorded first-hit face determined its signed plane and depth. We intersected the predicted native surface mask with the incumbent's exported UV footprint, then identified the dominant wall by pixel count. The reference pose reprojected world corners to within 0.000001 pixel of the recorded corners. We sampled distinct coplanar shared seams at nine central positions. Each sample required visible first-hit neighbors on both sides inside the original support. The error is the native perpendicular distance from the measured seam to the candidate grid line with the nearest chart coordinate. Each sample has equal weight.

| Chart and observed plane | Share of original footprint | Seams / samples | Predicted cells per true vertical block, median (10th–90th percentile) | Mean seam error, old → DeepLSD half-shift | Best periodic shift / error |
|---|---:|---:|---:|---:|---:|
| Vault 014, mask-0-wall-0, south at z=1 | 96.1% | 19 / 169 | 2.11 (2.03–2.19) | 7.11 → 4.76 px | −0.300 / 1.23 px |
| Windmill 055, mask-0, south at z=3 | 65.8% | 19 / 153 | 1.23 (1.10–1.55) | 9.13 → 18.43 px | +0.106 / 6.62 px |
| Windmill 055, same chart, south at z=1 | 28.6% | 8 / 72 | 1.43 (1.29–1.44) | 20.47 → 1.98 px | −0.494 / 1.90 px |

The periodic search used 0.001 incumbent-cell increments on the selected axis. The earliest failure on Vault was block size. A fine grid can run close to real edges while inserting an extra line inside every block. Windmill combined separate parallel depths with opposite preferences. We required 80% of original pixels on the chosen plane, 80% of seam samples within an eighth of a cell, and 10th–90th percentile pitch within 12.5% of a true block for a single fixed-pitch phase to be meaningful. Neither chart met those checks. The best fixed-pitch shifts are approximations. They are not exact grids.

## What reached the pack

All arms kept the ordinary horizontal-face generation, joins, group selection, block matcher, pack writer and scoring. Every run selected the same single active chart per image, with no joins or conflicts. The other three chart packets in each frame remained unchanged. Portable source evidence reproduced the writer's selected chart, UV, local XYZ and material for every decoded position. The ordinary evaluator chose one whole-build translation for each arm. The exact lattice chose Vault [5392,159,1] and Windmill [21128,148,3], stable across ownership and coverage variants. Direct comparison with the recorded face owner verified every one of the 99 whole-wall exports landed on its own visible block and matched its actual block ID.

| Handoff | Vault correct / extras | Windmill correct / extras | Two-frame exact IDs |
|---|---:|---:|---:|
| Ordinary Expanded Split-Border | 40 / 76 | 38 / 26 | 5 |
| Same resampler, original grid | 40 / 76 | 38 / 26 | 2 |
| DeepLSD half-cell shift | 36 / 53 | 30 / 17 | 0 |
| Best phase-only fit on dominant plane | 36 / 53 | 34 / 26 | 0 |
| Best phase + fitted pitch on the chosen axis | 10 / 13 | 25 / 15 | 0 |
| Exact two-axis projected lattice, original predicted footprint | 18 / 0 | 25 / 9 | 43 |
| Same exact lattice, pixels restricted to the matched first-hit plane | 18 / 0 | 25 / 0 | 43 |
| Same exact lattice and ownership, coverage threshold 0.55 | 31 / 0 | 29 / 0 | 60 |
| Same exact lattice, every visible owner in the old footprint | 31 / 0 | 33 / 0 | 64 |
| Same exact lattice, every first-hit owner on the whole matched wall | 36 / 0 | 63 / 0 | 99 |

The true 2D homography came from one recorded wall in each image. An integer permutation, sign and translation matched the numbering to the incumbent grid. Every supplied face projected to one distinct unit cell. The exact wall arms altered only the active chart. The original source support still contained pixels from other depths on Windmill. Supplying pure owners removed nine extras. Ordinary resampling on the exact grid still dropped cells before assembly.

* **Vault.** The old footprint saw 31 wall cells. All 13 discarded owner cells passed the center and 3.5-pixel size requirements and failed the 78% coverage threshold. For example, block [5381,157,0] contributed 1,083 native pixels with a 42-pixel minimum edge, but only 32 of 49 coverage samples. Lowering the threshold to 55% recovered all 13. The rest of the same visible wall contributed five additional cells.
* **Windmill.** The old footprint saw 33 dominant-wall cells. Six discarded owner cells passed the center guard and failed coverage. Two lacked a supported center. A 55% threshold restored four cells. Two remaining centered cells each had 24/49 samples. The rest of the same visible wall contributed another 30 cells.
* **Material and component ownership.** Identity resampling changed the IDs at 74 retained Vault positions and 58 Windmill positions. Three previously exact Windmill IDs were lost. All changes belonged to the active chart. On the ordinary source charts, none of 116 Vault or 64 Windmill grid cells overlapped its visible center face's full projected footprint at IoU ≥0.80. The complete lattice and photographed owner cells restored the material match through ordinary atlas sampling.

**Footprint bypass.** The historical refitter limits the predicted mask to the union of old exported cells. We disabled just that restriction while retaining the original predicted scene mask, center, coverage, sky, joins and export. At the best phase Vault reached 41 correct / 86 extras and Windmill 37 / 26. At the actual half-shift they reached 42 / 98 and 32 / 22. Original-phase bypass matched identity-resampled positions. The bypass can restore some true cells at the price of admitting extras on Vault. The full set of paired outputs includes the distinct single-axis pitch arm. [Numeric evidence](results.json)

**Coverage factorial.** With the original footprint, grid and source-only atlas resampler, lowering the coverage minimum from 0.78 to 0.55 changed zero decoded coordinates or IDs on both frames. On the exact 2D lattice and native matched ownership it recovered 17 correct positions and 17 correct IDs with zero extras. Both thresholds require a supported center and a minimum 3.5-pixel cell edge. The intervention isolates a downstream guard on these two previously inspected buildings. Transfer to other buildings and source-generated accurate grids remains unmeasured.

## Reproduction

Use a checkout of this branch and the frozen Front 100 pilot fixture, prepared Java 26.3 atlas and Python environment documented by the preceding [DeepLSD experiment](../front100-deeplsd-phase/README.md). No live Minecraft session or network model inference is required.

```powershell
$sharedRuns = 'C:/code/minecraft/minecraft-image-reconstruction/runs'
$pilotFixtures = "$sharedRuns/front100-perfect-handoffs/baseline/fixtures.json"
$ordinary = "$sharedRuns/front100-expanded-split-border-20261128"
$line = "$sharedRuns/front100-pretrained-pilot/line"
$grid = "$sharedRuns/front100-perfect-handoffs/grid"
$arms = 'identity','half','origin','pitch-origin','identity-mask','half-mask','origin-mask','pitch-mask','lattice','lattice-owned','lattice-visible-cells','lattice-whole-visible-wall','identity-55','lattice-owned-55'
& $python -B -m benchmark.front100_perfect_grid_origin --fixtures $pilotFixtures --baseline $ordinary --line $line --out $grid --arms @arms
& $python -B -m benchmark.front100_grid_origin_trace --fixtures $pilotFixtures --baseline $ordinary --products $grid --review-json benchmark/reviews/front100-perfect-grid-origin/results.json
```

Each local arm has `fixtures.json` and `original/<frame>/` with the pack, source handoff, charts, assembly, aligned placements, score and portable evidence. The exact-grid arms also have `lattice.json` with visible owner-to-UV correspondence. `measure/` contains the seam samples' face-edge endpoints. `trace/<frame>.json` lists each altered coordinate, its source UV and ownership, registration and coverage vetoes. `eligibility.json` identifies each unchanged export and the live source gate result. The Git evidence contains numeric data only.

## Floating branch scorecard

Integration `main` at `e5d37d6`. Baseline predictor `b0b6e3b`. All scores below use the identical 12 clean full-block noon views. Ten inactive exports are carried forward from the checked baseline. The two activated frames were decoded after ordinary assembly and export. The measured baseline remains Expanded Split-Border. The complete wall result uses native reference geometry and ownership.

| Method | Strict F1 | Strict correct / missed / extra | Facade F1 | Facade correct / missed / extra | Strict / facade position + ID F1 | Δ correct / extra |
|---|---:|---:|---:|---:|---:|---:|
| Expanded Split-Border | 18.609% | 2,510 / 7,856 / 14,100 | 19.105% | 2,509 / 7,147 / 14,100 | 2.246% / 2.307% | — |
| Actual DeepLSD half-shift | 18.550% | 2,498 / 7,868 / 14,068 | 19.046% | 2,497 / 7,159 / 14,068 | 2.213% / 2.273% | −12 / −32 |
| Best fixed-pitch phase | 18.571% | 2,502 / 7,864 / 14,077 | 19.067% | 2,501 / 7,155 / 14,077 | 2.212% / 2.272% | −8 / −23 |
| Exact lattice and ownership, ordinary sampler | 18.443% | 2,475 / 7,891 / 13,998 | 18.938% | 2,474 / 7,182 / 13,998 | 2.541% / 2.610% | −35 / −102 |
| Exact lattice and ownership, 55% sampler | 18.558% | 2,492 / 7,874 / 13,998 | 19.055% | 2,491 / 7,165 / 13,998 | 2.666% / 2.739% | −18 / −102 |
| All observed owners within old footprint | 18.585% | 2,496 / 7,870 / 13,998 | 19.083% | 2,495 / 7,161 / 13,998 | 2.695% / 2.769% | −14 / −102 |
| Whole visible matched wall | 18.821% | 2,531 / 7,835 / 13,998 | 19.325% | 2,530 / 7,126 / 13,998 | 2.952% / 3.032% | +21 / −102 |
