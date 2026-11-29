# Targeted Minecraft grid captures and training

Use the [scripted scene recipe](https://github.com/jeremyepling/minecraft-image-reconstruction/blob/92b3201f2ae790a5c19a2ad04becb684751e45de/training/GRID_CURRICULUM.md) to generate real Java 26.3 images of known grids. Each screenshot has native RGB, camera, world readback, frontmost face ownership and verified four-face junctions. The [labeled Standing Wall and Split Portal sheet](labeled/native-grid-pilot.png) shows what those junction targets mean, using the same wall at noon and dusk.

## Comparison design

The starting checkpoint is the published dense wall reader at `2ac7bc9`. The incumbent retains its weights and original validation thresholds. Both training arms use the same initialization, crop count, optimizer and four epochs. One continues on the original captures. The other replaces some of its original crops with crops from the curriculum's training families. The original replay examples are identical. The two original-only subsets are disjoint. All source views stay in the declared geometry-family split. All scores use native image pixels. The inherited model predicts vertical-wall evidence. Deck corners are present in the dataset for later models.

The native score measures horizontal and vertical seam, corner and visible wall support F1 on the held-out portal family. The balcony family is validation. An independent 56-view panel of buildings from five other families checks transfer. Those captures are absent from both training arms. Image scores grade the reader separately. The decoded replay below measures what the existing grid fitter and assembler do with its output.

## Native image evidence

The full capture used all 36 geometry and palette pairs, with two cameras and two lights each. There are 96 training, 24 validation and 24 test screenshots. The two fine-tunes use 18,432 windows apiece. The curriculum arm uses 13,824 windows from the new scenes and 4,608 shared original windows. Both used about 11 GPU seconds on the RTX 4080. The [full results](full-fields.json) and [pilot results](pilot-fields.json) preserve model and capture fingerprints, thresholds and per-view-family metrics. [Labeled full capture examples](labeled/native-grid-full.png)

| Role on the same 24 portal test views | Horizontal seam F1 | Vertical seam F1 | Corner F1 | Supported pixel F1 |
| --- | ---: | ---: | ---: | ---: |
| Baseline · Original dense reader | 27.49% | 25.91% | 9.89% | 82.66% |
| Experiment · Continue training on original captures | 24.23% | 27.67% | 7.74% | 81.05% |
| Experiment · Train with the native curriculum | 46.08% | 42.36% | 26.98% | 97.26% |

On the 12 dusk test views, the curriculum arm improved corner F1 from 1.17% to 19.66%. On the separate 56-view transfer panel, it improved corner F1 from 18.00% to 21.78%, with horizontal seam F1 rising from 38.80% to 41.25%. It improved the balcony validation family as well. Each curriculum evaluation split has one held-out geometry and six palette variants. A wider geometry and decorative-state follow-up is required for generalization claims. [Curriculum checkpoint](native-curriculum.pt) · [Equal-budget training control](original-captures-control.pt)

## Decoded replay

On 112 archived views, re-score the same bank of source-derived ruler options using the original and fine-tuned fields. This is the previous field-dominated comparison. The same atlas, resampler and assembler consume each option, and each resolved export uses a single whole-build translation. The two fine-tunes leave the 14 validation views identical to the incumbent. A new model only reaches a final pack on frames where a different source-derived proposal survives the downstream gates. [Original reader](original-reader-decoded-metrics.json) · [Equal-budget training control](original-captures-control-decoded-metrics.json) · [Curriculum decoding and per-view provenance](native-curriculum-decoded-views.json.gz)

### Floating branch scorecard

Source-only integration behavior at `d391937`, carried forward to `58bab0d`. The latter landed workflow instructions. The predictor and its public default did not change.

42 held-out lighting views.

| Role | Placement F1 strict / facade | Position + material F1 strict / facade | Correct / missed / extras |
| --- | ---: | ---: | ---: |
| Baseline · Appearance Grid | 39.01% / 42.82% | 24.50% / 26.91% | 10,786 / 28,322 / 5,402 |
| Experiment · Original reader | 39.23% / 43.06% | 25.10% / 27.58% | 10,843 / 28,265 / 5,325 |
| Experiment · Original captures control | 39.47% / 43.31% | 25.24% / 27.73% | 10,930 / 28,178 / 5,347 |
| Experiment · Native curriculum | 39.21% / 43.03% | 25.07% / 27.54% | 10,853 / 28,255 / 5,398 |

56 transfer views from five other building families.

| Role | Placement F1 strict / facade | Position + material F1 strict / facade | Correct / missed / extras |
| --- | ---: | ---: | ---: |
| Baseline · Appearance Grid | 47.01% / 50.86% | 30.56% / 33.28% | 4,674 / 9,146 / 1,391 |
| Experiment · Original reader | 45.83% / 49.57% | 28.90% / 31.47% | 4,572 / 9,248 / 1,558 |
| Experiment · Original captures control | 46.02% / 49.81% | 29.47% / 32.11% | 4,551 / 9,269 / 1,406 |
| Experiment · Native curriculum | 45.81% / 49.55% | 28.51% / 31.04% | 4,564 / 9,256 / 1,541 |

The curriculum arm improved local seams and corners but automatic grid selection lost 110 correct placements and added 150 extras on transfer. Continue to use the checkpoint as experimental evidence. The selection rule has not earned promotion. No new behavior landed in the integration predictor.

**Next planned test.** Use the same labeled geometry to train a wider-context two-axis block-scale and origin predictor. Compare the current candidates with separately corrected block dimensions, direction, origin and visible-cell membership. Measure how many correct faces the fitter offers and whether assembly exports those faces without losing the incumbent's supported cells or neighboring charts.

## Replay

Use the retained native dataset or regenerate it through the scenario recipe. The existing dense reader run supplies its original crop bank, thresholds and checkpoint. The output is a fresh private run directory.

```powershell
python -m benchmark.floating_grid_curriculum_probe PATH_TO_DATASET PATH_TO_ORIGINAL_DENSE_RUN runs/grid-curriculum-probe
python -m benchmark.floating_grid_curriculum_sheet PATH_TO_DATASET runs/labeled-grid.png --case grid-standing-wall-stone-low-left-noon --case grid-standing-wall-stone-low-left-dusk
```

For the decoded comparison, pass the original grid bank and reference archive from the [dense-reader replay](../floating-dense-grid-reader/REPLAY.md). Repeat the following for each fine-tuned checkpoint, with a new output directory. The original calibration JSON provides the validation thresholds.

```powershell
python -m benchmark.floating_dense_grid_options $bank $options $checkpoint $originalNativeMetrics
python -m benchmark.floating_dense_grid_replay $bank $decoded $checkpoint $archive --options $options --pure --heldout-panels
```
