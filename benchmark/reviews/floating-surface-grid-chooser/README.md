# Floating surface and grid choices

The selector ran the baseline and source-only alternatives through the same downstream crop, assembly and material stages. It evaluated 100 fixed exterior noon shots, 23 additional layouts and 69 other views. The 69-view follow-up used the frozen models and held each family out from its own model's training.

**Promotion.** Retain the trained chooser as an experiment. All 339 photo-backed improvements selected by it came from three previously unresolved Cloister views. Reusing orientation from an already selected wall reproduced all 339 credited matches with the original decoded packs. The narrower fallback is independently verified on [the selected-wall feature](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/feature/floating-selected-wall-orientation/benchmark/reviews/floating-selected-wall-orientation).

| Role and cohort | Strict / facade placement F1 | Strict / facade placement + ID F1 | Correct / missed / extras |
|---|---:|---:|---:|
| Baseline, 100 fixed noon | 41.16 / 43.33% | 36.31 / 38.23% | 40,763 / 100,809 / 15,719 |
| Experiment, trained chooser, fixed noon | 41.16 / 43.33% | 36.31 / 38.23% | 40,763 / 100,809 / 15,719 |
| Baseline, 23 new layouts | 38.68 / 40.03% | 21.93 / 22.89% | 1,547 / 3,849 / 1,056 |
| Experiment, trained chooser, new layouts | 40.83 / 42.28% | 24.08 / 25.13% | 1,633 / 3,763 / 970 |
| Baseline, 69 additional views | 41.64 / 45.08% | 25.16 / 27.68% | 5,124 / 11,968 / 2,392 |
| Experiment, trained chooser, additional views | 43.70 / 47.29% | 27.11 / 29.84% | 5,377 / 11,715 / 2,139 |

## How the decision was trained

The candidate set includes the current pack in every case, source-only scale and prior ruler changes, and saved source-produced masks and refits. It uses no exact masks or golden ruler in candidate production. The fitter predicts outcome improvement with 24 regression stumps using features available at inference, including native RGB/atlas evidence, support and density deltas, structural edges and chart retention. It defaults to the baseline unless the predicted gain clears the validation margin. Source-visible quality is checked retrospectively using the ground-truth owner ID and projected face overlap, with a majority-owner and 0.50 IoU threshold. The trained label rewards native-photo-backed gains, penalizes corresponding losses and penalizes extras.

The hindsight rows in the [model and outcome archive](choices.json.gz) rank actual available source proposals using reference evidence. They estimate available headroom. They are offline comparisons. In particular taking the strongest option by placement F1 can increase extras substantially and lose photo-backed matches. Choosing using the native-photo utility offers a better trade-off. The receipts preserve both outcomes and the extra-block penalty sensitivity.

## Next test

Compare the verified selected-wall fallback plus the current baseline with the guarded DA3 split/refit on fresh families, holding out all views of each structure. Keep the depth ordering and grid changes as distinct options. Add difficult paired examples only where the same downstream handoff changes the decoded result. Compare the simple guard against a chooser using family holdouts and its ability to retain the baseline when evidence is weak.

[Training and camera evidence](training-bank.json.gz) · [Additional candidates](camera-bank.json.gz) · [All-392 unchanged-pack orientation control](selected-anchor.json.gz)
