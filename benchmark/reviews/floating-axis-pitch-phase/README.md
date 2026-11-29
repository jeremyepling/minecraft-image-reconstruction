# Independent direction, receiver pitch and phase

**Decision for the next round.** Keep Anchored Appearance Grid on `main` at `2dfdc52`. The matched 100 noon and 23 layout experiments, five regression views and 66 further camera/palette views are complete. Jeremy has no action. No change to the default landed.

**Challenger changes.** Retain the defining-edge direction estimator and repeat-supported harmonic pitch as experimental cues. For changed grids inherited from Expanded Split-Border, use its existing crop material reader. A source-only adoption veto preserves a formerly connected chart when the correction removes its last edge and drops it from the selected component. Retain this combination for another test. The stricter Appearance Grid reader and one-to-one material transport have separate receipts. The latter gave 13 more exact IDs than reranking on noon but eight fewer on the 66 camera/palette views. The phase rule offered too little independent support to promote.

**Next planned test.** On Terrace, split the receiver by visible depth before fitting the corrected pitch, then measure whether its native face owners support one shared integer origin per depth. Compare the current combined challenger and Anchored Appearance Grid on the same Terrace and Cloister views and on separate families. A recovered grid should retain its photographed block through the ordinary selected component. This follow-up has not started.

## What changed at each handoff

On each image we examined the largest chart matching a saved surface, with at least 12 cells and 1,000 non-sky mask pixels. That gave 97/100 noon charts and 22/23 separate-layout charts. Each ablation used the same original chart, unit corner anchor and receiver footprint. The combined arm first estimated direction, then selected pitch, then tested phase. We held the source surface masks and ordinary downstream assembler fixed. We ran three or four local processes, each limited to one BLAS/OpenMP thread. Minecraft stayed closed.

- **Direction.** Fit the two perspective directions from long LSD segments and the mask exterior. Evaluate the fit on long exterior edges. Require two rim edges per direction, at least five fitted segments in each family, a reduction of at least 3° on one rim family and at most 0.8° deterioration on the other. The signed derivative lengths at the anchored pixel are fixed.
- **Pitch.** Compare half, current and double in both axes about the same integer corner, without a phase shift. The first chooser requires improved adjacent whole-sprite strength and seam contrast. The second additionally measures repeat correlation between neighboring photographed patches on both axes and can accept the smaller or larger pitch with independent seam and adjacent sprite support. Each whole-sprite probe requires a full 7×7 lattice of interior points in the receiver mask.
- **Phase.** Hold both directions and the chosen pitches fixed. Score a full 8×8 sweep of fractional U/V translations by native RGB contrast at chart seams relative to parallel interior lines. Test the leading four plus zero using verified neighboring sprite pairs. Keep the incumbent on disagreement. A separate development audit checked the atlas evidence at **all** 64 offsets, as well as the best offset according to the visible reference.
- **Sampling and export.** Count new cells inside the old occupied source footprint, reapply border voting and map any earlier export whitelist through native pixels. Compare the frozen baseline packs with material-preserving no-op, direction-only, pitch-only, phase-only and combined charts. Every changed chart was assembled with `appearance_join=True`, decoded, registered and scored. Unchanged cases reuse the checksum-matched anchored receipt.

The rules were frozen at `06b2b0d` before evaluation. A compatibility correction at `dbb33bc` maps five pre-existing noon export whitelists onto the proposed grid. The separate material checks were frozen at `c931d70` after seeing the initial transfer results. The veto was frozen at `bb7b8af` before testing the 66 camera/palette variants, which share layout families with the 23-layout cohort. The original development images are distinct from the 123 evaluation images. Two noon layouts and one separate layout repeat development buildings in a different light or camera/palette. Other previously reviewed frames are regressions. The accompanying scores also give 86 noon and 17 separate-layout frames after excluding every development family. No model was trained.

## Development evidence

| Receiver and arm | Distinct native matches | Median axis error U/V | Projected pitch / actual U/V | Center phase error U/V, blocks |
|---|---:|---:|---:|---:|
| Cloister 3 cool high-right, M1 current | 7 | 14.02° / 0.83° | 0.71 / 0.83 | 0.25 / 0.25 |
| Direction alone | 17 | 0.17° / 0.34° | 0.73 / 0.84 | 0.24 / 0.32 |
| Terrace 060 afternoon, M0 current | 0 | 0.02° / 0.13° | 1.92 / 2.01 | 0.25 / 0.38 |
| Repeat-supported half pitch, zero shift | 503 | 0.02° / 0.13° | 0.96 / 1.00 | 0.25 / 0.12 |
| Gabled Hall 080 afternoon, M0 current and combined | 211 | 0.14° / 0.14° | 1.00 / 1.00 | 0.01 / 0.02 |

Native matches require a unique visible wall face, a strict majority of the projected cell's first-hit pixels and intersection-over-union ≥0.50 with the projected full face.

