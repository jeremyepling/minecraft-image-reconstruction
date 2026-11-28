# Front 100 grid skew and extra placements

**Round ended at the 30-minute limit.** No action is needed from Jeremy.

**Next planned test.** Compare the leading challenger and its orientation-only variant with Expanded Split-Border on untouched building layouts and a separate set of paired morning and afternoon views. Include Skybridge 003, Water Tower 040 and Portico 089 as regression cases. Challenge proposed full-face fits on different parts of the wall before assembly. Check face attribution and registration on every case that loses correct positions.

**Promotion.** None. Expanded Split-Border remains the default on `main` at `e5d37d6`. The fresh 12-view ordinary run reproduced every saved local and aligned coordinate, exact Java block ID and selected assembly.

**Challenger changes.** Add **Full-face grid recovery with assembly safeguards** on `experiment/front100-extras-grid-harmonics`. The measured configuration combines native full-face proposals, split-child support, repeated sprite centers fitted to one projective grid, the original source orientation anchor, and a verified area check for retaining the previously selected component. The simpler orientation-only variant supplies a comparison that trades fewer correct positions. Keep the single-wall atlas refinement as a second challenger for photographed Windmill walls. The generic skew fits and export vetoes stay experimental. No reconstruction behavior landed on `main`.

## Why the extra count fell

The selected baseline chart on Sawtooth 100 followed the dominant photographed wall, but the median exported tile was **0.37%** of a full face by projected area. The full-face challenger measured essentially one face per tile, with a median projected face IoU of **0.989**. It removed 4,858 extras and lost two coordinate matches. Observatory 008 kept all 380 net correct coordinates and removed 4,621 extras once assembly could retain the corrected main wall. In the initial trial a neighboring chart had taken over when the corrected grid's cell count fell.

The leading challenger lost 668 individual baseline coordinate matches and gained 486 across the 26 changed exports. Within the lost set, **665 came from native image quads containing zero pixels of the credited block**. The remaining three overlapped their credited face poorly. Zero covered the credited block on a majority of their native pixels with at least 0.50 projected face IoU. The 486 gains include 301 that meet both standards. Keep the ordinary one-translation score and use source attribution to judge whether the lost matches are evidence-backed. [Native owner attribution and example coordinates](native-provenance.json)

Among 2,103 exported cells from changed charts, 93 are over 25% bigger than their strongest observed face and four exceed twice its area. Another check finds 649 roughly block-sized cells with less than 80% of native pixels owned by one face. Occlusion and boundary alignment can both explain that overlap. Tightening mask coverage only on the repaired charts in the preceding split-child variant removes 93 extras and 68 correct placements, so the challenger omits that veto. The audit uses original-size pixel centers and the reference camera's first-hit faces after the source-only exports are frozen.

No frame adds net extras. Four-digit extras drop from 18 views to seven. The largest losses include Skybridge 003, Water Tower 040 and Portico 089. Water Tower's accepted grid is still roughly half the photographed block width. Its native atlas verifier confused brick textures for oak planks. On Viaduct 049, the source orientation safeguard recovered 21 correct and nine exact IDs after the raw fitting arm produced an unresolved export. The final Viaduct result has zero extras. The frozen test family split loses 17 net correct and removes 1,452 extras. Across the pooled 100, a missed block can cost ten times an extra and the leading challenger still reduces that weighted error by 28,187. [Overcount and assembly experiments](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/front100-extras-grid-harmonics)

## Crane 081 and single-wall grid recovery

The ordinary Crane grid is about 7.28° off on its vertical axis at the anchor. Supplying the golden vertical direction while retaining both local pitches and the center gives 890 correct and 58 extras, versus 884 and 287. Applying both measured directions lowers the median drift on 866 corresponding corners from 18.24 to 6.53 native pixels. The median distance to the closest arbitrary grid corner goes from 4.65 to 5.44 pixels. The fitted directions correct cumulative tilt while spacing and phase still affect individual crops. The complete golden ruler gives 919 correct, 56 extras and 752 exact IDs. The same vertical problem reproduces on the DA3 pre-contraction image. Its 1,169 visually plausible cells have 260 IDs matching their strongest visible face owner. [Reference-only grid skew, perspective, and DA3 comparison](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/front100-perfect-grid-skew)

