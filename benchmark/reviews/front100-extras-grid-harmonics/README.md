# Coarsening dense wall grids with whole-sprite matches

Keep `experiment/front100-extras-grid-harmonics` experimental. On the 100 original full-block noon images, the best measured F1 arm removed 30,007 extra positions and added 1,394 exact material matches while losing 182 correct positions. Skybridge 003 lost 56 and Water Tower 040 lost 48. The latter's accepted chart still had zero projected cells at 80% IoU with their own visible face. [All arms, per-building changes, native overlaps and split scores](results.json)

## Source evidence and placement

Each candidate starts with the ordinary V2 Expanded Split-Border packet. A source vertical chart with at least 192 cells and confidence below 0.15 is eligible. Two native line pencils rectify its observed mask at two search resolutions. Source-color groups independently generate full-sprite candidates against the calibrated Java 26.3 atlas. Same-facing source peer charts can also propose their projective grid. On the 12-frame pilot, cached DA3 supplied extra peer proposals. The 100-frame experiment consistently used V2 peers and native RGB, including on those 12.

A proposal must have at least twice the original projected area at the common anchor. Up to three grids are refined against independent native matches at multiple cells. The chooser requires at least four verified full sprites, at least 30% of tested cells, a matched span of at least 35% of the chart and an area-weighted score of 0.12. One score sample covers up to 40 positions. The ordinary 78% surface sampler and sky veto then produce the revised chart. A material-only veto on the initial 12-frame pilot returned the same coordinates as the raw harmonic arm.

1. **Parent only.** Fit every eligible chart with a matching mask, then execute ordinary joining, component selection and export. A denser unchanged neighbor may win after the refit. On Observatory 008, mask-1 overtook the coarsened mask-0.
2. **Split-child footprint.** For IDs such as mask-1~p6, use the parent surface intersected with the child's original observed UV cells and export footprint. Freeze all previous source proposals. On the 100 views, this removed another 5,910 extras and lost 97 correct positions before the assembly controls.
3. **Repeated sprite centers.** Where the prior proposal bank abstained, recover distinct local maxima from each source atlas correlation field. Estimate the two lattice steps from up to four repeats and fit a shared homography with RANSAC. Seven additional charts passed the unchanged validation gate. Relative to the raw split-child arm, this removed a further 2,898 extras with three fewer correct positions and 724 additional exact IDs.
4. **Assembly controls.** Retain the original source compass through coarsening. Independently test keeping a newly refitted member of the original winning component if a different, wholly unchanged component would overtake it. Unconditional ownership retention caused substantial losses. The area-based alternative requires the old owner's newly verified projected sprite area to cover at least as many source pixels as the entire competing export footprint. All geometry, joining, assembly and export remain on the existing source path beyond the indicated intervention. [Grid generation](../../front100_harmonic_grids.py) · [Native fitter](../../front100_single_plane_fit.py) · [Assembly interventions](../../front100_harmonic_assembly.py)

The matched no-op on all 12 initial pilot frames reproduced the original assemblies and decoded positions and IDs. Each arm froze its source-only packet before evaluation. The final repeated-center arm changed strict geometry or ID counts on 22 of 100 frames. All scores use the shared visible reference and one geometry-selected world translation for the entire decoded pack. The 100-frame group includes the pilot. Several cases were previously reviewed. The transfer figures measure the frozen dataset and do not establish performance on new captures.

| Active chart | Original / refit ≥80% native face IoU | Whole build result in the combined arm |
|---|---:|---|
| Sawtooth 100, mask-0 | 0 → 23 of 23 | Removed all 4,858 extras, lost two correct positions and added 13 exact IDs. |
| Observatory 008, mask-0 and mask-1 | 0 → 383 of 437 and 63 of 66 | Preserved all 380 correct positions, removed 4,621 extras and added 299 exact IDs. |
| Bell Tower 020, mask-0 | 0 → 228 of 427 | Removed 1,571 extras, lost 34 correct and added 214 exact IDs. |
| Viaduct 049, two dense charts | 0 → 11 of 11 | The new winning source compass made orientation unresolved. Preserving the old compass recovered 21 of the original 40 correct positions with zero extras. |
| Water Tower 040, mask-0-wall-1~p1 | 0 → 0 of 16 | The refitted chart failed the recorded footprint test. The export lost 48 correct positions and eliminated 516 extras. |

After whole-build translation, the combined arm gained 486 and lost 668 correct positions. It removed 30,477 original extras and introduced 470 different extras. Exact IDs gained 1,530 and lost 136. Strict F1 improved from 21.74% to 25.59% on train, 44.10% to 44.84% on validation, and 17.80% to 19.17% on test. Each split lost some net correct positions. On the original 12 full-block noon frames, this arm reached 2,414 correct, 7,952 missed, 1,324 extras and 631 exact IDs, versus 2,510 / 7,856 / 14,100 and 303 exact IDs for ordinary V2.

## Replay

Use the shared OpenCV and ONNX runtime and set `MCIR_PREPARED_ATLAS_26_3` to the verified prepared atlas. Use the 100-case ordinary `fixtures.json` as `$fixtures` below. Each product directory is private. The runtime parameters live in the benchmark scripts. The stage grading reads the reference only after prediction freezes.

```powershell
& $python -B -m benchmark.front100_harmonic_grids --fixtures $fixtures --out "$products/v2-only100" --v2-only --single --workers 7 --frame all
& $python -B -m benchmark.front100_harmonic_grids --fixtures $fixtures --out "$products/split100" --v2-only --single --split-from "$products/v2-only100" --workers 7 --frame all
& $python -B -m benchmark.front100_harmonic_grids --fixtures $fixtures --out "$products/repeated100" --v2-only --single --split-from "$products/split100" --repeat --workers 7 --frame all
& $python -B -m benchmark.front100_harmonic_assembly --fixtures $fixtures --fitted "$products/repeated100" --out "$products/repeated100/assembly" --arms keep-compass compass-area-owner
```

**Next planned test.** Check whether a second independent source scale cue rejects the Water Tower 040 false positive, then measure whether preserving the remaining photographed support of Skybridge 003 recovers the placements that its coarser single-plane export lost.

## Floating branch scorecard

Integration `main` at `e5d37d6` retains Expanded Split-Border measured at `b0b6e3b`. Native V2 grid bank `3b79208`, split-child `7024371`, repeated centers `2986545`, source compass and area ownership `a77d129`. All rows use the same 100 clean full-block noon views. The separate fixed-104 trend is outside this round. No predictor behavior landed on main.

| Method | Strict / facade F1 | Strict correct / missed / extra | Strict / facade position + material F1 | Δ correct / extra |
|---|---:|---:|---:|---:|
| Expanded Split-Border | 23.571 / 24.664% | 25,960 / 115,612 / 52,734 | 4.671 / 4.893% | — |
| Native/V2 parents with original compass | 25.895 / 27.228% | 25,951 / 115,621 / 32,906 | 5.699 / 5.998% | −9 / −19,828 |
| Repeated centers, split children, original compass | 26.995 / 28.453% | 25,851 / 115,721 / 24,098 | 6.810 / 7.184% | −109 / −28,636 |
| Repeated centers, split children, original compass and area-based ownership | 27.124 / 28.601% | 25,778 / 115,794 / 22,727 | 6.879 / 7.261% | −182 / −30,007 |

The last row has 25,754 facade-correct, 105,854 facade-missed and 22,727 extra positions. The ordinary values are 25,931, 105,677 and 52,734.