**Cloister.** The original M1 did not join any other chart. Reducing its footprint from 170 to 115 supported cells switched the selected component to M0/M4. The new export gained 112 fully supported coordinates, lost 75 correct positions and removed 88 extras. All 119 final exported coordinates agreed with their visible owner. The 17 improved M1 cells did not themselves enter the new component. [Source-grid overlay](cloister3.png)

**Terrace.** On the larger sample, the old pitch had 52 accepted neighboring sprite pairs, the half pitch had 23 and double had four. The image repeat correlations at the current pitch were 0.64/0.10 across U/V. At half pitch they rose to 0.89/0.57. Only the second pitch chooser selected half. It created 1,176 observed-footprint cells and 503 distinct native matches. All 449 newly credited output coordinates had zero pixels from their registered block. Of the 503 matching crops, 368, 91 and 44 depicted three different south-facing depths. The scorer chose translation (23063,178,−2). No native match agreed with that translation. A common native translation of (23065,177,−2) supported 269 cells on the dominant depth. [Source-grid overlay](terrace060.png)

**Phase-only ceiling.** Reference selection among all 64 offsets at fixed source-derived pitch and direction raised Cloister from 17 to 29 native matches at (+⅛,−½) blocks. The ordinary export dropped from 119 to 82 correct positions and added 39 extras. On Terrace, (+¼,−⅛) went from 503 to 668 native matches, kept 644 registered placements, removed four extras and increased exact IDs from 168 to 264. Gabled's zero shift was already best. The full 64-offset source-only atlas and seam comparison selected zero in all three cases. These are best *global translations in the tested set* on masks that can contain several depths. [All phase options and decoded selections](phase-options.json.gz)

## Transfer and source attribution

Seven noon direction corrections raised distinct native matches from 36,044 to 36,355 across the 97 examined charts. Gatehouse 009 contributed +408, from 367 to 775, and Terrace 060 noon lost 97. Across all 100 noon images the decoder gained 244 correct positions, lost 130, added 827 extras and removed 1,006. Of the 244 gains, **29** had a strict majority and IoU ≥0.50, 55 had minority support, 24 had poor overlap despite source support and 136 had zero pixels from the credited block. Gatehouse 009 provided all 29 supported gains. [Gatehouse source-grid overlay](gatehouse009.png)

Both pitch choosers retained the incumbent on all 123 frames. Phase acted only on Sawtooth 1 earth high-right and cost one placement, lowering the native match count from 50 to 42. On the 23 layouts, direction alone lost 43 correct and 28 extras on Cloister 1. Horizontal angular error improved from 8.86° to 0.20° there. Native matches fell from 12 to seven, and the earlier M0–M1 edge disappeared. The adoption veto retained the original build on this one image. Overlaying the material and adoption results used identical decoded position sets and identical selected chart origins, verified for each accepted case. On 66 further camera/palette images the veto never fired. The chart change gained 139 correct with no correct coordinates lost and removed 147 net scored extras. Of the gains, 136 had full native support, including all 133 on Cloister 2 cool high-right.

On the 86 noon views outside development families, the ranked combined challenger gained 51 correct, removed 205 extras and gained 54 exact IDs. On the corresponding 17 separate layouts it lost one correct, tied extras and gained 18 exact IDs. On the 23-layout set a reference-only per-image choice by placement F1 among the frozen source decisions and incumbent would retain the incumbent throughout. For Front 100 the same chooser yielded 39,070 correct and 15,521 extras. This is a ceiling over the source rule outputs alone. [Pooled scores, intersections and per-family exclusions](summary.json.gz)

### Why the initial material score fell

The geometry trial first used the Appearance Grid sprite verifier on every changed receiver. The inherited expanded charts ordinarily rank native crops against the calibrated atlas. On the seven changed noon pictures the incumbent had 420 exact IDs. Resampling the unchanged ruler with the verifier produced 35, and changing its direction produced 43. Reapplying the inherited crop ranker to the corrected grids brought the full 100 up by 34 exact IDs versus the incumbent. The optional one-to-one transport kept an existing assignment where both projected centers fell inside each other's source quad and polygon IoU reached 0.70. This raised the full-noon difference to +47. For Gatehouse, 11 of 14 newly credited exact IDs associated with transport passed the full native audit at both donor and receiver. A neighboring identical material can still receive credit at a wrong position. [Material and donor/receiver receipts](material-rows.json.gz)

## Reproduce

Use the pinned fixture Python, OpenCV and Java 26.3 atlas described in the [shared fixture guide](../../FLOATING_SHARED_DATASETS.md). Use `$runs` for the stable checkout's `runs` directory and assign fresh private paths to `$dev`, `$transfer`, `$camera` and the output paths below.

