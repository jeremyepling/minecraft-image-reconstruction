# Reproduce the dense reader experiment

Use the retained model for exact checkpoint replay. Training uses seed 734091, CUDA mixed precision and AdamW. The training recipe records the optimizer and model architecture in code. CUDA kernels and library versions can affect a freshly trained checkpoint. The saved model contains weights only.

```powershell
$repo = 'C:/code/minecraft/minecraft-image-reconstruction'
$py = "$repo/runs/front100-pretrained-pilot/depth/venv/Scripts/python.exe"
$bank = "$repo/runs/floating-grid-headroom-round/grid-bank"
$archive = 'C:/code/minecraft/minecraft-image-reconstruction-worktrees/floating-atlas-and-corner-checks/benchmark/reviews/floating-atlas-and-corner-checks/atlas-and-corner.json.gz'
$out = 'runs/dense-grid-reader'
$review = 'benchmark/reviews/floating-dense-grid-reader'
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'

& $py -m benchmark.floating_dense_grid_data $bank $out
& $py -m benchmark.floating_dense_grid_reader $out --epochs 6 --batch 64
& $py -m benchmark.floating_dense_grid_localization $bank $out
& $py -m benchmark.floating_dense_grid_options $bank "$out/full-options" "$out/dense-grid.pt" "$out/native.json" --include-train
& $py -m benchmark.floating_dense_grid_replay $bank "$out/phase" "$out/dense-grid.pt" $archive --all-noon
& $py -m benchmark.floating_dense_grid_replay $bank "$out/offered-replay" "$out/dense-grid.pt" $archive --options "$out/full-options"
& $py -m benchmark.floating_dense_grid_replay $bank "$out/pure-replay" "$out/dense-grid.pt" $archive --options "$out/full-options" --pure
& $py -m benchmark.floating_dense_grid_replay $bank "$out/full-pure" "$out/dense-grid.pt" $archive --options "$out/full-options" --pure --all-noon
& $py -m benchmark.floating_dense_grid_replay $bank "$out/full-preserve" "$out/dense-grid.pt" $archive --options "$out/full-options" --pure --all-noon --preserve-cell-count
& $py -m benchmark.floating_dense_grid_replay $bank "$out/heldout-pure" "$out/dense-grid.pt" $archive --options "$out/full-options" --pure --heldout-panels
& $py -m benchmark.floating_dense_grid_replay $bank "$out/heldout-preserve" "$out/dense-grid.pt" $archive --options "$out/full-options" --pure --heldout-panels --preserve-cell-count
& $py -m benchmark.floating_dense_grid_replay $bank "$out/traced" "$out/dense-grid.pt" $archive --options "$out/full-options" --pure --cases front-066-gabled-hall-full-noon front-041-windmill-full-noon front-084-vault-full-noon test-twinspire1-earth-low-left train-arcbridge3-earth-low-left
& $py -m benchmark.floating_dense_grid_examples $out --bank $bank
& $py -m benchmark.floating_dense_grid_summary $out --bundle $review
```

To use the retained checkpoint after generating crops, copy `$review/dense-grid.pt` to `$out/dense-grid.pt` and run `benchmark.floating_dense_grid_reader $out --reuse` in place of training. Native metrics require OpenCV, NumPy and the saved PyTorch environment. Decoded comparisons additionally use the Minecraft 26.3 calibrated atlas, archived chart handoffs, source masks and baseline Java packs. The material atlas is resolved using the same production discovery code as the incumbent.

Each manifest row contains RGB, camera, native face-map, face metadata, crop archive and cohort manifest digests. Every changed frame's replay verifies the frozen decoded coordinates, block IDs and scores before substituting any ruler. Resampling the unchanged homography must preserve every cell and block ID. Untouched frames carry the corresponding verified integration receipt. Cloister’s three selected-wall orientation fallback results are read from the integration verification. Candidate packs, per-crop coordinates and RGB chips remain in the private output directory above.

Field-only option ranking gives the field a weight of one million relative to the atlas score, which settles close or exact ties. The names `network` and `gradient` in the JSON receipts follow the older phase replay schema. `reference_pack_choice` chooses among incumbent, gradient and dense exports for each image by strict placement F1, then more correct and fewer extras. It is a reference-assisted diagnostic over those three actual exports. The sum is not optimized for the pooled F1 objective. No reference choice reaches the predictor.
