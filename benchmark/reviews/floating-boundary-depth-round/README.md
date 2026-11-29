# Grid, atlas, and relative-depth checks

**Round complete.** Two short turns covered five reported regression views and 18 frozen transfer views. The corner rule also ran on 66 additional camera and palette views. The independent stage checks ran across all 100 clean noon views, with a 12-view matched model pilot. Jeremy has no decision to make.

**Promotion.** Anchored Appearance Grid remains the default on `main` at `2dfdc52`. Keep the combined distance-based placement rule as a challenger. Keep the current grid and corner rules experimental.

**Challenger changes.** The distance challenger combines an independent estimate of the surface offset with a consistency gate and a rule for estimates on opposite sides of one rounding boundary. Its components were frozen before transfer. The combined rule was replayed after reviewing transfer results. It added 182 correct blocks with zero extras on Gabled Hall 080 afternoon, then added 485 correct and 19 extras on the 18 transfer views. All 667 gains had majority native-pixel support and full-face overlap. [Distance-placement comparison](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/695a9b7/benchmark/reviews/floating-independent-depth-placement)

**Next planned test.** Compare the current grid with a long-edge direction constraint and a separate receiver-block-size check on Front 100 and the 23 separate layouts. Freeze direction before choosing between full, half and doubled pitch. After fixing pitch, measure the remaining translation and use two or more independent photographed cues to choose it. Recheck the resulting chart's source pixels and old joins before measuring the decoded build. Include a paired Depth Anything 3 test on walls with small depth separation. Use the guarded distance challenger on the full frozen comparison and audit concentrated extras before deciding on promotion.

## What the two turns established

- **Cloister 3, cool high-right.** The Block Counter abstained on M1. The shared-corner fallback carried M0’s row estimate into a 16-cell M1 seed. The later 170-cell chart retained the seed projection. Fitting the long direction evidence reduced median horizontal error from 14.02° to 0.17° and raised photographed matches from 7 to 17. Pitch was still too short. The replacement removed 46 net extras, gained zero net placements and lost 11 exact IDs. The rule lost 43 correct positions on the 18 transfer views, all on Cloister 1.
- **Terrace 060, afternoon.** The selected width and height were 1.92 and 2.01 times the recorded block pitch. The earlier reconstruction used about a one-block pitch. It still drifted in phase and grouped pixels at multiple depths. The half-pitch trial recovered 87 native face matches but retained a phase error of about a third of a block. Geometry registration credited 449 positions that had not been credited before. None had photographed pixels from the credited block. The trial added 485 net extras. At the recorded exact corners, the existing atlas got 98 of 100 IDs right. With twice the pitch it accepted 89 of 100 crops and got zero of their IDs right. [Grid ablations and labeled overlays](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/af71fc3/benchmark/reviews/floating-boundary-atlas-rulers)
- **Gabled Hall 080, afternoon.** Both main grids fit the photographed walls. The reciprocal assembly offsets disagree on the X coordinate by one block. The independent depth estimate straddles the threshold for a one-block offset along the wall normal. The observed-block replay recovered all 182 on the donor wall using `(-42, +10, 0)`. Permissive independent placement produced a net gain of 1,200 correct and added 1,407 extras on transfer. One Gabled Hall 066 gain credited 350 coordinates with zero native pixels. The combined guarded result is the retained challenger.
- **Cloister corner transport.** Five old photographed edge segments identified one relative offset for the dropped M0 and M4 group. A strict collision veto dropped it because seven of its 119 proposed coordinates were already occupied. Keeping those seven assignments and exporting the rest added 112 correct positions with zero extras and zero losses. All 112 had majority native support and full-face overlap. The frozen rule tied on the 18 transfer views. On the 66 camera and palette views outside Cloister 3 it added 44 credited positions and 33 extras, all on Cloister 2 earth high-right. None of the 44 met the native audit, including 28 with zero pixels from the credited block. A pre-export check needs to verify both grids near and away from the corner.

## Independent stage checks

The benchmark separates identification given a known face from the accuracy of the crop generator. It samples up to eight faces per photographed plane, keeping full-cube walls with a shortest edge of at least eight pixels and at least 90% native first-hit coverage. Reference corners and face IDs enter these diagnostics only. The four material options reuse the same Java 26.3 catalog and rankings.

| Front 100 noon, 4,528 sampled faces | Exact ID at rank 1 | Exact ID in first five |
| --- | ---: | ---: |
| Baseline with known exact crop | 3,395 (74.98%) | 3,829 (84.56%) |
| Experiment, size-conditioned atlas smoothing with exact crop | 3,365 (74.32%) | 3,695 (81.60%) |
| Experiment, shift crop by a quarter block along both axes | 1,207 (26.66%) | 2,448 (54.06%) |
| Experiment, double the crop pitch around its center | 400 (8.83%) | 1,578 (34.85%) |