The source-only line fitter detects 17 long segments for the already-close axis of Crane's primary chart and only two for the skewed axis. DeepLSD reweighting did not change that shortage. Gathering upright line evidence from the whole image gives 49 segments. Requiring agreement between different parts of the image lets the centered upright replay reach 887 correct and 57 extras on Crane. On all 100 the same arm loses 1,347 net correct and removes 7,698 extras. The share of accurately typed blocks also falls under the strict whole-sprite resampler. Keep the approach as a Crane regression experiment. [Source-only line runner](../../front100_source_grid_skew.py)

The atlas single-wall refit gains 22 net correct, removes 298 extras and gains 104 exact IDs across its four development and family-control frames. Windmill 013 alone goes from 32 correct and eight extras to 50 correct and zero extras. Its 50 retained blocks all have the exact ID. The stricter selected variant gains 17 correct and removes 308 extras across the four. The Vault charts still need support and assembly work. [Single-wall grid proposals and family controls](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/front100-single-plane-grid-proposals)

## Extra-placement experiments

The post-export coverage trial checks source support of the exact contributing cell. Tightening mask coverage removes 2,996 extras and loses 981 correct across 100. The plane-contradiction trial removes 65 extras and loses 14 correct. Combining those gates changes the local pack only by deleting positions, and the independently re-optimized whole-build score falls to 23.09% strict. Dense undersized tiles inside a genuine wall usually pass all three checks. [Source-only visible support experiments](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/front100-extras-visible-support)

The harmonic trials replace dense proposals only when independently read atlas tiles corroborate a coarser grid across the photographed wall. The pilot also used cached DA3 proposals. The full 100 used classical native and V2 peers throughout. Source-only fitting, joins and visibility use the same saved screenshot and evidence. Refitting split charts uses only the photographed portion assigned to the existing depth partition. The orientation safeguard keeps the original source anchor. The area safeguard admits the old owner after refit only if the newly verified source area covers at least the new component's projected area. Blanketing component retention or switching on source area alone regressed some views, including Observatory 092 and Gabled Hall 066. The [separate component and re-fit variants](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/front100-extras-grid-harmonics) list the ablations.

## Reproduce the native source audit

The benchmark checkout contains the script used to attribute lost and gained positions. Pass the matching case IDs and roots for an ordinary saved export and the selected experimental arm. Its output requires the pinned source and recorded labels. A label is used only to audit the two existing packs.

```powershell
$runs = 'C:/code/minecraft/minecraft-image-reconstruction/runs'
$ordinary = "$runs/front100-expanded-split-border-20261128"
$round = "$runs/front100-grid-skew-round"
$challenger = "$round/extras-harmonics/repeated100/assembly/compass-area-owner"
python -m benchmark.front100_grid_match_provenance --fixtures "$ordinary/fixtures.json" --baseline $ordinary `
    --candidate $challenger --out "$round/sawtooth-source-audit.json" --cases front-100-sawtooth-full-noon
