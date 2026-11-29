# Learned block seams

The experiment finished with decoded comparisons. Jeremy has no action. A small RGB classifier learned to distinguish brick courses from shared block boundaries when given the correct pitch and direction. On the 14 held-out transfer layouts, automatic phase selection lost 11 correct blocks and removed zero extras.

**Promotion.** Keep both detectors on `experiment/floating-learned-block-seams`. Appearance Grid with guarded placement and projected atlas IDs remains the default at `c23fd2c`. **Challenger changes.** The experiment branch contains the two trained models and their scoring and replay scripts. Neither model entered the pipeline on main.

**Next planned test.** Use the trained hard-negative detector as a brick-specific tie breaker between two atlas-supported registrations of the same wall. Require both options to preserve photographed cells. Compare with keeping the incumbent on previously unexamined building families and measure decoded placements, IDs and extras. Planned.

## What the detector sees

The 8,305-parameter convolutional classifier sees a single 24 × 24 RGB strip. A candidate grid provides the direction and one-block pitch. The strip spans 0.88 block across the proposed boundary and 0.8 block along it. The scorer measures each candidate independently. The training target is a shared edge between two adjacent vertical faces on the same physical plane. Projected face corners locate the seam, and the first-hit face-ID image must confirm at least 97% of the sampled interior pixels on each side. The data omit horizontal faces and strips whose projected edge or width is under eight pixels. Native crops and their half-block alternatives come from the same screenshot.

The first model trained on 8,661 seam/half-block pairs from 72 noon layouts in ten official training families. The second trained on 4,599 nine-position seam examples from those families. It saw the strongest interior gradient among candidate offsets and a uniformly sampled interior offset as negatives. Both used 20 epochs and AdamW. All conditions of one family stayed together. Crane and Water Tower were reserved for validation. Vault and Windmill were held out for testing across three lighting conditions. The transfer panel contains 14 other layouts in five further families across four captures each. Arcade, Sawtooth and Terrace were excluded from that panel because their families appeared in training. The frame manifest records the screenshot and reference digests. [Manifest](manifest.json.gz) · [Training and sampling](../../floating_learned_seams.py) · [Nine-offset evaluation](../../floating_seam_localization.py)

The 36 KiB checkpoints trained in 3.55 and 3.38 seconds, respectively, on local CUDA PyTorch 2.11.0. These times exclude example extraction. Batched inference for 14,292 pre-extracted transfer strips took 0.095 seconds for the first model. Scoring all eligible original grid offers from native RGB, including source masks and sampling, took 31.09 seconds across the 112 validation, test and transfer captures. [Half-block model](seam-net.pt) · [Hard-negative model](seam-net-hard.pt) · [Device and timings](metrics.json)

## Which edge is the seam?

With the true direction and pitch supplied, each method compared the true edge with the midpoint of the adjacent photographed face. Ties receive half credit. The paired 95% intervals resample whole layouts, including all lighting and angle variants. They describe uncertainty across these layouts. Only two official test families and five transfer families were available.

| Panel | Seam pairs | Gradient | Half-block model | Gain, layout bootstrap |
| --- | ---: | ---: | ---: | ---: |
| Crane and Water Tower validation | 1,560 | 87.95% | 98.65% | +10.71 pp [5.78, 16.67] |
| Vault and Windmill, three lights | 4,830 | 86.33% | 97.95% | +11.63 pp [6.96, 16.75] |
| Five transfer families, four views per layout | 7,146 | 71.11% | 74.88% | +3.77 pp [−1.79, 9.35] |
| Transfer, both sides the same brick material | 1,003 | 76.42% | 97.41% | — |
| Transfer, both sides the same other material | 5,947 | 69.33% | 70.37% | — |

Watchpost was the exception among the transfer families. Pair accuracy fell from 77.98% to 70.90%. The gallery shows an illustrative correction on brick and an error on a smooth, nearly uniform surface. [Frame results](frames.json.gz) · [Bootstrap](layout-uncertainty.json)

![Two pairs of native photographed block seams](learned-block-seams.jpg)

## Locating the line within one block

A stricter trial offered nine positions from −½ to +½ block at eighth-cell spacing. The RGB classifier received neither the candidate index nor the recorded position. The recorded pitch, direction and approximate location still defined the search region. The table gives the share for which the true seam scored highest. Ties divide credit across tied positions.

| Panel | Seams | Gradient | Half-block model | Hard-negative model |
| --- | ---: | ---: | ---: | ---: |
| Validation | 871 | 72.27% | 65.56% | 93.11% |
| Vault and Windmill, three lights | 2,655 | 70.13% | 61.62% | 89.91% |
| Five transfer families | 3,584 | 45.40% | 40.29% | 50.75% |
| Transfer, same brick on both sides | 499 | 44.79% | 49.30% | 90.18% |
| Transfer, same other material on both sides | 2,979 | 43.90% | 37.76% | 42.50% |

On the transfer brick subset, the hard-negative model's mean absolute error was 0.042 block, versus 0.197 for gradient. Across all transfer seams the corresponding errors were 0.144 and 0.188. Lighting variants repeat the same buildings in the official test set. These are conditional seam measurements. The decoded tests below use screenshot-estimated charts. [Full localization results and per-frame metrics](localization.json.gz)

## Choosing among frozen source wall grids

