# Visible-block training v1

Unrenderer Dataset Creation now owns the V1 recipes, native capture, visible labels and dataset audit. Use its standalone setup and replay commands for new dataset creation work. The capture commands below document the original run and its saved evidence. [Unrenderer Dataset Creation](https://github.com/jeremyepling/unrenderer-dataset-creation)

This local experiment captures vanilla Minecraft Java 26.3 buildings and trains a wall grid reader. The reader experiment addresses walls for which Appearance Grid measured neither axis. It recovers grids and visible cells from a single photograph. It leaves the incumbent build available. Read the [visible-only product intent](../PRODUCT_INTENT.md) and the [capture guide](TARGETED_CAPTURES.md).

The capture follows the native grid curriculum at `experiment/floating-grid-capture-curriculum` (`92b3201`). It uses the vanilla block-state and model resolver exercised by `experiment/floating-state-aware-atlas` (`60a38d7`) and extends first-hit ownership through binary-alpha cutouts. The reader takes its separate context and native samples from the earlier wide reader (`ebae3cf`). Its target is a whole-wall projective grid.

## Local environment

The [exact-grid diagnostic](visible-block-v1-evidence/GRID_DIAGNOSTIC.md) follows photographed faces through the sampler, material check and final placement on the original pilot validation images. It has its own offline replay command.

The [larger reader pilot](visible-block-v1-evidence/LARGER_PILOT.md) compares 576 training images with the original 144 under the same training budget. It includes the local commands, frozen selection, hard-wall counts, placement scores and recommendation.

Run these commands from the `visible-block-training-v1` worktree. Use JDK 25, an installed Java 26.3 client, and Python with NumPy and Pillow. Training requires CUDA PyTorch for full-speed local runs. The verified CUDA environment on this PC uses PyTorch 2.11.0+cu128 and an RTX 4080.

```powershell
$python = 'C:/code/minecraft/minecraft-image-reconstruction/runs/front100-pretrained-pilot/depth/venv/Scripts/python.exe'
$workspace = 'C:/code/minecraft/workspace'
$shared = "$workspace/artifacts/reconstruction-fixtures"
$data = "$shared/training-datasets/visible-block-training-v1"
& $python -m training.visible_block_v1 --help
```

## Native capture and audit

The first full dataset and its daytime replacements are recorded in the [completion report](visible-block-v1-evidence/FULL_DATASET.md).

The smoke sample uses 32 frames from eight archetypes. It exercises paired lighting and both geometry members. The full plan schedules 1,152 seeded layouts across 48 families, with two geometry or state variants and two appearance palettes per pair, three poses and two real lighting conditions. Its expected split is 18,432 train, 4,608 validation and 4,608 test. Each frame retains measured clearances, actual clock and camera, server readback, world and image-space visible face corners, first-hit face ownership and depth, and file SHA-256s. Inspect a native cutout, stairs, a gate or fence opening, and both halves of a door before starting the full run. [Construction manifest](visible-block-family-construction-v1.json) · [Frozen family and palette schedule](visible-block-recipes-v1.json)

```powershell
$smoke = "$data/smoke-check"
& "$workspace/Invoke-MinecraftCheck.ps1" -Kind ScriptedClient -Checkout $PWD.Path -Run {
    & $python -m training.visible_block_v1 smoke --out $smoke
}
& $python -m training.visible_block_v1 status --out $smoke
& $python -m training.visible_block_v1 audit $smoke --expected 32
```

After smoke verification use `capture` for the full plan and `resume` to continue it. Both accept `--limit-batches` for a bounded invocation. Use the same root, recipe, native resolution, batch size and client assets across resumes. The client starts and exits in each batch with its own disposable save. Keep it closed for training and scoring.

```powershell
& "$workspace/Invoke-MinecraftCheck.ps1" -Kind ScriptedClient -Checkout $PWD.Path -Run {
    & $python -m training.visible_block_v1 capture --out "$data/full" --ready-settle --limit-batches 2
}
& $python -m training.visible_block_v1 status --out "$data/full"
& "$workspace/Invoke-MinecraftCheck.ps1" -Kind ScriptedClient -Checkout $PWD.Path -Run {
    & $python -m training.visible_block_v1 resume --out "$data/full" --workers 6
}
& $python -m training.visible_block_v1 audit "$data/full" --expected 27648
```

`plan.json` freezes the recipe and frame IDs before rendering. A canonical frame is `frames/<id>/frame.json` plus its five hashed files. Incomplete or mismatched receipts are eligible for repair. Inspect `report.json` for gaps, throughput, disk use and active attempt. Look under `batches` for the native logs of failed attempts. `audit.json` records verified counts, label coverage, server state counts and framing after reading the artifacts. Its scope is the captured root supplied to the auditor.

`--workers` controls the number of isolated clients without changing the frozen plan. Use one client for a quiet run or increase the count on this PC. The coordinator publishes a single status report. Each client uses its own game directory and native-library extraction directory.

To stop cleanly, create `stop-capture` in the capture root. Each active client finishes its current frame and exits. On resume the runner verifies the active plan against its archived recipe and checks admitted frame hashes. The matched readiness proof retained all 11 existing frame receipts and captured the other 21. All 32 PNGs, owner and depth maps, and effective-state readbacks matched fixed settling exactly. [Readiness and resume proof](visible-block-v1-evidence/smoke-resume-and-readiness.json)

On this PC six private clients captured 990 planned frames in 369 seconds while pilot input preparation was active. Four clients in the preceding ten minutes captured 1,208 frames. That is approximately 9,668 versus 7,248 frames/hour across these different batches. Four clients wrote to the main dataset and two staged disjoint development batches. The six-client run had at least 12 GiB available RAM and 9.2 GiB free GPU memory. The usual launcher can run all six under one writer with `-CaptureWorkers 6`. [Measured resource use and count](visible-block-v1-evidence/six-client-throughput.json)

### Morning and afternoon captures

New captures use morning (400 ticks) and afternoon (11,400 ticks). The original schedule took two pictures at each camera pose, one at noon and one at morning, afternoon or dusk. When capture first switched to morning and afternoon, the dataset contained 23,547 pictures, including 3,936 at dusk. The remaining 4,101 scheduled pictures used morning (2,051) and afternoon (2,050). The subsequent dusk replacement schedules an afternoon capture of each of those 3,936 views. All 48 families retain their splits. [Counts at the first switch](visible-block-v1-evidence/lighting-cutover-counts.json) · [Historical dusk review image](visible-block-v1-evidence/Dusk-training-screenshots.png)

Resume the canonical capture from `full/plan.json`. The directory `full/lighting-continuation-v1` records the first switch. The directory `full/lighting-dusk-replacement-v2` records the second change, including the mapping from each old dusk ID to its afternoon replacement. For comparisons between geometry variants, 6,906 of 6,912 layout/palette/angle combinations have both times in common. For the six listed in the first-switch counts file, compare at their one shared time.

The daytime plan includes 11,774 previously captured noon images, 5,978 morning images and 9,896 afternoon images. The mix varies by split. When evaluating frozen weights, report performance by time of day as well as overall.

The original 144-image and 576-image pilots include dusk observations. Their saved metrics describe the historical images. Freeze future cohorts from the daytime manifest into a new output directory. Rebuild source packets for every new afternoon image. Existing packets for unchanged daytime frames can be reused after checking their RGB hashes.

The full capture has three completion checks: every scheduled frame passes the native integrity audit, all 3,936 replacements reproduce the camera and visible geometry with an actual afternoon exposure, and the active dataset and its raw attempt folders contain zero dusk screenshots. These are the local verification commands for the canonical v1 dataset after the capture runner exits.

```powershell
$audit = "$data/full-dusk-replacement-integrity"
& $python -m training.visible_block_audit_stream "$data/full" $audit --workers 4 --follow
& $python -m training.visible_block_dusk_replacement cleanup "$data/full" --audit "$audit/final.json"
& $python -m training.visible_block_retired_attempts "$data/full" --apply
```

Use `audit --allow-partial` to inspect an incomplete capture. The independent recipe audit checks expected counts and normalizes geometry under translation, rotations and reflections to catch relatives across splits before rendering.

```powershell
& $python -m training.visible_block_recipe_audit --output "$data/recipe-audit.json" `
    --atlas "$shared/floating-front-100-v1-java26.3/atlas/atlas.json"
```

## Learning validation

Use the actual screenshot-only Appearance Grid handoff for each pilot image. Inventory **neither**, **one** and **both** measured axes before choosing training walls. The candidate only offers grids for eligible neither-axis walls. General wall examples remain in training. Freeze the development selection before opening its labels and use the existing validation families for checkpoint selection.

```powershell
$runtime = "$shared/runtime"
$scorePython = 'C:/Users/jerem/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
$env:PYTHONPATH = "$runtime/onnxruntime-1.23.2;$runtime/opencv-4.12.0.88"
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MINECRAFT_MOGE_ONNX = "$runtime/surface-models/moge-2-vits.onnx"
$env:MINECRAFT_DEPTH_ONNX = "$runtime/surface-models/depth-v2-small-uint8.onnx"
$env:MCIR_PREPARED_ATLAS_26_3 = "$shared/floating-front-100-v1-java26.3/atlas"
$pilot = "$data/pilot-v2"

# Freeze once against a quiescent, audited development snapshot.
& $scorePython -m training.visible_block_v1 incumbent freeze --capture-root "$data/full" --out $data
foreach ($split in 'train', 'validation') {
    & $scorePython -m benchmark.visible_block_training_score prepare --baseline "$data/tiny-source-v2/$split" --workers 3
}

$env:PYTHONPATH = "$runtime/opencv-4.12.0.88"
& $python -m training.visible_block_v1 pilot prepare --baseline "$data/tiny-source-v2/train" `
    --baseline "$data/tiny-source-v2/validation" --out "$pilot/tiny-examples"
& $python -m training.visible_block_v1 pilot overfit --index "$pilot/tiny-examples/index.json" `
    --count 24 --out "$pilot/overfit-check"
& $python -m training.visible_block_preprocess_review --index "$pilot/tiny-examples/index.json" `
    --out "$pilot/preprocess-review"
```

On a passing tiny overfit check, prepare the frozen `pilot-source-v2` train and validation packets with the same incumbent commands. Use `pilot prepare`, `pilot fit` and `pilot propose` for the 192-image cohort. Read the command-specific help for exact parameters. Replay the validation shortlist with `benchmark.visible_block_validation_shortlist`. Compare placement, exact IDs, matched projected faces and lost neighbors on the same assembler. Select a candidate and numeric confidence gate using reconstruction results, and keep the incumbent when the candidate has insufficient evidence.

For a larger axis census, use `incumbent freeze --census` with a new output snapshot. It includes every admitted train and validation frame in the frozen plan order. Prepare the two resulting source manifests with the same benchmark worker and run `incumbent inventory` on each baseline directory. The inventory can report partial progress while packets arrive. Keep the sealed test out of development census, fitting and confidence calibration.

The input is the whole-image context, screenshot-derived wall support and four exact 32 × 32 native RGB chips. The projected grid and native ray depth are label-only. At the target plane, classify a first hit on the wall as occupied, an unobstructed crossing as known empty and a nearer hit or an unresolved boundary as unknown. Unknown locations carry no occupancy loss.

The capture-only PowerShell helper keeps the long render job separate from fitting. The pilot check is a separate operation. A failed pilot leaves full-corpus fitting and sealed scoring pending. The historical bootstrap `train` and `evaluate` commands remain available for reproducing the recorded comparisons.

```powershell
./training/Invoke-VisibleBlockTraining.ps1 -Phase Capture -CaptureRoot "$data/full" `
    -Python $python -CaptureWorkers 6
```

See the [verified v1 receipts and examples](visible-block-v1-evidence/README.md) for capture, training, and regression results.
