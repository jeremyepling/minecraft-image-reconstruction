# Visible-block training v1

This local experiment captures vanilla Minecraft Java 26.3 buildings and trains a wall grid reader. The reader experiment addresses walls for which Appearance Grid measured neither axis. It recovers grids and visible cells from a single photograph. It leaves the incumbent build available. Read the [visible-only product intent](../PRODUCT_INTENT.md) and the [capture guide](TARGETED_CAPTURES.md).

The capture follows the native grid curriculum at `experiment/floating-grid-capture-curriculum` (`92b3201`). It uses the vanilla block-state and model resolver exercised by `experiment/floating-state-aware-atlas` (`60a38d7`) and extends first-hit ownership through binary-alpha cutouts. The reader takes its separate context and native samples from the earlier wide reader (`ebae3cf`). Its target is a whole-wall projective grid.

## Local environment

Run these commands from the `visible-block-training-v1` worktree. Use JDK 25, an installed Java 26.3 client, and Python with NumPy and Pillow. Training requires CUDA PyTorch for full-speed local runs. The verified CUDA environment on this PC uses PyTorch 2.11.0+cu128 and an RTX 4080.

```powershell
$python = 'C:/code/minecraft/minecraft-image-reconstruction/runs/front100-pretrained-pilot/depth/venv/Scripts/python.exe'
$workspace = 'C:/code/minecraft/workspace'
$shared = "$workspace/artifacts/reconstruction-fixtures"
$data = "$shared/training-datasets/visible-block-training-v1"
& $python -m training.visible_block_v1 --help
```

## Native capture and audit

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
    & $python -m training.visible_block_v1 resume --out "$data/full" --workers 4
}
& $python -m training.visible_block_v1 audit "$data/full" --expected 27648
```

`plan.json` freezes the recipe and frame IDs before rendering. A canonical frame is `frames/<id>/frame.json` plus its five hashed files. Incomplete or mismatched receipts are eligible for repair. Inspect `report.json` for gaps, throughput, disk use and active attempt. Look under `batches` for the native logs of failed attempts. `audit.json` records verified counts, label coverage, server state counts and framing after reading the artifacts. Its scope is the captured root supplied to the auditor.

`--workers` controls the number of isolated clients without changing the frozen plan. Use one client for a quiet run or increase the count on this PC. The coordinator publishes a single status report. Each client uses its own game directory and native-library extraction directory.

To stop cleanly, create `stop-capture` in the capture root. Each active client finishes its current frame and exits. On resume the runner checks the original plan and the hashes of each admitted frame. The matched readiness proof retained all 11 existing frame receipts and captured the other 21. All 32 PNGs, owner and depth maps, and effective-state readbacks matched fixed settling exactly. [Readiness and resume proof](visible-block-v1-evidence/smoke-resume-and-readiness.json)

Use `audit --allow-partial` to inspect an incomplete capture. The independent recipe audit checks expected counts and normalizes geometry under translation, rotations and reflections to catch relatives across splits before rendering.

```powershell
& $python -m training.visible_block_recipe_audit --output "$data/recipe-audit.json" `
    --atlas "$shared/floating-front-100-v1-java26.3/atlas/atlas.json"
```

## Reproducible inference

Fit and select with train and validation families. Open the sealed test only with frozen checkpoint, preprocessing and uncertainty thresholds. The predictor receives only RGB, source-derived wall evidence and the selected game version. Recorded pose, source readback and native labels enter supervision and scoring. A face visible in another camera pose remains unknown for this frame. Compare the candidate, Appearance Grid and a source-only ruler through the same assembler. Review visible cells and lost neighboring walls as well as the final decoded blocks.

```powershell
$runtime = "$shared/runtime"
$scorePython = 'C:/Users/jerem/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
$env:PYTHONPATH = "$runtime/opencv-4.12.0.88"
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$atlas = "$shared/floating-front-100-v1-java26.3/atlas"
$model = "$data/models/full-v1"
& $python -m training.visible_block_v1 train --capture-root "$data/full" --out $model
& $python -m training.visible_block_v1 evaluate --capture-root "$data/full" --split test `
    --model $model --out "$data/evaluations/full-v1-test" --scoring-python $scorePython `
    --scoring-dependencies "$runtime/onnxruntime-1.23.2" --model-root "$runtime/surface-models" `
    --atlas $atlas --workers 4
```

The evaluator prepares the Appearance Grid artifacts from the selected RGB files, freezes all proposals and then loads the references. Its `scores/summary.json` contains the paired per-family and per-condition results. Use `--baseline "$data/front100-regression"` in place of `--capture-root` and `--split` to repeat against the three fixed Front 100 regression images. Baseline preparation can reuse verified source artifacts under the same frozen image selection.

See the [verified v1 receipts and examples](visible-block-v1-evidence/README.md) for capture, training, and regression results.