~~~powershell
python -B -m benchmark.floating_axis_pitch_phase $runs $dev development --workers 3
python -B -m benchmark.floating_axis_pitch_phase $runs $transfer transfer --workers 4
python -B -m benchmark.floating_axis_pitch_phase $runs $camera camera-variants --workers 4
python -B -m benchmark.floating_axis_pitch_phase $runs $morning gabled-morning --workers 1
python -B -m benchmark.floating_axis_phase_ceiling $runs $dev $phase
python -B -m benchmark.floating_axis_pitch_phase_audit $runs $dev $transfer $audit
python -B -m benchmark.floating_axis_pitch_phase_material $runs $dev $transfer $material
python -B -m benchmark.floating_axis_pitch_phase_material $runs $dev $camera $cameraMaterial
python -B -m benchmark.floating_axis_pitch_phase_scores $runs $dev $transfer $morning $audit $material $summary
python -B -m benchmark.floating_axis_pitch_phase_adoption $runs $adoption $dev $transfer $camera --materials $material $cameraMaterial
~~~

[Three development rows](development.json.gz) · [100 + 23 evaluation rows](transfer.json.gz) · [66 further camera variants](camera-variants.json.gz) · [Gabled morning regression](gabled-morning.json.gz) · [Joins, fixed-ruler controls and native coordinate offsets](audit.json.gz) · [Camera material receipts](camera-material.json.gz) · [Adoption decisions](adoption.json.gz) · [Atlas hashes](atlas.json)

## Floating branch scorecard

Anchored Appearance Grid at `2dfdc52` remains on `main`. Counts show strict correct / missed / extra. F1 is strict / facade. The fixed-104 production cohort and decorated Floating noon are unmeasured in this experiment.


| Cohort | Method | Placement F1 | Position + ID F1 | Placement counts | Position + ID counts |
|---|---|---:|---:|---:|---:|
| 5 reviewed | Baseline | 31.24% / 32.35% | 21.17% / 21.92% | 1,232 / 5,227 / 197 | 835 / 5,624 / 594 |
| 5 reviewed | Combined, sprite verifier | 38.22% / 39.44% | 25.46% / 26.28% | 1,666 / 4,793 / 594 | 1,110 / 5,349 / 1,150 |
| Front 100 noon | Baseline | 39.70% / 41.82% | 33.11% / 34.88% | 38,950 / 102,622 / 15,692 | 32,482 / 109,090 / 22,160 |
| Front 100 noon | Direction | 39.83% / 41.95% | 32.74% / 34.49% | 39,064 / 102,508 / 15,513 | 32,105 / 109,467 / 22,472 |
| Front 100 noon | Phase | 39.70% / 41.82% | 33.11% / 34.88% | 38,950 / 102,622 / 15,692 | 32,482 / 109,090 / 22,160 |
| Front 100 noon | Combined, sprite verifier | 39.83% / 41.95% | 32.74% / 34.49% | 39,064 / 102,508 / 15,513 | 32,105 / 109,467 / 22,472 |
| Front 100 noon | Combined, existing crop reader and join veto | 39.83% / 41.95% | 33.15% / 34.93% | 39,064 / 102,508 / 15,513 | 32,516 / 109,056 / 22,061 |
| Front 100 noon | Combined, overlap transport and join veto | 39.83% / 41.95% | 33.17% / 34.94% | 39,064 / 102,508 / 15,513 | 32,529 / 109,043 / 22,048 |
| 23 separate layouts | Baseline | 38.68% / 40.03% | 19.95% / 20.82% | 1,547 / 3,849 / 1,056 | 798 / 4,598 / 1,805 |
| 23 separate layouts | Direction | 37.94% / 39.27% | 19.95% / 20.83% | 1,504 / 3,892 / 1,028 | 791 / 4,605 / 1,741 |
| 23 separate layouts | Phase | 38.66% / 40.01% | 19.53% / 20.38% | 1,546 / 3,850 / 1,056 | 781 / 4,615 / 1,821 |
| 23 separate layouts | Combined, sprite verifier | 37.92% / 39.25% | 19.53% / 20.39% | 1,503 / 3,893 / 1,028 | 774 / 4,622 / 1,757 |
| 23 separate layouts | Combined, existing crop reader and join veto | 38.66% / 40.01% | 20.41% / 21.30% | 1,546 / 3,850 / 1,056 | 816 / 4,580 / 1,786 |
| 23 separate layouts | Combined, overlap transport and join veto | 38.66% / 40.01% | 20.41% / 21.30% | 1,546 / 3,850 / 1,056 | 816 / 4,580 / 1,786 |
| 66 camera/palette | Baseline | 41.56% / 45.02% | 24.46% / 26.95% | 4,838 / 11,432 / 2,175 | 2,847 / 13,423 / 4,166 |
| 66 camera/palette | Combined, sprite verifier | 42.77% / 46.30% | 25.60% / 28.23% | 4,977 / 11,293 / 2,028 | 2,979 / 13,291 / 4,026 |
| 66 camera/palette | Combined, existing crop reader and join veto | 42.77% / 46.30% | 25.72% / 28.36% | 4,977 / 11,293 / 2,028 | 2,993 / 13,277 / 4,012 |
| 66 camera/palette | Combined, overlap transport and join veto | 42.77% / 46.30% | 25.65% / 28.29% | 4,977 / 11,293 / 2,028 | 2,985 / 13,285 / 4,020 |
