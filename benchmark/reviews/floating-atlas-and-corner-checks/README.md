# Projected atlas comparisons and off-corner validation

**Round complete.** Known-corner atlas comparisons covered 300 Front 100 captures under three lighting conditions and 23 fixed-view alternate layouts. Separate paired export tests kept every coordinate fixed and covered all 392 guard views. Jeremy has no decision to make.

**Promotion.** Use guarded projected atlas agreement after placement. The direct exposure-only alternative produced more net exact IDs, but produced 980 correct-ID losses compared with 48 for the agreement rule. The corner camera check stays experimental.

**Challenger changes.** The projected atlas agreement candidate was combined with the measured coplanar placement pass and replayed. The combined test reran material on all 15 packs changed by geometry and reused the identical material replay on all other packs. Its baseline is the guarded coplanar placement result at `a53f2c9`.

**Next planned test.** Apply the projected atlas metric to verify full, half and doubled pitch on separate visible depth regions, before resampling phase. Compare native matches and decoded placement to the integration output on Front 100 and the 23 distinct layouts. On Terrace 060, require the candidate ruler to earn several repeated whole-sprite matches at the same depth and maintain their votes on local block origin.

## Material retrieval at recorded corners

Source pixel and atlas sprite hashes are pinned. Known face corners and pixel ownership in this table supply a reference crop to isolate ranking. The face-side, projected and exposure rules were frozen in `5ccf14d` before transfer. This test preserves the original vanilla sprites and compares a wider color shortlist, restricting IDs to horizontal faces, projected texel sampling and bounded exposure fitting. The projected sample takes the same bilinear combination of the same four native pixels that the source crop does. The winning template must explain the appearance at the measured coordinates.

| Cohort | Same exact crops | Baseline top 1 | Projected exposure top 1 |
| --- | ---: | ---: | ---: |
| Front 100 noon | 4,528 | 3,395 | 3,683 |
| Front 100 morning | 4,528 | 2,820 | 3,184 |
| Front 100 afternoon | 4,528 | 3,145 | 3,552 |
| Distinct layouts, 23 | 1,113 | 900 | 980 |

On noon, widening the shortlist alone reached 3,434 correct. Constraining the alternatives to wall-face IDs reached 3,470. Matching projected grayscale textures reached 3,624. Exposure raised that by 59. The known-corner improvement is separate from the change on the actual source-estimated grids.

## Placement-preserving material replay

Only existing exported wall cells enter the material pass. A projected crop has to measure at least eight image pixels on its shortest edge and at least 90% visible mask support. The calibrated wall-face atlas replaces an ID when the grayscale and exposure-based winners agree, the exposure winner leads the next distinct material by at least 0.10, and the current ID cannot already use the winning sprite on a wall. Crop thresholds, orientations and score weights are fixed across lighting conditions.

| Cohort | Baseline position + ID F1 strict / facade | Challenger agreement strict / facade | Exact IDs gained / lost |
| --- | ---: | ---: | ---: |
| Front 100 noon | 34.21% / 36.03% | 36.31% / 38.23% | 2,084 / 14 |
| Front 100 morning | 18.66% / 19.61% | 20.46% / 21.51% | 1,874 / 17 |
| Front 100 afternoon | 25.23% / 26.55% | 29.43% / 30.97% | 4,234 / 10 |
| Distinct layouts, 23 | 19.95% / 20.82% | 21.93% / 22.89% | 80 / 1 |
| Additional angles and palettes, 69 | 24.62% / 27.08% | 25.16% / 27.68% | 73 / 6 |
| All 392 | 25.81% / 27.20% | 28.41% / 29.94% | 8,345 / 48 |

Scores use the same geometry-chosen translation, actual decoded packs and visible truth. 8,004 of the newly exact IDs have majority photographed pixel support and full-face overlap. 23 lost IDs had the same level of source support. The stronger guarded material result uses 14,214 different ID assignments. Water Tower 012 noon gained 214 exact IDs with zero losses and all 214 visible in their own photographed cells. [Water Tower 012](labeled/water-tower-012-noon.png)

## Corner check

Transporting an old corner can recover the intended component on one view and align the wrong grid on another. A source-only gate fit the same camera from independently measured unit tangents on both charts. It required at least 12 confident measurements on each wall, then compared rotation and cross-wall residuals across visible cells. It declined both Cloister 3's correct offer and Cloister 2's unsupported offer because the chart pairs could not supply that witness count. Geometry and IDs tied on all five development and 66 camera/palette cases. Keep the camera check and the original corner offers experimental.

## Terrace 060 scale diagnostic

On the same afternoon mask, the projected scores agreed with a sufficient margin on 66 of 615 eligible crops at the oversized pitch and 942 of 1,981 at the half pitch. Same-ID adjacent pairs rose from 39 to 1,232. The leading coherent label at half pitch was mud bricks. The third option used the previously reference-selected translation to show headroom. It produced 1,028 agreed crops of 1,985 and 1,383 same-ID pairs. This one-view diagnostic suggests projected agreement can help select a better ruler. The phase donor is reference-assisted, and the measured half-pitch grid still spans three depths. [Saved diagnostic](terrace-projected-pitch-check.json)

## Replay

Use the pinned reconstruction Python environment and Java 26.3 atlas. The first command compares retrieval on exact face crops. The second tests output IDs on the archived predicted crops. Use the same command with the morning, afternoon, new-layouts and additional-views cohort names as supported. For combination cases use `--guard` with the full guarded-placement replay directory.

```powershell
python -m benchmark.floating_atlas_projection_replay $bank $retrievalOut transfer --cohort noon
python -m benchmark.floating_atlas_fixed_placement $runs $fixedOut noon
python -m benchmark.floating_atlas_fixed_placement $runs $combinedOut noon --guard $placementGuard
python -m benchmark.floating_corner_trace_transfer $runs $cornerOut repeated-views --minimum 5 --max-overlap .10 --validate-camera
python -m benchmark.floating_terrace_projected_pitch $runs $axisExperimentRuns $terraceCheckOut
```

[Exact-crop and paired field receipts](atlas-and-corner.json.gz) · [Combined material summary](combined-summary.json)

## Floating branch scorecard

The type-only challenger and its baseline use the same coordinates. On Front 100 noon, both have **41.16% / 43.33%** strict/facade placement F1 and **40,763 correct / 100,809 missed / 15,719 extras**. The strict/facade position-plus-material scores are **34.21% / 36.03%** for baseline and **36.31% / 38.23%** for projected atlas agreement. No decorated captures were measured.
