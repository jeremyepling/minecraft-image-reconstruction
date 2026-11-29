# Boundary directions and atlas harmonics

The two requested comparisons and the frozen transfer check finished. No action is needed from Jeremy. Keep the source-only changes on `experiment/floating-boundary-atlas-rulers`. The calculator improved the photographed geometry in each example, but the combined rule lost correct blocks on transfer. The original anchored Appearance Grid at `2dfdc52` remains the integration baseline.

## Cloister 3, cool palette, high right

The current M1 grid missed the horizontal wall direction by 14.02° at the median native cell. The vertical direction missed by 0.83°. Six long segments supported one vanishing direction and 13 supported the other. This experiment uses OpenCV LSD and the measured mask contour. Directions are fitted in perspective while holding both projected pitches at the central anchor. The best source seam translation moved the ruler +0.25 U and +0.125 V. The same-facing M4 chart implied pitch multipliers of 0.57 and 0.50 after extrapolating to M1. The pitch gate rejected that donor. The adjacent face offered insufficient evidence for a shared height transfer.

| M1 option | Native wall matches | Direction error U / V | Relative pitch U / V | Median absolute center error U / V, blocks |
|---|---:|---:|---:|---:|
| Current | 7 | 14.02° / 0.83° | 0.71 / 0.83 | 0.25 / 0.25 |
| Translation alone | 3 | 14.49° / 0.83° | 0.71 / 0.83 | See full receipt |
| Direction alone | 17 | 0.2° / 0.3° | 0.73 / 0.84 | See full receipt |
| Direction and translation | 17 | 0.17° / 0.37° | 0.73 / 0.84 | 0.25 / 0.27 |

The new ruler kept all 82 correct placements, removed 52 extras, added six extras, and lost 11 correct block IDs. Stable orientation and good corner phase are distinct achievements. The phase-only arm lost four native wall matches. The known M0/M1 assembly problem and undersized M1 pitch remain outstanding. [Cloister chart comparison](validation-cloister3-cool-high-right.png)

## Terrace 060, afternoon

M0's current projected pitches are 1.92 and 2.01 photographed blocks. The archived Expanded Split-Border chart measured 1.05 and 1.12. The current and archived homographies disagree by 3.36× in area at the same image anchor. The half-pitch alternative held the current directions, compared 16 two-axis atlas phases, and selected −0.25 U and −0.50 V in the smaller unit. The combined rule retained only new centers inside the incumbent's occupied chart cells.

| M0 option | Native matches | Relative pitch U / V | Decoded correct | Decoded extras |
|---|---:|---:|---:|---:|
| Current | 0 | 1.92 / 2.01 | 247 | 47 |
| Archived ruler resampled on current mask | 339 | 1.05 / 1.13 | 862 | 1,233 |
| Half-pitch, full observed mask | 243 | 0.96 / 1.00 | 1,064 | 1,548 |
| Half-pitch, occupied footprint | 87 | 0.96 / 1.00 | 644 | 532 |

The smaller phase-only search retained zero shift at current pitch. Half-pitch fixed local size. Its median absolute center phase error remained 0.31 U and 0.38 V blocks. The footprint-constrained arm gained 449 registered correct coordinates and lost 52. All 449 gains contained zero native pixels from the block credited at that registered coordinate. Here a native match requires a wall face to own a strict majority of the cell's pixels and its projected intersection-over-union to reach 0.50. [Terrace chart comparison](front-060-terrace-full-afternoon.png)

## Independent atlas check

We scored the same well-observed faces in the incumbent footprint under five projected crops. Recorded corners, identity, and first-hit ownership are used only in this audit. At least 90% of the pixels in a true face polygon had to hit that face, and at least 65% of its visible pixels had to lie inside the tested footprint. Up to 100 faces were sampled deterministically per view. Quarter shifts are in the evaluator face's chart axes. Entries give accepted / exact ID. [Crop and registered-coordinate receipts](crop-and-export-audit.json)

| Crop | Cloister, 80 faces | Terrace, 100 faces |
|---|---:|---:|
| True face | 56 / 56 | 98 / 98 |
| Shift U by ¼ block | 0 / 0 | 0 / 0 |
| Shift V by ¼ block | 0 / 0 | 0 / 0 |
| Double both pitches | 0 / 0 | 89 / 0 |
| Halve both pitches | 0 / 0 | 0 / 0 |

On Terrace, strong whole-sprite correlations at doubled pitch repeatedly returned the wrong material. On Cloister, the matcher accepted zero sampled cells from either the original or rotated grid. Access to a true unit crop changed the result on both walls.

## Frozen transfer and reproduction

Development used the two photographed targets and all three lighting variants of Gabled Hall 080. The candidate rule and transfer IDs were committed at `139d836` before scoring the 18 views. The 18 include related families and serve as a frozen transfer check on reviewed building types. No candidate was trained. The boundary arm changed Cloister 1 earth high-right, moving its native count from 12 to 13 and losing 43 correct exported positions and seven correct IDs. The other 17 views retained the same export. The harmonic gate abstained on all 18, including both afternoon Terrace examples. Three Gabled Hall development controls also tied. Depth fields and other line models were not independently rerun in this branch.

From the worktree, configure the pinned runtime as in `benchmark/FLOATING_SHARED_DATASETS.md`, then run the following with fresh output directories.

```powershell
& $benchmarkPython -B -m benchmark.floating_boundary_atlas_rulers $sourceRuns runs/rulers/round1 dev
& $benchmarkPython -B -m benchmark.floating_boundary_atlas_rulers $sourceRuns runs/rulers/round2 transfer
& $benchmarkPython -B -m benchmark.floating_boundary_atlas_audit $sourceRuns runs/rulers/round1 runs/rulers/audit
```

Source image, chart, archived chart, mask and reference hashes are in the per-view receipts. Changed predictions went through the ordinary assembler with anchored appearance joins and were scored from the decoded Java pack. Unchanged charts reuse the corresponding already-scored anchored pack. Both illustrative cases also independently redecoded and rescored both exports. [Development scores](round1-scores.json) · [Development receipts](round1-rows.json.gz) · [Transfer scores](round2-scores.json) · [Transfer receipts](round2-rows.json.gz)

**Next planned test.** Check whether a source tile stays consistent across multiple phases and adjacent faces after perspective correction, including known double-size false positives. Preserve the measured local scale while testing the material and origin handoffs independently. No further experiment is running on this branch.

## Floating branch scorecard

The table compares `2dfdc52` with the source-only combined challenger frozen at `139d836`. Counts are strict correct / missed / extra. Both F1 columns show strict / facade. Development added 397 correct placements and 439 extras. Transfer lost 43 correct placements and removed 28 extras. The challenger remains experimental.

| Cohort | Method | Placement F1 | Position + ID F1 | Placement counts | Position + ID counts |
|---|---|---:|---:|---:|---:|
| 5 development | Anchored Appearance Grid | 31.24 / 32.35% | 21.17 / 21.92% | 1,232 / 5,227 / 197 | 835 / 5,624 / 594 |
| 5 development | Combined | 37.35 / 38.54% | 22.86 / 23.59% | 1,629 / 4,830 / 636 | 997 / 5,462 / 1,268 |
| 18 frozen transfer | Anchored Appearance Grid | 45.38 / 47.72% | 40.03 / 42.10% | 7,685 / 17,777 / 726 | 6,779 / 18,683 / 1,632 |
| 18 frozen transfer | Combined | 45.22 / 47.56% | 40.07 / 42.15% | 7,642 / 17,820 / 698 | 6,772 / 18,690 / 1,568 |
