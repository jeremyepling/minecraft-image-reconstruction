# Can image lines distinguish the complete two-axis grid?

**Decision for the next round**

Keep Expanded Split-Border on `main`. Keep this branch experimental. Test Canny seam-versus-halfway contrast on options generated entirely from the screenshot. Retire DeepLSD distance as the sole chooser for these grids. Its field recognizes the measured Vault grid but prefers an alias on Windmill, even inside the correct wall. The candidate bank in this check included native measured homographies, so it measures discrimination when the correct answer is available. No source-generated lattice or export was changed. [Hypotheses, axis contrasts, sample counts and rankings](scores.json)

## Fixed comparison

The two previously activated pilot charts came from `experiment/front100-perfect-grid-origin` at `87679e3`. Every hypothesis sees the same native source pixels within the original predicted surface and incumbent footprint, eroded by a 5×5 square to suppress the outer rim. The main comparison uses only that source mask. Separate plane-specific diagnostic masks select recorded native first-hit owners inside the same region.

Each bank includes the incumbent, its DeepLSD half-shift, the exact dominant 2D projective grid, its three possible half-cell shifts, twice its line density on both axes, and half its line density at all four integer parities. Windmill adds the independently measured secondary-plane lattice. The scalar DeepLSD field and the OpenCV Canny distance transform (50/150 thresholds, Euclidean gradient) are native, clipped at five pixels. Each chart axis compares mean distance within 1.25 pixels of a grid boundary with mean distance in the same width halfway into a block. The difference rewards a true boundary and penalizes an interior texture line. Native band means normalize for sampled line length and count. Removing transverse seam intersections for both bands limits cross-axis contamination. The final score is the unweighted mean of the two axis contrasts. A positive value favors boundary lines.

An independent check weights DeepLSD line strength (5 − distance) by squared cosine between its cached tangent and the candidate's local perspective-correct tangent. A separate line-overlap F1 scores the union of both axes against native near-line pixels. Both use the same original masks. No scoring weights were selected on the target outcomes.

| Region | Native pixels | DeepLSD true grid rank / contrast (px) | Canny true grid rank / contrast (px) | Angle-weighted DeepLSD rank |
|---|---:|---:|---:|---:|
| Vault, source chart | 55,363 | 1/11 · +0.605 | 1/11 · +1.429 | 1/11 |
| Vault, dominant first-hit wall | 53,186 | 1/11 · +0.584 | 1/11 · +1.371 | 1/11 |
| Windmill, source chart (dominant grid) | 176,511 | 9/12 · −0.075 | 1/12 · +0.823 | 8/12 |
| Windmill, dominant first-hit wall | 115,023 | 11/12 · −0.344 | 1/12 · +1.144 | 11/12 |
| Windmill, secondary first-hit wall | 48,938 | 4/12 · +0.308 | 1/12 · +0.897 | 4/12 |

On Vault's source chart, the true-grid DeepLSD U/V contrasts were +0.723/+0.486. Twice the line density reached +0.450/+0.644, so the true-grid lead was just 0.058 pixel. Canny gave +1.487/+1.371. On Windmill's dominant plane the true-grid DeepLSD U/V contrasts were +0.003/−0.691. Shifting both true axes halfway into cells scored +0.413 overall and won. Canny gave the true grid +0.694/+1.593. On the secondary plane Canny gave +0.300/+1.494 to its own true lattice. Weighting DeepLSD by tangent agreement did not resolve the dominant-plane ambiguity.

Simple overlap with near-line pixels rewarded the double-density alias on both full source charts for both image cues. On Vault the DeepLSD overlap F1 rose from 0.287 for the exact grid to 0.439 for the dense alias. Image edges include internal block patterns, and line-overlap F1 counts those as targets. The signed halfway comparison is necessary for interpreting the Canny result on these two cases. Transfer to other buildings remains open.

## Reproduction

Use the same environment and private input directories as the [measured-grid replay](../front100-perfect-grid-origin/README.md).

```powershell
& $python -B -m benchmark.front100_lattice_cue_check --fixtures $pilotFixtures --baseline $ordinary --line $line --grid $grid --out "$sharedRuns/front100-perfect-handoffs/grid-hypothesis-check"
```

## Floating branch scorecard

Integration `main` at `e5d37d6` keeps Expanded Split-Border. On the identical 12 clean noon pilot views, the carried-forward `b0b6e3b` baseline scored **18.609% strict placement F1** (2,510 correct / 7,856 missed / 14,100 extra), **19.105% facade F1** (2,509 / 7,147 / 14,100) and **2.246% / 2.307% strict / facade position-plus-ID F1**. The cue comparison reads saved hypotheses and writes no placements. Its placement delta is unmeasured. On the two targeted frames the carried-forward strict baseline is 78 / 243 / 102. The preceding whole-visible-wall reference handoff gained 21 correct and removed 102 extras on those frames. No cue behavior landed on the integration branch.
