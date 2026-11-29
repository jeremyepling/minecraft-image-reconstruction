# Visible-block training v1 evidence

The [completed daytime dataset](FULL_DATASET.md) contains 27,648 verified native screenshots. It includes one afternoon replacement for every original dusk view. The [full audit](full-daytime-audit.json) records frame counts, lighting, block IDs and effective state counts.

See the [strengthened learning validation](VALIDATION_PILOT.md) for the tiny overfit check, native preprocessing review, source-only input audit and bounded pilot.

The frozen recipe schedules 27,648 frames for 1,152 deterministic layouts in 48 families. The train, validation and test targets are 18,432, 4,608 and 4,608 frames. The normalized occupancy audit found 1,977 distinct position sets across the matched variants and zero duplicates across layouts, including across splits. The twelve palettes are equally represented, and 338 of the 384 mixed layout pairs contain 5–25% decorative positions. [Recipe audit](recipe-audit-summary.json) · [Base sprite ties](appearance-ties.json)

The independent Java 26.3 smoke captured 32 frames from eight archetypes at 1440 × 900. Smallest edge clearance was 6%. Every one of the 16 light pairs changed visible structure pixels by at least 1.81 mean RGB levels. The verified payload used 69.7 MB, or 2.18 MB per frame. The fixed-settle capture ran for 127.7 seconds and peaked at 167.3 MB including disposable client files. At that peak the drive had 603.2 GB free. The ready-settle capture matched every fixed-settle PNG and raster, including across an interruption. It retained 11 verified frames and captured the other 21 in a second client. The total ready-settle runtime was 103.2 seconds including both startups. [Audit](smoke-audit.json) · [Checksums](smoke-frame-checksums.json) · [Readiness and restart](smoke-resume-and-readiness.json)

The contact sheet shows doors, stairs, an open arcade, and railing gaps. Native crops show rear stone through the oak door and trapdoor. The first-hit labels attribute 535 pixels through the door to the rear stone, and 164 through the trapdoor to stone or smooth stone. [Contact sheet](smoke-contact-sheet.jpg) · [Door ownership](smoke-door-rear-ownership.png) · [Trapdoor ownership](smoke-trapdoor-rear-ownership.png) · [Crop provenance](smoke-cutout-ownership.json)

The first two full-corpus batches admitted 384 frames across 16 layouts, split evenly between train and validation. They covered all eight archetypes and the three secondary lights. The lowest mean visible RGB changes from noon were 5.19 in morning, 1.58 in afternoon, and 16.31 at dusk. Serial capture took 523.1 seconds at 2,643 frames/hour and retained 821.9 MB of verified frames. Peak working storage including client and raw capture files was 1.42 GB. [Development prefix capture](development-prefix-capture.json)

## Bootstrap and Front 100 regression

The first checkpoint used 96 historical curriculum training images plus 32 new smoke training images. Its validation used 24 historical curriculum images. The game was closed. Training took 68.0 seconds on the RTX 4080 and selected epoch 15 of 18. On 110 usable validation walls it got both dimensions exactly right on 3, with mean absolute errors of 2.13 blocks for width and 1.05 for height. The best gate tied keeping the incumbent, so the frozen threshold abstained. This comparison measures the bootstrap. See the runbook for the new-corpus fit and sealed test. [Checkpoint receipt](bootstrap-freeze.json) · [Validation](bootstrap-validation.json)

The development checkpoint used 192 new train and 192 new validation images. Preprocessing and fitting took 147.5 seconds on the RTX 4080. On 653 usable validation walls it measured width exactly on 113, height on 158, and both on 39. Mean absolute width and height errors were 2.13 and 1.48 blocks. Its validation-selected guard also abstained. The same-assembler development comparison used 16 of these validation images, with both variants from each of the eight validation families. It includes per-family and per-condition metrics. [Checkpoint receipt](development-prefix-freeze.json) · [Fit validation](development-prefix-validation.json) · [Paired per-family results](development-prefix-comparison.json)

### Floating branch scorecard

The three-frame Front 100 full-cube regression reran Appearance Grid from integration revision `58bab0d`. The frozen learned arm tied the incumbent. Removing the confidence gate for diagnosis offered 13 of 40 eligible walls and 18 sampled cells. No cell reached 0.80 projected face IoU, and none survived the appearance sampler. The source ruler offered two grids and gained four correct positions and four exact IDs with zero new extras and zero lost neighbors. All four additional registered positions came from Arcade. The experiment lives on `feature/visible-block-training-v1`. Keep it experimental until a new-corpus holdout shows useful proposals and decoded gains. [Paired replay](bootstrap-front100.json) · [Ungated diagnostic](bootstrap-ungated-diagnostic.json)

| Method | Strict / facade placement F1 | Strict / facade position + ID F1 | Correct / missed / extra |
| --- | ---: | ---: | ---: |
| Appearance Grid | 57.81% / 63.00% | 55.52% / 60.50% | 1,310 / 1,903 / 9 |
| Bootstrap reader | 57.81% / 63.00% | 55.52% / 60.50% | 1,310 / 1,903 / 9 |
| Source ruler | 57.94% / 63.13% | 55.64% / 60.63% | 1,314 / 1,899 / 9 |

The carried-forward 100-view integration baseline measured 41.16% / 43.33% placement F1 and 36.31% / 38.23% position-plus-ID F1, with 40,763 correct, 100,809 missed and 15,719 extra. [Front 100 baseline](../../benchmark/FLOATING_BRANCH.md#current-front-100-benchmark)

On the 16 new development views, the reader offered zero of 202 eligible walls, so it reproduced Appearance Grid. The source ruler added 22 registered positions and 11 extras on the decorated Cross Gable view. It added zero exact IDs, lost zero previously correct positions, and offered zero cells at 0.80 projected face IoU. The full-cube views tied on both placement and IDs. These views were from validation families. [Stage and paired metrics](development-prefix-comparison.json)

| Development cohort | Method | Strict / facade placement F1 | Strict / facade position + ID F1 | Correct / missed / extra |
| --- | --- | ---: | ---: | ---: |
| 16 total | Appearance Grid and learned reader | 16.40% / 16.71% | 6.25% / 6.37% | 695 / 4,022 / 3,062 |
| 16 total | Source ruler | 16.86% / 17.18% | 6.23% / 6.34% | 717 / 4,000 / 3,073 |
| 8 full cube | All three methods | 19.20% / 19.64% | 10.02% / 10.25% | 320 / 1,854 / 840 |
| 8 decorated | Appearance Grid and learned reader | 14.59% / 14.84% | 3.81% / 3.88% | 375 / 2,168 / 2,222 |
| 8 decorated | Source ruler | 15.35% / 15.61% | 3.79% / 3.85% | 397 / 2,146 / 2,233 |
