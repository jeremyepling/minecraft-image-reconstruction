# Canny chooser over seven source-derived grids

**Decision for the next round**

Keep Expanded Split-Border on `main`. Retire this seven-option chooser. Neither active frame contains a grid option that beats keeping the incumbent on strict placement F1. The earlier Canny result showed the field could recognize a supplied true grid. These incumbent-derived options failed to generate one. A future generator would need independent pitches, projective directions and separate wall depths, then show that it supplies geometrically valid photographed face cells before testing a larger chooser. [Decoded outputs, scores, source gate and ownership traces](results.json)

## Selection and matched controls

Canny was chosen after the [complete-lattice cue check](../front100-lattice-cue-check/README.md) on the same two buildings. This is a diagnostic on previously examined cases. The seven options and score were frozen before opening their decoded exports. Every option derives solely from the existing image-only chart.

1. Keep the exact original chart, including its prior block IDs.
2. Shift the original chart half a cell on U or on V, individually.
3. Double spacing on both axes, using each of the four integer incumbent-cell parities.

The old DeepLSD source gate determined eligibility on all 12 native fields. At eligible charts the chooser took the highest mean Canny seam-versus-halfway contrast over the two axes, reusing the preceding experiment's native region, bands, erosion and scoring. Ties retain the earliest option, with keep first. The native grayscale source and prior image-only handoffs were the sole inputs to option generation and selection. All six revised chart packets were generated before grading. Native world labels enter only the later score and trace. The unchanged chart bypasses resampling.

Two test charts activated. Observatory 008 was a live inactive control and reproduced its ordinary assembly and decoded export. The other nine inactive exports were carried forward after recomputing their gate. Both active keep controls reproduced their original assembly and all decoded positions and IDs.

| Case | Chosen option | Canny contrast | Baseline correct / extra | Chosen correct / extra | Exact IDs, baseline → chosen |
|---|---|---:|---:|---:|---:|
| Vault 014 | Double spacing, parity (0,0) | +0.384 px | 40 / 76 | 17 / 0 | 0 → 0 |
| Windmill 055 | Keep original and original IDs | +0.401 px | 38 / 26 | 38 / 26 | 5 → 5 |

Vault's keep score was −0.329 px. Double spacing with parity (1,0) was close at +0.366 and exported 21 correct / 0 extras. Neither doubled option approached the original strict F1 (23.669%). The winner retained 17 chart cells and all landed somewhere in the visible target. None landed on its own center pixel's recorded first-hit block. All 17 material assignments fell back and none matched. Its median projected cell IoU with the native center face increased from 0.16 to 0.33. Across all seven options, zero active-chart cells reached 0.80 IoU on either frame. The per-frame strict F1 chooser selects keep on each image. Choosing across the two views jointly to maximize pooled strict F1 instead selects Vault half-V and Windmill keep. That moves the pair from 31.138% to 31.224%, with four fewer correct positions and 23 fewer extras.

Windmill's four double-spacing options left 9–11 cells on the altered active chart. Ordinary component selection then chose the unchanged 12-cell neighbor `mask-3` instead. All four exports scored 12 correct, 0 extras and 12 exact IDs. Those IDs belong to the selected neighboring wall. The source chooser kept the incumbent `mask-0` and preserved all 64 exported positions, including 38 correct positions and five exact IDs.

## Reproduction

Start from this branch and use the [measured grid replay environment](../front100-perfect-grid-origin/README.md). Ordinary prediction is guarded by the repository's image-only context. `results.json` and the numeric trace contain no images.

```powershell
$options = "$sharedRuns/front100-perfect-handoffs/canny-grid-options"
& $python -B -m benchmark.front100_canny_grid_options --fixtures $pilotFixtures --baseline $ordinary --line $line --out $options
& $python -B -m benchmark.front100_canny_option_report --products $options --baseline $ordinary --output benchmark/reviews/front100-canny-grid-option-chooser/results.json
```

The local results include `selected/original/<frame>` with the source handoff and mobile receipts. Each option folder contains the ordinary charts, oriented charts, assembly, datapack, aligned placements and score on the two active frames.

## Floating branch scorecard

Integration `main` at `e5d37d6` retains Expanded Split-Border. Measured predictor `b0b6e3b`, frozen 12 clean full-block noon views. Nine inert cases use the checked ordinary exports. The other three were decoded after assembly, including the inactive control. Only Vault changed. These numbers exclude the fixed-104 production series.

| Method | Strict F1 | Strict correct / missed / extra | Facade F1 | Facade correct / missed / extra | Strict / facade position + ID F1 | Δ correct / extra |
|---|---:|---:|---:|---:|---:|---:|
| Expanded Split-Border, carried forward | 18.609% | 2,510 / 7,856 / 14,100 | 19.105% | 2,509 / 7,147 / 14,100 | 2.246% / 2.307% | — |
| Source-only Canny chooser | 18.507% | 2,487 / 7,879 / 14,024 | 19.002% | 2,486 / 7,170 / 14,024 | 2.255% / 2.316% | −23 / −76 |

Exact IDs remained at 303 across the pilot. The slight rise in position-plus-ID F1 comes from 99 fewer exported positions. No chooser behavior landed on the integration branch.