```

`benchmark.front100_grid_review_images` verifies the exported cells from both assemblies, draws each in native image coordinates, and calls the Floating labeler to append the readable build name, ID and layer to the PNG. Shared review images stay with the saved run here.

## Floating branch scorecard

Floating Front 100 v1 clean full-block noon. The pinned release manifest is `f3e416acdbd6e0fa171260997fcdf62a86bc0c42c001d3a16d13e3f0e3c01187`. Integration `e5d37d6`. The 100 ordinary packs carry forward the measured `b0b6e3b` algorithm. All 12 pilot packs were freshly reproduced at `e5d37d6` from the saved screenshot and verified normal and depth fields. On the strongest 100-view challenger, 26 exports change and 74 remain identical. The fixed-104 production trend and decorated noon are outside this round.

| Role and method | Strict / facade placement F1 | Strict / facade position + ID F1 | Correct / missed / extra | Δ correct / extras |
|---|---:|---:|---:|---:|
| Baseline · Expanded Split-Border | 23.57% / 24.66% | 4.67% / 4.89% | 25,960 / 115,612 / 52,734 | — |
| Challenger · Full-face grid recovery with assembly safeguards | 27.12% / 28.60% | 6.88% / 7.26% | 25,778 / 115,794 / 22,727 | −182 / −30,007 |
| Experiment · Repeated atlas fits + orientation safeguard | 27.00% / 28.45% | 6.81% / 7.18% | 25,851 / 115,721 / 24,098 | −109 / −28,636 |
| Experiment · Split-child grids and both assembly safeguards | 26.80% / 28.24% | 6.34% / 6.69% | 25,822 / 115,750 / 25,325 | −138 / −27,409 |
| Experiment · Unsplit full-face grids + orientation safeguard | 25.90% / 27.23% | 5.70% / 6.00% | 25,951 / 115,621 / 32,906 | −9 / −19,828 |
| Experiment · Split-child grids + orientation safeguard | 26.60% / 28.01% | 5.96% / 6.29% | 25,854 / 115,718 / 26,996 | −106 / −25,738 |
| Experiment · Unsplit harmonic fit, ordinary assembly | 25.87% / 27.21% | 5.69% / 5.99% | 25,930 / 115,642 / 32,927 | −30 / −19,807 |
| Experiment · Centered upright lines | 23.31% / 24.44% | 1.63% / 1.71% | 24,613 / 116,959 / 45,036 | −1,347 / −7,698 |
| Experiment · Combined visible-support veto | 23.09% / 24.19% | 4.57% / 4.79% | 24,967 / 116,605 / 49,686 | −993 / −3,048 |

Frozen 12-view pilot fixture SHA-256 `14d3eabb595f62fe36babd0aa0d24c55b0e586476b00d8d0bfb3b4ad8e79ede0`. The family split has five development, three validation and four test views. These views were previously inspected. Unaffected exports carry forward on subset arms.

| Role and method | Strict / facade placement F1 | Strict / facade position + ID F1 | Correct / missed / extra | Δ correct / extras |
|---|---:|---:|---:|---:|
| Baseline · Expanded Split-Border | 18.61% / 19.11% | 2.25% / 2.31% | 2,510 / 7,856 / 14,100 | — |
| Challenger · Full-face grid recovery with assembly safeguards | 34.23% / 36.05% | 8.95% / 9.42% | 2,414 / 7,952 / 1,324 | −96 / −12,776 |
| Challenger · Single-wall atlas refinement, 4 changed + 8 carried | 18.97% / 19.48% | 3.05% / 3.13% | 2,532 / 7,834 / 13,802 | +22 / −298 |
| Experiment · V2 and DA3 harmonic pilot | 32.35% / 33.96% | 4.60% / 4.83% | 2,417 / 7,949 / 2,161 | −93 / −11,939 |
| Experiment · Reference-only golden skew | 19.03% / 19.60% | 0.04% / 0.04% | 2,264 / 8,102 / 11,160 | −246 / −2,940 |
| Experiment · Reference-only full golden ruler | 33.80% / 35.25% | 18.62% / 19.45% | 2,834 / 7,532 / 3,569 | +324 / −10,531 |

The reference skew replays use the same resampler before and after. The identity resampler itself gives 2,509 correct, 14,097 extras and 42 exact IDs versus 303 exact IDs under the ordinary pipeline. Relative to that control, both-axis golden skew removes 2,937 extras and loses 245 correct. Native and exact IDs should be inspected with that material intervention in view.

The [numeric score receipts](score-receipts.json) include the local line, DeepLSD, spatial split, upright, whole-sprite, assembly and visible-support ablations. The scoring agent independently decoded the saved Java exports and verified the paired receipts. The focused placement, export evidence, sky and grid selection suite passed 24 tests.