Compare candidate pitches using several adjacent faces and separately placed texture witnesses. Use face-size-aware rendering in future texture-template experiments and report top-five ID, sprite compatibility, and confident wrong ranks. Known crops still leave room to improve the matcher. The measured blur variant was weaker. Keep the extracted vanilla atlas and placement index fixed when comparing a matcher.

The direction check fits three vanishing directions from screenshot lines. It compares the closest two distinct inferred directions with the photographed directions at each eligible face. On Front 100 noon the classical LSD fit returned a full axis frame in 75 of 100 views. It covered 95,887 of 129,987 photographed wall faces with a sufficiently long first UV edge. The worse of the two axis errors had median 0.21° and 90th percentile 0.53° on the covered subset. The other 25 views represent an opportunity for a fallback. The metric is direction availability and error, independent of grid scale, local phase and export.

On 12 noon pilot views, using cached DeepLSD proximity to weight the same classical segments recovered one more frame, 8/12 to 9/12. On the eight views both methods covered, median/90th percentile error changed from 0.25°/0.51° to 0.29°/0.77°. Keep classical directions when they are well supported. Compare the native DeepLSD detector separately as a fallback, and test its lines on wall rims, excluding openings and neighboring planes. [DeepLSD method and weights](https://github.com/cvg/DeepLSD)

The same 12 pilot views contain 153 same-facing wall pairs with at least 1,000 observed pixels per plane and a median camera-depth separation of at least 8%. The pinned Depth Anything V2 fields ordered 136 pairs correctly and the cached Depth Anything 3 Mono Large fields ordered 150. This measures front/back order on supplied photographed regions. A block-offset test also needs much smaller separations and an independent scale estimate. Compare the MoGe-2 normal cue, crop-aware inference and a model change separately on those cases. [Depth Anything 3 model](https://huggingface.co/depth-anything/DA3MONO-LARGE) · [MoGe-2](https://proceedings.neurips.cc/paper_files/paper/2025/hash/336572db3e99930814d6b328d4220cb6-Abstract-Conference.html)

## Reproduce

Use the pinned Java 26.3 atlas and Python environment from the shared fixture guide. The baseline manifest groups the saved 23 cases. The optional full-noon flag scores all 100 images on the independent stage metrics. Each replay consumes saved screenshot or model-field inputs and checks their hashes.

```powershell
python -m benchmark.floating_grid_atlas_checks $runs $frozen $pretrainedModels $output --all-front-noon
python -m benchmark.floating_corner_trace_transfer $runs $devOut development --minimum 5 --max-overlap .10
python -m benchmark.floating_corner_trace_transfer $runs $transferOut transfer --minimum 5 --max-overlap .10
python -m benchmark.floating_corner_trace_transfer $runs $repeatOut repeated-views --minimum 5 --max-overlap .10
```

The zero-overlap development control uses default overlap zero. Scope, per-case atlas/axis/depth measurements and frozen score receipts are recorded in [stage checks](grid-atlas-front-100.json.gz), [frozen views](frozen.json) and [corner replay](corner-results.json.gz).

## Floating branch scorecard

One geometry-selected translation is used for placement and material scoring. The independent stage checks do not change placement. The fixed Front 100 full-block noon score for main is carried forward from the verified baseline. Decorated noon was unmeasured.

| Saved cohort | Role | Placement F1 strict / facade | Position + material F1 strict / facade | Correct / missed / extra |
| --- | --- | ---: | ---: | ---: |
| Debug, 5 views | Baseline | 31.24% / 32.35% | 21.17% / 21.92% | 1,232 / 5,227 / 197 |
| Same 5 | Challenger, guarded independent distance | 35.04% / 36.26% | 24.96% / 25.82% | 1,414 / 5,045 / 197 |
| Same 5 | Experiment, boundary and atlas rulers | 37.35% / 38.54% | 22.86% / 23.59% | 1,629 / 4,830 / 636 |
| Same 5 | Experiment, corner trace with conflict handling | 33.60% / 34.78% | 23.65% / 24.48% | 1,344 / 5,115 / 197 |
| Transfer, 18 views | Baseline | 45.38% / 47.72% | 40.03% / 42.10% | 7,685 / 17,777 / 726 |
| Same 18 | Challenger, guarded independent distance | 47.53% / 49.95% | 41.96% / 44.10% | 8,170 / 17,292 / 745 |
| Same 18 | Experiment, boundary and atlas rulers | 45.22% / 47.56% | 40.07% / 42.15% | 7,642 / 17,820 / 698 |
| Same 18 | Experiment, corner trace with conflict handling | 45.38% / 47.72% | 40.03% / 42.10% | 7,685 / 17,777 / 726 |
| Additional camera/palette views, 66 | Baseline | 41.56% / 45.02% | 24.46% / 26.95% | 4,838 / 11,432 / 2,175 |
| Same 66 | Experiment, corner trace with conflict handling | 41.80% / 45.27% | 24.43% / 26.91% | 4,882 / 11,388 / 2,208 |
| Front 100 noon, carried forward | Current baseline `2dfdc52` | 39.70% / 41.82% | 33.11% / 34.88% | 38,950 / 102,622 / 15,692 |
