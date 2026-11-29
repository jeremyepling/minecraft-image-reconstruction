# Larger whole-wall reader pilot

This pilot used the original lighting schedule. The 576 training images included 95 morning, 287 noon, 100 afternoon and 94 dusk. The shared validation set included 5 morning, 31 noon, 4 afternoon and 8 dusk. The checkpoint and scores below describe that historical comparison. Use a fresh selection and freshly prepared screenshot inputs when training or evaluating on the replacement daytime dataset.

The reader trained on 576 Minecraft screenshots and was evaluated on the same 48 validation screenshots as the 144-image pilot. This experiment increased both the number of layouts and the share of decorated scenes. The model architecture, fresh initialization seed, loss functions, sampling weights, training schedule and total optimizer updates stayed fixed. The validation images came from eight separate construction families. [Matched training settings](larger-pilot-settings.json)

## What changed in the training data

| Training inputs | First pilot | Larger pilot |
| --- | ---: | ---: |
| Screenshots | 144 | 576 |
| Layouts | 93 | 272 |
| Template families | 32 | 32 |
| Full-cube / decorated screenshots | 128 / 16 | 288 / 288 |
| Wall regions | 2,165 | 11,365 |
| Regions with neither axis measured | 1,297 | 7,782 |

Each family contributed 18 photos, and each archetype contributed 36 full-cube and 36 decorated photos. The eligible capture pool had no decorated staggered-monuments examples, so the other three multi-part families supplied the remaining decorated examples. The original 144 photos were retained. The run drew 64,950 wall examples with replacement over 1,380 updates. Those draws covered every training image and 11,041 different wall regions. The GPU spent 100 seconds updating the model. The fit, including intermediate measurements, took 230 seconds, with 137 MiB peak GPU memory allocated by PyTorch. [Frozen selection](larger-pilot-selection.json) · [Training coverage](larger-pilot-sampled-coverage.json) · [Per-objective losses and timings](larger-pilot-fit.json)

We checked all 624 source and supervision receipts and 12,366 stored training and validation tensors. The 1,001 wall records from the validation screenshots were identical to the first pilot. All the new training images came from batches 1 through 66, before the capture incident. Both native capture jobs had exited before fitting started. [Packed data audit](larger-pilot-packed-audit.json) · [Independent cohort verification](larger-pilot-cohort-verification.json)

## Counting previously unmeasured walls

The first pilot's top geometry checkpoint was epoch 25. The larger pilot's was epoch 30. The following comparison uses the same 392 validation walls with a single supported reference extent and neither axis measured by Appearance Grid. Occupied-cell precision and recall use the supplied reference grid to isolate this task from placement.

| Measure | First pilot | Larger pilot |
| --- | ---: | ---: |
| Exact width | 118 / 392 | 130 / 392 |
| Exact height | 200 / 392 | 210 / 392 |
| Both dimensions exact | 52 / 392 | 67 / 392 |
| Right dimensions among top five guesses | 180 / 392 | 209 / 392 |
| Median grid-corner error | 17.98 px | 15.95 px |
| Known-cell precision / recall | 93.89% / 89.53% | 93.48% / 89.70% |

Forty previously wrong counts became correct and 25 previously correct counts became wrong. Angled views improved from 26 to 44 exact counts on 255 walls. Near-frontal views fell from 26 to 23 on 137 walls. Low-contrast walls improved from 23 to 32 on 198 walls, and ordinary walls in decorated scenes improved from 11 to 22 on 94 walls. These groups overlap. [Paired geometry results](larger-pilot-paired-geometry.json)

## Reproduce on this PC

The two shortlisted model files are in the fixture library under `pilot-larger-v1/fit`. Epoch 30's SHA-256 is `ada1dc8b67fac7fff728877bd5a71aa06e2442e8f48d91891287d17a9cd4af7a`. Epoch 20's is `6fff1a43e8a03b359cac4b129f5b2a119caf54a59345fca5ed1fb5436a88dac2`. The extra CPU workers prepared the final 73 screenshots at 6.70/minute. The preceding five minutes with four workers averaged 5.00/minute. [Preparation timings](larger-pilot-prep-throughput.json)

