# Reproduce the seam experiments

From the experiment checkout at base `c23fd2c`, use the recorded grid bank and the local CUDA PyTorch runtime. The ordinary bank, its sibling source-handoff directories, and the frozen baseline packs remain read-only. An empty output directory recreates the native strip banks and trains both models.

```powershell
$repo = 'C:/code/minecraft/minecraft-image-reconstruction'
$bank = "$repo/runs/floating-grid-headroom-round/grid-bank"
$py = "$repo/runs/front100-pretrained-pilot/depth/venv/Scripts/python.exe"
$archive = 'C:/code/minecraft/minecraft-image-reconstruction-worktrees/floating-atlas-and-corner-checks/benchmark/reviews/floating-atlas-and-corner-checks/atlas-and-corner.json.gz'
$out = 'runs/learned-seams'
$env:CUBLAS_WORKSPACE_CONFIG = ':4096:8'
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'

& $py -m benchmark.floating_learned_seams $bank $out
& $py -m benchmark.floating_seam_evidence $bank $out
& $py -m benchmark.floating_seam_options $bank $out
& $py -m benchmark.floating_seam_phase_replay $bank $out --reference-archive $archive
& $py -m benchmark.floating_seam_localization $bank $out
& $py -m benchmark.floating_seam_phase_replay $bank "$out/hard-phase" --model "$out/seam-net-hard.pt" --reference-archive $archive
& $py -m benchmark.floating_seam_phase_replay $bank "$out/fine-phase" --scan --model "$out/seam-net-hard.pt" --reference-archive $archive
& $py -m benchmark.floating_seam_phase_replay $bank "$out/front-noon" --scan --front-noon --model "$out/seam-net-hard.pt" --reference-archive $archive
```

The checked-in `seam-net.pt` and `seam-net-hard.pt` contain model weights only. With the supplied checkpoints in the corresponding output paths, the reranking and phase replays can run without retraining. The versioned 26.3 atlas and the reference archive are required for full decoded scoring. Each hash-matched published baseline pack is decoded and compared on every proposed-edit frame. The unchanged frozen receipts came from [the projected-atlas integration verification](../floating-projected-atlas-materials/verification.json.gz).

The report includes the complete source decisions, paired reference scores and frame manifest. The local run additionally retains the individual candidate Java packs in each arm's `phase-packs` directory. The fine-phase and full-noon runs share 14 official held-out test images. The transfer layouts have distinct families from the 72 training and 14 validation layouts. Repeated captures of the same transfer layout are pooled only in explicitly labeled four-view results.