Each historical independent-grid option supplies a homography from grid coordinates to the screenshot. The scorer compares seam and midpoint RGB strips on both axes within the source mask. A missing direction keeps the original offer. The table sums distinct first-hit faces matched at 0.8 native intersection-over-union per wall, so a face covered by two wall proposals may appear twice. Oracle means the best recorded overlap among the same offered homographies, including keeping the current one. It measures option headroom at this handoff.

| Family split | Eligible walls | Existing choice | Best offered, reference only | Gradient-dominated ranking | Learned-seam-dominated ranking | Atlas score with learned term |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Validation | 27 | 2,304 | 2,911 | 2,554 | 2,805 | 2,902 |
| Test, three lights | 80 | 4,699 | 5,171 | 3,694 | 3,941 | 4,737 |
| Transfer | 87 | 3,351 | 3,419 | 1,992 | 2,273 | 3,352 |

Validation selected a zero seam weight for the combined ranking. Forcing a weight of 0.1 produced the same aggregate match counts. The table's last column therefore has no demonstrated gain from learned evidence. The atlas-only rule with a 0.1 improvement margin accounted for 38 additional test matches and one transfer match. Pure seam preference was weaker than the saved incumbent. [Scorer](../../floating_seam_options.py) · [Source-only offer evidence](source-options.json.gz) · [Paired choices](decisions.json.gz) · [Oracle and rule results](option-metrics.json)

## Passing phase changes through assembly

The frozen half-block rule required at least eight interior strips on an axis and a mean probability gain over 0.20. Its gradient comparator required a gain above 0.03 in normalized gradient. On 14 validation, 42 test and 56 transfer captures, the first detector proposed five changes. Both Vault 084 corrections remained outside the selected assembly. The other three charts yielded zero cells after native sprite and appearance checks, so the fallback kept the initial chart. The hard-negative detector proposed four changes, all with zero surviving cells. Every output of both half-block experiments matched the current decoded baseline. [First model](half-phase-replay.json.gz) · [Hard-negative model](hard-half-phase-replay.json.gz)

The finer rule sampled eight phases, from −⅜ through +½ in ⅛-block increments, on the same observed cells. It required eight strips per axis, a 0.20 mean gain over the incumbent and a 0.08 margin over the runner-up. The gradient comparator used 0.03 and 0.01. Both methods kept the incumbent on uncertain axes. Every changed chart went through ordinary projected-cell resampling, sky and appearance filtering, assembly, guarded coplanar placement and projected atlas reassignment. Empty resamples kept the incumbent. Resampling the original phase reproduced each edited chart's original cell positions and materials. Each source frame with a proposed edit also reproduced the published baseline's decoded voxels, material IDs and scores before testing any change.

The finer detector edited two charts on the 100 noon screenshots. Gatehouse 093 remained outside assembly. Vault 098 kept 35 of 67 cells, gained five correct positions, lost 15, added 21 extras and removed 43. On the 14 distinct transfer layouts it touched six frames. Arcbridge 3 kept one of 29 cells and dropped from the assembly. It gained 18 correct positions under global registration and lost 29, with unchanged extras. All other transfer edits fell back. Over these two panels the gradient comparator always kept the original phase. [Full-noon replay](front-noon-phase-replay.json.gz) · [Transfer and held-out noon replay](hard-fine-phase-replay.json.gz) · [Reproduction commands](REPLAY.md)

## Floating branch scorecard

Integration revision `c23fd2c`, Appearance Grid with guarded placement and projected atlas IDs. Main kept its existing behavior. The table compares the same frames before and after the hard-negative detector's fine phase scan. Fixed noon includes the 72 training layouts and is reported separately from generalization. For unchanged charts, the scorer carried forward the verified baseline receipt. Changed frames used decoded pack comparison.

| Cohort and arm | Placement F1 strict / facade | Position + ID F1 strict / facade | Strict correct / missed / extras | Δ correct / extras |
| --- | ---: | ---: | ---: | ---: |
| Front 100 noon, baseline | 41.1635% / 43.3342% | 36.3053% / 38.2310% | 40,763 / 100,809 / 15,719 | — |
| Front 100 noon, fine phase | 41.1601% / 43.3309% | 36.3111% / 38.2374% | 40,753 / 100,819 / 15,697 | −10 / −22 |
| Held-out Front 100 noon only, baseline, 14 | 37.76% / 41.67% | 33.73% / 37.27% | 3,297 / 9,739 / 1,128 | — |
| Held-out Front 100 noon only, fine phase, 14 | 37.72% / 41.63% | 33.79% / 37.34% | 3,287 / 9,749 / 1,106 | −10 / −22 |
| Distinct unseen-family layouts, baseline, 14 | 42.97% / 44.53% | 24.88% / 26.10% | 1,081 / 2,271 / 599 | — |
| Distinct unseen-family layouts, fine phase, 14 | 42.62% / 44.17% | 24.54% / 25.74% | 1,070 / 2,282 / 599 | −11 / 0 |

The coarse half-block experiments tied baseline across all 42 held-out lighting views at 39.01% / 42.82% placement and 24.50% / 26.91% position + ID, with 10,786 correct, 28,322 missed and 5,402 extras. They also tied across 56 transfer views at 43.60% / 47.22% placement and 27.29% / 29.70% position + ID, with 4,335 correct, 9,485 missed and 1,730 extras. Both paired deltas were zero correct and zero extras. Decorative noon was unmeasured. [Full-noon totals](front-noon-phase-metrics.json) · [Fine phase by cohort](hard-fine-phase-metrics.json) · [Original coarse phase](half-phase-metrics.json) · [Hard-negative coarse phase](hard-half-phase-metrics.json)
