# Keep neighboring walls when choosing a replacement grid

**Comparison complete.** Retain the curriculum-trained reader with the neighbor and relative-origin check as a challenger. The combined behavior was tested. Neither check was promoted. Current `main` at `58bab0d` still uses Appearance Grid with guarded placement, projected atlas IDs and the selected-wall orientation fallback from `d391937`.

The replacement is assembled normally with the original screenshot, charts, atlas and join logic. A source-only veto keeps the original build if an unchanged selected chart disappears or if the surviving unchanged charts' XYZ origins cannot be mapped by a single common translation. There is no evaluator data in the veto. In a stricter arm, each changed selected wall with at least four strong supports also has to preserve 75% of those supported image footprints. Strong support requires a nonfallback cell, at least .50 source confidence and .90 coverage. Retained cells use one unique replacement footprint with projected quad IoU of at least .55.

On Twinspire 1 Earth high-right, the unguarded replacement lost 59 correct and added 90 extras. It displaced two previously selected unchanged charts. The neighbor check rejected the replacement. [Labeled Twinspire 1 Earth high-right](labeled/twinspire1-high-right-neighbor-retention.jpg)

In the 56 transfer views, the neighbor check raised the targeted reader from 4,564 correct and 1,541 extras to 4,695 correct and 1,394 extras. Most of that gain comes from keeping the baseline on four harmful replacements. The same check retained the gains on 42 held-out lighting views and made no change on 14 validation views. Requiring overlap on the edited wall blocked useful grid fixes, notably Windmill 041. The equal-budget reader trained on old data retained a net transfer loss even with the neighbor check. [Curriculum reader](curriculum-summary.json) · [Earlier reader](original-reader-summary.json) · [Training control](old-data-control-summary.json)

The 112-view comparison also tested a source-only agreement rule over the three trained readers. Two agreeing nonbaseline offers may be used when they pass the neighbor check. It produced 155 net correct and removed 73 extras on the 42 lighting views. It gained 11 and added three extras on the 56 transfer views. The reference-only chooser maximizes actual pooled strict placement F1 over the existing finite options and the baseline. Its transfer ceiling was 47.19% with or without the neighbor check, compared with 47.01% baseline. Only ten transfer views had a distinct scored alternative. Those three selectors share training lineage, so agreement should be tested on further independent proposals. [Consensus and reference chooser](consensus-summary.json)

The runner reassembled and verified the candidates against their original decision receipts and local decoded coordinates and block IDs. The gate acts on assembled source artifacts before reference scoring. [Verification](verification.json)

**Next planned test.** Compare the retained neighbor check with new whole-wall proposals that can begin on a source mask with no chart. Include a grid that would change the orientation anchor, which can expose a common-translation limitation. Evaluate both on independent layouts and measure photographed cells that reach the final pack.

## Reproduce

Use the frozen choices and decoded receipts from the [curriculum experiment](../floating-grid-curriculum-probe/README.md), with the same archived Appearance Grid packs and atlas.

```powershell
python -m benchmark.floating_grid_retention $bank $pairedRun $output
python -m benchmark.floating_retention_choices $output $curriculumRun $oldTrainingControl $originalReaderRun
```

## Floating branch scorecard

The baseline uses the verified `d391937` predictor carried forward at `58bab0d`. Each cohort is matched. Front noon includes families used in training.

### Five-family transfer · 56 views

| Role | Placement F1 strict / facade | Position + material F1 strict / facade | Correct / missed / extras |
| --- | ---: | ---: | ---: |
| Baseline · Appearance Grid | 47.01% / 50.86% | 30.56% / 33.28% | 4,674 / 9,146 / 1,391 |
| Experiment · Native-curriculum reader | 45.81% / 49.55% | 28.51% / 31.04% | 4,564 / 9,256 / 1,541 |
| Challenger · Native-curriculum reader with neighbor retention | 47.16% / 51.02% | 30.75% / 33.49% | 4,695 / 9,125 / 1,394 |
| Experiment · Also retain projected footprints on changed chart | 47.09% / 50.94% | 30.65% / 33.38% | 4,684 / 9,136 / 1,391 |

### Held-out lighting · 42 views

| Role | Placement F1 strict / facade | Position + material F1 strict / facade | Correct / missed / extras |
| --- | ---: | ---: | ---: |
| Baseline · Appearance Grid | 39.01% / 42.82% | 24.50% / 26.91% | 10,786 / 28,322 / 5,402 |
| Experiment · Native-curriculum reader | 39.21% / 43.03% | 25.07% / 27.54% | 10,853 / 28,255 / 5,398 |
| Challenger · Native-curriculum reader with neighbor retention | 39.21% / 43.03% | 25.07% / 27.54% | 10,853 / 28,255 / 5,398 |
| Experiment · Also retain projected footprints on changed chart | 38.80% / 42.59% | 24.22% / 26.61% | 10,708 / 28,400 / 5,379 |

### Front noon · 100 views

| Role | Placement F1 strict / facade | Position + material F1 strict / facade | Correct / missed / extras |
| --- | ---: | ---: | ---: |
| Baseline · Appearance Grid | 41.16% / 43.33% | 36.31% / 38.23% | 40,763 / 100,809 / 15,719 |
| Experiment · Native-curriculum reader | 41.38% / 43.56% | 36.49% / 38.42% | 41,029 / 100,543 / 15,708 |
| Challenger · Native-curriculum reader with neighbor retention | 41.41% / 43.59% | 36.55% / 38.48% | 41,049 / 100,523 / 15,658 |
| Experiment · Also retain projected footprints on changed chart | 41.36% / 43.54% | 36.49% / 38.42% | 41,004 / 100,568 / 15,697 |
