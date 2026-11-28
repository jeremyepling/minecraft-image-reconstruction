# Front 100 Perfect handoff round

## Decision for the next round

Keep Expanded Split-Border with Depth Anything V2 as the default on `main`. Carry forward the exact-grid and Crane diagnostics and the verified model fields. Retire the tested fixed-phase, Canny option and broad contraction rules as production candidates. The DA3 wall-order and wall-partition-only trials give no exported recovery. The largest verified opportunity is generating a well-spaced grid for a single observed wall and preserving its visible cells through the resampler. Keep the exposed downstream mechanisms as regression cases.

This round follows the [pretrained model pilot](https://github.com/jeremyepling/minecraft-image-reconstruction/blob/fdade28eb96898737553ea336b085423fa68e3c1/benchmark/reviews/front100-pretrained-pilot/README.md). It asks whether an exact grid-origin or wall-depth-order answer survives the current pipeline, and where a loss starts. The ordinary baseline is Expanded Split-Border, measured at `b0b6e3b` and verified against integration revision `e5d37d6`.

## Frozen inputs

- **Cohort.** The same 12 of 100 full-block noon screenshots in Floating Front 100 v1, with frozen fixture SHA-256 `14d3eabb595f62fe36babd0aa0d24c55b0e586476b00d8d0bfb3b4ad8e79ede0`. These are previously inspected screening cases. Decorated noon was outside this round.
- **Scoring.** Decode the Java 26.3 pack, register orientation from the source anchor and fit a single translation for the whole build. Keep that translation for exact block ID scoring. Evaluate only the visible reference supported by the supplied image.
- **Replays.** Check the ordinary input through the intervention path before changing a field. Focused diagnostics report their exact touched frames. Any broader score carries the identical unused cases forward and states their count.

All 12 baseline exports were nonempty and had resolved orientation. The frozen baseline has 314 retained masks, 11 of 314 counts with both dimensions, 40 of 44 oriented charts, 14 of 40 selected charts, 2 recorded joins and 303 exact material IDs among 2,510 correct placements.

## Perfect from this stage

### Grid origin, pitch and visible cell membership

The original DeepLSD adapter activates on two test views. Vault 014 moves the sampled seams closer, from 7.11 to 4.76 pixels mean perpendicular error, while the existing chart still spans 2.11 predicted cells per true block. Windmill 055 combines two depth planes. The half-cell shift lowers seam error from 20.47 to 1.98 pixels on the smaller plane and raises it from 9.13 to 18.43 pixels on the larger one. A single exact phase is unavailable for either full original chart at its fixed pitch and support. Fitting the best conditional phase still loses eight net correct positions. [Grid experiment](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/front100-perfect-grid-origin)

Neither case loses a join or switches selected neighboring chart during the phase replays. At the reference lattice and first-hit surface footprint, the ordinary resampler leaves out 13 Vault cells and eight Windmill cells that belong to that visible wall. Relaxing the 7×7 footprint coverage threshold from 78% to 55% recovers 17 correct cells with zero extras on the exact lattice and leaves the ordinary geometry unchanged on this pair.

Supplying exact visible owner cells inside the inherited footprint places 64 correct blocks with zero extras. Expanding to all first-hit cells on the same observed walls places 99 correct blocks with zero extras. The ordinary atlas matches all 99 material IDs. Windmill 055 recovers 30 additional visible owners once the inherited footprint is lifted. On the active pair the whole-wall replay gains 27 correct positions, loses six and removes all 102 baseline extras. The remaining 10 pilot views carry forward their verified ordinary packs.

Matching the independently decoded source-only exports to the exact observed wall identifies what one model already achieves. On Windmill 055, full DA3 recovers all 63 of that wall's exact positions, with 62 exact IDs and 10 extras. V2 and DA3 only at the wall partitioner both recover 38 of those same positions and five IDs. The full DA3 gain on this image reaches the target wall in export.

| Grid intervention on Vault 014 and Windmill 055 | Strict / facade placement F1 | Strict / facade position + material F1 | Strict correct / missed / extra |
| --- | ---: | ---: | ---: |
| Ordinary baseline | 31.14% / 31.45% | 2.00% / 2.02% | 78 / 243 / 102 |
| Original phase, identity resampler | 31.14% / 31.45% | 0.80% / 0.81% | 78 / 243 / 102 |
| Saved source-only DeepLSD half phase | 28.88% / 29.20% | 0.00% / 0.00% | 66 / 255 / 70 |
| Best conditional origin, fixed pitch | 29.79% / 30.11% | 0.00% / 0.00% | 70 / 251 / 79 |
| Chosen-axis pitch plus origin | 18.23% / 18.47% | 0.00% / 0.00% | 35 / 286 / 28 |
| Exact two-axis lattice, ordinary footprint | 23.06% / 23.37% | 23.06% / 23.37% | 43 / 278 / 9 |
| Exact lattice and first-hit wall footprint, 78% coverage | 23.63% / 23.96% | 23.63% / 23.96% | 43 / 278 / 0 |
| Exact lattice and first-hit wall footprint, 55% coverage | 31.50% / 31.91% | 31.50% / 31.91% | 60 / 261 / 0 |
| Exact visible owner cells within inherited footprint | 33.25% / 33.68% | 33.25% / 33.68% | 64 / 257 / 0 |
| Exact visible owner cells on whole matched wall | 47.14% / 47.71% | 47.14% / 47.71% | 99 / 222 / 0 |

The footprint bypass is a separate control. Using the full predicted surface at the best fixed-pitch origin restores eight correct positions and adds 33 extras versus the restricted origin arm. Starting from the original phase with the same bypass ties the ordinary geometry. These results motivate preserving observed support when the grid is reliable.

### Signed depth at the active wall-split consumer

The ordinary assembler receives no raw depth field. The nearest active sign-sensitive consumer is the wall splitter before counting. It compares a signed local edge vote with a broad relative offset. Replaying only the sign keeps the incoming V2 masks, proposals and other depth values fixed.

On all 12 views, six proposals had a sign-bearing edge vote. Only two could be certified from different visible same-facing walls. Both are on Water Tower 040 and both models already agree with the reference. The exact-sign, DA3-sign and V2 controls all reproduce the ordinary decoded exports. Deliberately reversing the two known signs on Water Tower changes which partition wins. Strict placement F1 rises from 15.60% to 61.43% as correct blocks drop from 51 to 43 and extras drop from 517 to 11. The physically wrong sign suppresses one over-dense grid. This checks that the intervention was active and exposes a downstream interaction. [Wall-order experiment](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/front100-perfect-wall-order)

### Crane contraction

On Crane 081, the full DA3 replay grows the larger wall chart to 1,169 cells before the contraction changes it to 24. The accepted contraction resembles a bone-block tile and has strong borders and zero corroborating neighbors. Its quad spans 102 distinct first-hit face IDs. Bypassing this one contraction sends the recovered chart through ordinary assembly and export. Correct placements recover from 132 to 882, compared with 884 under V2. The bypass restores 758 positions and loses eight versus full DA3, with 274 net extras restored. It recovers 750 of the 752 net lost correct placements.

Crossing early V2/DA3 with late V2/DA3 on Windmill 055, Vault 070 and Crane 081 isolates the input that triggers these differences. Either early-DA3 arm reproduces full DA3 and either early-V2 arm reproduces V2. Later chart-partition eligibility is absent on these three frames. [Crossed depth replay](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/front100-da3-depth-stage-isolation)

## Source-only follow-ups

### Contraction corroboration

The source-only rule holds the grown chart when the contraction's proposed block pitch is at least four times larger in both axes and has zero corroborating neighbors. On the pilot it changes DA3's Crane chart and reproduces the single-chart bypass. It adds 750 net correct blocks and 274 extras against full DA3. The V2 exports tie the ordinary build on all 12. Full DA3 with this guard still trails V2 placement on the pilot, with 254 fewer net correct positions and 1,570 fewer extras. [Guard experiment](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/front100-contraction-neighbor-guard)

On all 24 stock V2 contraction controls, it adds 845 net correct blocks and 7,701 extras. On five DA3 controls from families outside the pilot, it adds 106 net correct blocks and 4,992 extras. Retire the broad guard. Preserve Crane 081 and the V2 Skybridge 087 recovery as regression cases for a future rule that independently verifies the incumbent pitch. Keep Arcade 043, Sawtooth 016 and Gatehouse 023 as controls for over-expansion.

### DA3 inside only the wall partitioner

Hold the incoming V2 masks, source proposals and rectangles fixed. Give the entire DA3 depth estimate only to the wall partitioner's existing scorer. The model separates 853 of 31,422 independently labeled same-parent distinct-wall pixel pairs versus 513 under V2. False separations of same-plane pairs rise from 1,761 to 1,868 among 2,334,790 pairs. Seven outgoing supports change. Eleven decoded runs tie and the train Viaduct 049 export keeps all correct positions while adding 78 net extras. Validation and test tie. This version does not deliver additional correct exported blocks. [Wall partition experiment](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/front100-da3-wall-partition-only)

The separate per-frame selection of the best existing component produces identical scores for the 38 ordinary and 37 DA3 component options. It reaches 33.06% / 34.78% strict / facade placement F1 and 4.67% / 4.91% position-plus-material F1, with 2,380 / 7,986 / 1,650 strict correct / missed / extra. It loses 130 net correct and removes 12,450 net extras. The new Gabled Hall 066 children are each smaller than the selected output in correct positions. Joining them at a shared offset remains unmeasured.

### Whole-grid cue check

Give DeepLSD and Canny the same frozen lattice hypotheses, including measured-reference lattices, incumbent charts and plausible phase and pitch aliases. Weight comparable image bands so a dense lattice does not win purely by drawing more lines. On Vault, DeepLSD ranks the true lattice first of 11. On the mixed Windmill chart, it ranks the dominant true lattice ninth of 12. Canny seam-versus-halfway contrast ranks the applicable true lattice first on both chart regions and the isolated planes. This checks the ranking cue with known proposals. Its result does not imply that source-only geometry can produce those proposals. [Lattice cue check](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/front100-deeplsd-grid-hypothesis-check)

### Source-only Canny option chooser

Offer seven screenshot-derived possibilities from each incumbent chart: keep, two single-axis half-cell offsets, and two-times spacing on four parities. The source-only Canny ranker chooses a larger pitch on Vault and retains Windmill. It loses 23 correct blocks and removes 76 extras on Vault. The live Observatory control and nine other inactive views preserve their ordinary geometry and IDs. None of the 14 generated chart options achieves 80% footprint overlap for a cell with its own native face. The per-frame correctly-placed and strict-F1 choosers both keep the original charts. The pooled strict-F1 chooser on the active pair reaches 31.22% from 31.14% by losing four correct positions and removing 23 extras. Keep the cue result as evidence for evaluating new proposals. [Canny chooser](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/front100-canny-grid-option-chooser)

## Reference-only whole-export selection

The scorer independently decoded all 36 saved packs from Expanded Split-Border, the DeepLSD phase trial and the DA3 full-field trial. It offered all three packs on each view, including the incumbent. This measures the opportunity within the saved whole-export options using visible reference answers.

| Reference decision | Strict / facade placement F1 | Strict / facade position + material F1 | Strict correct / missed / extra | Correct gained / lost | Extras added / removed |
| --- | ---: | ---: | ---: | ---: | ---: |
| Keep the original on all 12 | 18.61% / 19.11% | 2.25% / 2.31% | 2,510 / 7,856 / 14,100 | 0 / 0 | 0 / 0 |
| Maximize pooled strict placement F1 | 20.06% / 20.64% | 2.78% / 2.86% | 2,508 / 7,858 / 12,133 | 48 / 50 | 2,633 / 4,600 |
| Maximize correct positions, then remove extras | 19.97% / 20.53% | 2.73% / 2.80% | 2,549 / 7,817 / 12,619 | 42 / 3 | 2,603 / 4,084 |

Both selectors use DA3 on Windmill 013, Bell Tower 034, Windmill 055 and Sawtooth 100. The F1 selector also uses DA3 on Water Tower 040, where it trades 41 correct positions for 486 fewer extras. Neither selects a DeepLSD export. The correct-first choice locates a smaller cross-building opportunity worth tracing, especially on the two windmills. The distribution of gains calls for focused measurements before training a whole-build selector. [Verified selector receipt](bounded-export-chooser.json)

## Floating branch scorecard

Same 12 Front 100 full-block noon views from the 100-view release. The ordinary predictor measured at `b0b6e3b` was verified at `e5d37d6` and is carried forward. Where stated, focused output comparisons carry the other ten images from that ordinary arm. The source-only challengers and reference interventions are both archived. The runtime default stays on `main`.

| Method | Strict / facade placement F1 | Strict / facade position + material F1 | Strict correct / missed / extra |
| --- | ---: | ---: | ---: |
| Baseline · Expanded Split-Border with V2 | 18.61% / 19.11% | 2.25% / 2.31% | 2,510 / 7,856 / 14,100 |
| Candidate 1 · DA3 local sign only | 18.61% / 19.11% | 2.25% / 2.31% | 2,510 / 7,856 / 14,100 |
| Candidate 2 · Full DA3 with contraction guard | 17.94% / 18.45% | 2.90% / 2.99% | 2,256 / 8,110 / 12,530 |
| Candidate 3 · DA3 wall partition only | 18.56% / 19.05% | 2.24% / 2.30% | 2,510 / 7,856 / 14,178 |
| Candidate 4 · Canny source grid chooser | 18.51% / 19.00% | 2.25% / 2.32% | 2,487 / 7,879 / 14,024 |
| Reference-only · Exact wall order | 18.61% / 19.11% | 2.25% / 2.31% | 2,510 / 7,856 / 14,100 |
| Reference-only · Exact visible wall grid and cells, two replayed plus ten carried forward | 18.82% / 19.32% | 2.95% / 3.03% | 2,531 / 7,835 / 13,998 |
