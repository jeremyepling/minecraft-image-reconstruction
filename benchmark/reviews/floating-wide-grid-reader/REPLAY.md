# Reproduce the wider grid reader experiments

Run from `experiment/floating-wide-grid-reader`, based on `5df42a2`, with the verified 144-frame full curriculum and archived Floating source chart bank. The two checkpoints contain weights only. The records in the native training receipt include the source/reference hashes, frame count and family splits. The earlier native-dense cache contains per-option source features computed with its separately published curriculum checkpoint. The grid-bank fixture manifests and prepared 26.3 atlas are shared read-only inputs. Use a fresh private output directory for a new measurement. The per-case decoded replay can resume an interrupted run from identical code, inputs, weights and options.

```powershell
$repo = 'C:/code/minecraft/minecraft-image-reconstruction'
$py = "$repo/runs/front100-pretrained-pilot/depth/venv/Scripts/python.exe"
$bank = "$repo/runs/floating-grid-headroom-round/grid-bank"
$fixtures = 'C:/code/minecraft/workspace/artifacts/reconstruction-fixtures'
$capture = "$fixtures/training-datasets/floating-grid-curriculum-v1/full"
$dense = 'C:/code/minecraft/minecraft-image-reconstruction-worktrees/floating-grid-curriculum-probe/runs/grid-curriculum-probe-full/add_pilot-options'
$run = 'runs/wide-grid'
$env:PYTHONPATH = "$fixtures/runtime/opencv-4.12.0.88"
$env:MCIR_PREPARED_ATLAS_26_3 = 'C:/code/minecraft/workspace/builds/mcir-port-validation/final-cli-26.3/atlas'
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'

& $py -m benchmark.floating_wide_grid_reader $capture $bank $run
& $py -m benchmark.floating_wide_grid_options $bank $run
& $py -m benchmark.floating_rectified_ruler $capture $bank $run
& $py -m benchmark.floating_wide_grid_native $bank $run $dense

foreach ($mode in 'offered','direct') {
    & $py -m benchmark.floating_wide_grid_replay $bank $run $mode
    & $py -m benchmark.floating_wide_grid_replay $bank "$run/rectified" $mode
}
& $py -m benchmark.floating_wide_grid_replay $bank "$run/rectified" field
foreach ($mode in 'offered','field') {
    & $py -m benchmark.floating_wide_grid_replay $bank "$run/rectified" $mode --neighbors
}
& $py -m benchmark.floating_wide_grid_replay $bank $run curriculum --curriculum-options $dense

$pairs = @('front-081-crane-full-afternoon/mask-2-wall-0','train-terrace3-earth-low-left/mask-0-wall-1','test-twinspire3-earth-low-left/mask-3')
& $py -m benchmark.floating_unseeded_ruler $bank $run "$run/unseeded-atlas" @pairs
& $py -m benchmark.floating_neighbor_ruler_pilot $bank "$run/neighbor-pilot" @pairs
& $py -m benchmark.floating_wide_grid_sheet $bank $run "$run/labeled/windmill-and-arcbridge.jpg"
& $py -m benchmark.floating_wide_grid_bundle $run benchmark/reviews/floating-wide-grid-reader
```

For exact checkpoint inference, copy the published `ruler.pt` into the run directory instead of retraining. To use the retained verifier in the same way, put `rectified.pt` in its `rectified` subdirectory and invoke `benchmark.floating_rectified_ruler.score(bank, run/'rectified', run)` using Python `Path` arguments. Hardware and PyTorch kernel changes can affect a fresh fit.

In the packed archived replay schema, `network` holds the raw proposal and `gradient` holds the guarded copy of that same proposal. The field-only decision uses the learned score by itself with a 0.025 margin. The guard name and the per-case footprint and before/after assembly checks identify the actual frozen arm.