From the feature worktree, set the paths and dependencies in the [local runbook](../VISIBLE_BLOCK_V1.md). The larger pilot writes to the dataset library under `pilot-larger-v1`. To reproduce the exact selection in a fresh output directory, first decompress the [original selection snapshot](larger-pilot-selection-snapshot.json.gz) into `pilot-larger-v1/selection-snapshot.json`. It records which images had already been prepared when the cohort was frozen. The validation input path is `pilot-source-v2/validation`.

```powershell
& $scorePython -m training.visible_block_larger_pilot freeze --data $data
& $scorePython -m training.visible_block_larger_pilot source --data $data --workers 8
& $scorePython -m training.visible_block_larger_pilot prepare --data $data
& $scorePython -m training.visible_block_larger_pilot audit --data $data
& $python -m training.visible_block_larger_pilot fit --data $data
& $python -m training.visible_block_v1 pilot propose --model "$data/pilot-larger-v1/fit" --baseline "$data/pilot-source-v2/validation" --out "$data/pilot-larger-v1/fit/proposals"
& $scorePython -m benchmark.visible_block_validation_shortlist --model "$data/pilot-larger-v1/fit" --baseline "$data/pilot-source-v2/validation" --proposals "$data/pilot-larger-v1/fit/proposals" --ruler-reference "$data/evaluations/pv2ctrl/summary.json" --out "$data/evaluations/larger-pilot-repeat" --workers 6
```

The [validation selector](../../benchmark/visible_block_validation_shortlist.py) compares the two shortlisted checkpoints using the original five confidence rules and a common assembler. The selection receipt records each threshold, checkpoint SHA, proposal SHA, scoring receipt and failure reason. The independent verifier checked 432 image receipts covering nine unique replays for ten settings.

## What reached the finished builds

**None of the ten settings passed.** Epoch 30 with a confidence threshold of 0.80 made zero offers. At 0.50 it proposed six walls. Four cell footprints matched photographed faces at the required 80% overlap, and the material check dropped all four. This was the best-ranked setting that offered any walls. [Selection and scores](larger-pilot-validation-selection.json) · [Independent validation](larger-pilot-comparison-verification.json)

Without confidence filtering, epoch 20 offered 32 matching footprints. Three passed the material check. All three were on wall regions that the assembler left out of its selected build. In the Open Belfry screenshot the reader even recovered a polished tuff face with the correct texture ID. Epoch 30 with no confidence filter gained 11 correct positions with three new extras and zero newly correct material placements. The gains were all on full-cube images. The 15 decorated validation builds were unchanged. [Trace of the surviving faces](larger-pilot-face-trace.json)

On the prior three Front 100 images, the validation-fixed epoch 30 threshold of 0.50 offered one wall, on Arcade. All three exported builds matched the baseline. The sealed test stayed closed. [Front 100 verification](larger-pilot-front100.json)

Keep the larger reader on its experimental branch. Before investing in a full training run, test whether the builder can attach a well-aligned, image-supported wall and preserve its neighboring walls. The [correct-grid diagnostic](GRID_DIAGNOSTIC.md) shows that the material check can also reject genuinely visible faces.

## Floating branch scorecard

The same 48 pilot validation views used integration baseline `58bab0d`. The learned diagnostic in the table is epoch 30 at 0.50, the best-ranked configuration that proposed any walls. The unfiltered epoch 30 gained 11 correct positions and three extras overall. The source ruler gained 38 correct positions, lost seven neighboring positions and added 30 extras. The trained reader did not improve any of the three Front 100 regression exports.

| Cohort and method | Strict / facade placement F1 | Strict / facade position + ID F1 | Correct / missed / extra |
| --- | ---: | ---: | ---: |
| 48 views, Appearance Grid | 21.00% / 21.99% | 10.19% / 10.68% | 1,940 / 11,363 / 3,234 |
| 48 views, larger reader | 21.00% / 21.99% | 10.19% / 10.68% | 1,940 / 11,363 / 3,234 |
| 48 views, source ruler | 21.26% / 22.27% | 10.13% / 10.62% | 1,971 / 11,332 / 3,264 |
| 33 full cube, baseline and larger reader | 21.54% / 22.82% | 9.62% / 10.16% | 1,088 / 6,993 / 932 |
| 15 decorated, baseline and larger reader | 20.34% / 21.01% | 10.86% / 11.30% | 852 / 4,370 / 2,302 |
| 3 familiar Front 100, baseline and larger reader | 57.81% / 63.00% | 55.52% / 60.50% | 1,310 / 1,903 / 9 |
