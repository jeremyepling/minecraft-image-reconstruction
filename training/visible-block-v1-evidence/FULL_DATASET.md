# Completed visible-block daytime dataset

Full capture, replacement verification and cleanup finished November 29, 2026 at 1:09 p.m. Eastern. The active fixture library contains 27,648 native Java 26.3 screenshots at 1440 × 900, including all 3,936 requested afternoon replacements. Dusk count is zero. [Completion and cleanup receipt](full-daytime-completion.json) · [Complete native audit](full-daytime-audit.json)

| Split | Morning | Noon | Afternoon | Total |
| --- | ---: | ---: | ---: | ---: |
| Training | 3,072 | 9,216 | 6,144 | 18,432 |
| Validation | 768 | 2,304 | 1,536 | 4,608 |
| Sealed test | 2,138 | 254 | 2,216 | 4,608 |
| **All** | **5,978** | **11,774** | **9,896** | **27,648** |

The noon images were already captured when the lighting policy changed. The schedule retained 1,152 layouts in 48 template families. Every family stays in its original split. Across 18,432 full-cube and 9,216 decorated screenshots, the server reported 85 block IDs and 287 block states. The 48 held-out lightning-rod images all have visible rod labels. The smallest measured clearance was 5.97% of the frame. Each of the 13,824 same-camera lighting pairs changed visible building pixels.

## Dusk replacement

The final restart kept 20,640 verified daytime frames, finished the 3,072 outstanding daytime views and rendered an afternoon replacement for each of the 3,936 retired dusk views. The final check reproduced the camera, effective block states, projected geometry, visible-face ownership and depth of each original. Every replacement had a measured clock of 11,400 ticks and different RGB pixels. The comparison took 137 seconds. After it passed, cleanup deleted the 3,936 original frame folders and 165 residual raw dusk PNGs in earlier capture attempts. An independent check rehashed all 20,640 preserved frame receipts. The previously requested review collage remains available as historical evidence. [Review collage](Dusk-training-screenshots.png)

Six replacements corrected an old skylight reading of zero in air directly exposed to the sky. They cover three angles each for Zigzag Wall seed 02 and Offset Piers seed 22. The verifier checked that the sampled column was clear, block and state readbacks matched and only that sky reading changed to 15. The remaining 3,930 pairs matched all parsed server readback fields. For comparisons between the two geometry variants, 6,906 of 6,912 layout/palette/angle combinations share both lighting times. The remaining six share one time. [List of the six combinations](lighting-cutover-counts.json)

## Timing, storage and replay

After deletion, the repair check replayed the admission rules on all six corrected views and three uncorrected views whose old readback files used different byte formatting. All nine passed using the archived receipts. [Post-cleanup repair checks](daytime-repair-proof.json)

The runner logged 4 hours 20 minutes of cumulative capture time, including earlier passes and retries. The final audit ran alongside capture for 37 minutes 43 seconds. Verified frame data occupies 64.76 GB. The complete local capture folder occupies 68.15 GB after cleanup and peaked at 77.48 GB during capture. All sizes use decimal GB.

The canonical dataset on this PC is `C:/code/minecraft/workspace/artifacts/reconstruction-fixtures/training-datasets/visible-block-training-v1/full`. The active plan and full audit are `plan.json` and `audit.json`. Its `lighting-dusk-replacement-v2` directory retains the frame mapping and per-view verification receipts. The runbook contains the capture, resume, audit and cleanup commands. [Local runbook](../VISIBLE_BLOCK_V1.md)

## Model status

The completed dataset changes the images available for future training. The existing 576-image pilot checkpoint used the original lighting mix, including 94 dusk training images. Its better wall measurements yielded no validated final reconstruction gain. Its results remain historical. Prepare new training and validation selections against the daytime plan. The production recommendation remains to resolve the builder's handling of correctly measured walls before full-model training. The sealed test images were checked only for dataset integrity. [Larger pilot results and checkpoint](LARGER_PILOT.md) · [Builder investigation](BUILDER_INVESTIGATION.md)
