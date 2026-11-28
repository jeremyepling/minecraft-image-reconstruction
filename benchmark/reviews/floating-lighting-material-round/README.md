# Floating Front 100 lighting transfer and material recovery

**Round ended at the 30-minute limit.** No action is needed from Jeremy. The 200 frozen captures were queued at the start. At 20:59 UTC, the ordinary baseline had 85 matched layouts per light and both challengers had 82. Scoring and verification continued for the queued replays.

**Next planned test.** Transfer the full and orientation-only grid challengers to layouts outside Front 100. Use morning Skybridge 017 as a regression for a narrowly lost component comparison. Evaluate the independent material reader on correctly fitted cells in entirely unseen building families, and test the empty-grid fallback on the other empty captures before changing the default.

**Promotion.** None. Expanded Split-Border remains the default on `main` at `e5d37d6`.

**Challenger changes.** Retain both full-face grid variants. Keep the independent material readout as an experimental extension to the full challenger. Its only held-out gain was reproduced by rereading the original crop. Add the verified-only whole-face atlas fallback as a separate challenger for empty exports. It was measured independently of the two frozen lighting variants.

The benchmark skill and active workspace instructions now authorize bounded local training when the option bank and a simple-rule comparison establish useful headroom. Four project agent profiles also have explicit responsibilities for choosing, running and independently verifying a trained model. [Decision-model workflow](https://github.com/jeremyepling/minecraft-image-reconstruction/blob/f2211a16ce59f94ce2bed80495c104daddb09c72/benchmark/FLOATING_MODEL_EVALUATION.md)

## What transferred across lighting

Use the `floating-front-100-v1` full-block release. Each paired morning and afternoon capture has the same layout, reference blocks and native camera geometry as noon. The release and both frame manifests are frozen. Expanded Split-Border ran from `e5d37d6` with freshly inferred pinned MoGe and Depth Anything V2 fields. The two challengers both use the same frozen full-face grid bank from `d1f1506`. Both retain the source orientation anchor. The full arm can also keep a previously selected component when its verified sprite area covers the competing component's projected area. Morning and afternoon are new captures of the same layouts used in the noon experiment. They measure lighting transfer. Independent building-layout transfer remains separate.

The source-only fits and assembly use one screenshot at a time. The scorer checks the Java packs using one whole-build translation per export and then audits the native source quad behind every gained or lost position on changed exports. A position is classified as clearly backed by its photographed face when a majority of its native pixels belong to that same block and the proposed crop has at least 0.50 projected face IoU. The audit also counts photographed full-face matches independently of the world translation. This catches a wall disappearing from an export even when the scored coordinates tell a different story.

The full challenger removes 37,331 morning extras (53.6%) and 36,149 afternoon extras (55.7%). Orientation-only removes 34,608 and 34,648. Both reduce extras on 13 layouts under both lights and on 10 layouts under one light only. All other layouts tie on extras. The full variant has higher placement F1 in morning. Orientation-only has higher placement F1 in afternoon and retains 343 more correct placements there for 1,501 extra blocks.

The full arm loses 456 individual scored correct coordinates in morning and 1,175 in afternoon. The original source patch contains zero pixels from the credited block on 445 morning and 1,125 afternoon losses. None of the morning losses and five of the afternoon losses meet the full photographed-face standard. The orientation-only arm loses the same five face-backed scored placements in afternoon. Independently of coordinate registration, both variants drop 340 previously matched photographed faces in afternoon, mostly on Portico 075. Orientation-only adds 1,970 and full adds 1,888 other such face matches. In morning neither drops any, and orientation-only adds 1,335 while full adds 1,395. [Independent decoded and native measurements](lighting-results.json)

Afternoon Skybridge 003 shows why the native audit matters. The full challenger removed 1,506 net extras and lost 77 net correct positions. All 86 individual baseline matches that disappeared had zero native pixels from the block the scorer credited. The nine gains include five face-backed matches. Morning Skybridge 017 exposed the separate component decision. The source candidate coarsened the original chart, an untouched component took over, and its area narrowly beat the verified refit by 0.57%. The two cases give separate tests for overcount and chart selection. [Frozen grid lighting replay](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/front100-lighting-grid-transfer)

Afternoon Portico 075 exposes the opposite problem. Compared with orientation-only, the extra component-retention step saved 224 extras and lost 251 net correct positions. All 252 dropped scored coordinates were credited to a different photographed block. The full challenger still discarded 178 photographed full-face matches independently of registration, including 91 exact IDs. Its selected cells covered a median of 3.99 photographed faces by area. The area safeguard can favor a physically oversized grid, even when the earlier export's world-coordinate score is noisy.

## What the golden ruler says about material

On the archived 12 noon views, the complete reference grid scored 18.62% strict position-plus-ID F1. Ordinary scored 2.25% and the source-only grid challenger scored 8.95%. The golden result improved the IDs on the same world coordinates too. On 1,721 correctly placed positions shared with ordinary, exact IDs went from 188 to 1,049. On 482 photographs of the same faces where both crops met the 0.50 overlap and 50% native-owner checks, the same strict atlas verifier read 48 exact IDs on identity-grid crops and 400 on exact-grid crops. Those qualifying shared faces came from five layouts, dominated by Crane 081.

An independent intervention sampled the same 866 well-observed vertical faces per light across 12 layouts. The verifier, atlas, and material labels stay fixed. The recorded corners are used for reference-only crop shifts. Shift and local-skew rows pool both directions, so those rows contain two reads per face.

| Crop and matcher | Noon exact ID | Morning exact ID | Afternoon exact ID |
|---|---:|---:|---:|
| Exact corners, strict whole-sprite verifier | 77.02% | 62.82% | 68.24% |
| Horizontal phase off by one-eighth of a block, strict verifier | 17.55% | 12.01% | 14.55% |
| Vertical phase off by one-eighth of a block, strict verifier | 4.21% | 2.89% | 3.81% |
| Seven-degree local shear, strict verifier | 54.56% | 34.47% | 48.61% |
| Exact corners, ordinary atlas ranking | 81.41% | 67.44% | 72.06% |
| Horizontal phase off by one-eighth of a block, ordinary atlas ranking | 46.25% | 32.10% | 38.45% |

The ordinary ranker gave more exact labels and also made more wrong assignments. At exact noon corners it recovered 38 more IDs and made 83 more wrong assignments than the strict verifier, which could abstain. Favor independent geometry for confidently assigning materials. Retain the ordinary ranker's tolerance as a possible source of options to corroborate. [Matched material-crop diagnostic](crop-sensitivity.json)

## Adaptations

**Independent crop transfer.** Keep the receiver's export coordinates, orientation and translation fixed. Match an independently fitted donor crop from the same screenshot to the same observed mask and the receiver's native projected quad. Require geometric overlap and a strict source atlas match. On the 12 noon views, the source grid challenger gained 63 exact IDs. The source audit confirmed 63/63 match the photographed block. Ordinary gained 169 exact IDs under the scorer, but 168 of those donor crops contain zero pixels from the credited block. On all 100 noon views, the grid challenger gained 65 exact IDs, 64 face-backed. All 65 were on the training families. This supports further work on the grid challenger. A material rename on a badly fitted ordinary grid can improve the score because nearby blocks share a material. On afternoon Portico 075 the material-only ordinary override also lost 146 accurate IDs from photographed stone bricks. [Grid-frozen material transfer](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/front100-golden-crop-material-transfer)

**One phase shift per wall.** The offset that helped one photographed portion of the wall usually failed its separated corroboration region. The geometric shift only changes the material sampling window when admitted. It admitted none on either noon branch or on the 14 paired lighting controls. [Geometry-neutral crop phase](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/front100-material-crop-phase)

Across all 100 layouts per lighting condition, the material readout added 18 exact IDs in morning and 17 in afternoon to the full challenger without removing any. The native audit confirms 13 face-backed fixes in each condition. The single morning test fix on Vault 098 came from rereading the receiver's original ruler and was also recovered by the corresponding control. Alternate crop transfer has no additional held-out gain across all three lights. The optional local crop search likewise provides no held-out source-backed benefit beyond the base readout. Keep the material branch as an experiment.

**No starting grid.** Water Tower 054's largest detected wall has 93.97% native mask IoU between lights. Its morning run exported 1,897 blocks. The afternoon run produced no valid starting grid. The native atlas correlation proof yields eight observations above the decisive 0.85 threshold in morning and zero in afternoon. The independent native atlas fallback also abstained on afternoon Water Tower 054. It recovered an export on the independently empty afternoon Bell Tower 020. Further results are in the [empty-grid fallback experiment](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/front100-empty-grid-atlas-fallback).

The verified-only empty fallback recovered 1,345 correct positions with zero extras on morning Arcade 015 and 213 correct with five extras on afternoon Bell Tower 020. All 1,558 proper positions traced to their photographed block. The other three empty captures stayed empty. Keep this as a separately gated challenger while testing the remaining empty views. The frozen two-grid comparison excludes this fallback.

## Verification

The report script independently re-decodes and scores identical capture IDs for all three arms, checks original receipts, then traces changed coordinates through the actual writer-owned chart. Split scores have the same frame coverage in both lighting conditions. Reference-only corpus probes use only fully photographed wall faces of full cubes. No hidden area is a candidate for recovery.

```powershell
$runs = 'C:/code/minecraft/minecraft-image-reconstruction/runs'
python -m benchmark.front100_paired_lighting_review --run "$runs/front100-lighting-material-round" `
    --native --out "$runs/front100-lighting-material-round/lighting-independent-verified.json"
python -m benchmark.front100_lighting_chooser `
    --review "$runs/front100-lighting-material-round/lighting-independent-verified.json" `
    --out "$runs/front100-lighting-material-round/lighting-chooser-verified.json"
```

## Decision-model headroom

The two grid challenger exports have different geometry scores on six morning and seven afternoon layouts. Against the full arm, a reference-only chooser preserving face-backed scored placements and charging a miss five times as much as an extra changes one morning outcome and three afternoon outcomes. In morning it adds four correct positions and removes one extra. In afternoon it gains 772 correct and adds 757 extras, avoiding five face-backed placement losses. The largest losses are concentrated in one visibly oversized grid, so the next experiment is a source-only size and component consistency check. Collect more independent disagreements before fitting a new chooser for this handoff. [Reference-only choice and cost sensitivity](selection-headroom.json)

## Floating branch scorecard

Floating Front 100 v1. Morning and afternoon each contain the same 100 full-block layouts. Ordinary was freshly measured at `e5d37d6`. The frozen grid predictor comes from `d1f1506`. No prediction change landed on `main`. Decorated noon is unmeasured, and the fixed-104 production series remains separate.

| Cohort and method | Strict / facade placement F1 | Strict / facade position + ID F1 | Strict correct / missed / extra | Δ correct / extras |
|---|---:|---:|---:|---:|
| Morning · Baseline, Expanded Split-Border | 23.36% / 24.35% | 4.54% / 4.74% | 27,941 / 113,631 / 69,680 | — |
| Morning · Challenger, orientation-only | 27.08% / 28.44% | 5.84% / 6.14% | 27,661 / 113,911 / 35,072 | −280 / −34,608 |
| Morning · Challenger, full with area safeguard | 27.37% / 28.77% | 5.97% / 6.28% | 27,579 / 113,993 / 32,349 | −362 / −37,331 |
| Afternoon · Baseline, Expanded Split-Border | 24.78% / 25.84% | 4.82% / 5.03% | 29,200 / 112,372 / 64,942 | — |
| Afternoon · Challenger, orientation-only | 28.60% / 30.07% | 6.39% / 6.72% | 28,679 / 112,893 / 30,294 | −521 / −34,648 |
| Afternoon · Challenger, full with area safeguard | 28.52% / 30.00% | 6.40% / 6.73% | 28,336 / 113,236 / 28,793 | −864 / −36,149 |
