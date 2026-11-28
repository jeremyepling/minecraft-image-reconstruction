# Choosing a reconstruction decision method

During an authorized round, the coordinator or assigned repair agent may train and test a bounded local decision model without a separate approval. Pick one handoff, name the affected export error, and use the current round's deadline and private run directory.

| Evidence | What to try |
|---|---|
| A direct source measurement separates useful options | Test the smallest rule against the incumbent. Keep the same downstream assembly and scorer. |
| The needed edge, texture or depth evidence is missing or weak | Try a runnable pretrained cue or an independent classical measurement on the same images. Check the local model catalog and compare its real use at the handoff. |
| The correct output is frequently absent from the frozen option bank | Improve proposal generation. Consider training an estimator if an exact-input replay demonstrates payoff and the visible labels support the proposed target. |
| The correct option exists, a perfect chooser beats the simple rule, and the decision varies across several independent buildings | Test a small local chooser using only cues available in the declared screenshot input. |

## Execute a learned chooser

1. Freeze the available outputs, including the incumbent. Score every option on the same development images. Compare a simple source-only rule with a reference-only best choice, and count how many buildings have a meaningful disagreement. Also count how often every option misses a required visible position. Distinguish gains seen only with reference answers from recoverable source evidence.
2. Use source features available at the real decision, such as independent crop agreement, orientation support, native coverage, or component continuity. Use visible truth for training targets and scoring. Keep occluded and unobserved space unknown. Group every angle and lighting variant of a layout within its building-family split. Keep reviewed cases as development or regression examples.
3. Start with a small regularized model or shallow tree. Fit and calibrate on development buildings, include an incumbent or abstain outcome, and freeze feature definitions, options, loss, model and threshold before scoring held-out families. Track the cost of misses and extras and the loss of placements backed by photographed faces. Keep the ordinary score unchanged.
4. Run the frozen model through ordinary assembly and export. Have the scoring agent compare the same decoded packs or variants for the incumbent, rule and learned model. Record paired strict/facade placement and material, correct and extra turnover, unresolved exports, family regressions and matched inference time. Keep useful results as challengers until the tests support promotion.

Save the exact training and replay commands, model or checkpoint, feature schema, label definition, split, producer and input digests, thresholds and scores. Reuse the same model or saved fields for later retests when the inputs and feature contract still match.

For an existing local training example, see the [inset mask chooser trainer](inset_mask_chooser_train.py) and its [paired evaluation](reviews/inset-mask-chooser-01/README.md). Reuse its evaluation pattern for new decisions while keeping the feature and label definitions specific to the selected handoff.
