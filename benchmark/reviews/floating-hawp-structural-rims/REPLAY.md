# Replaying the structural-line comparison

Use the experiment checkout on `experiment/floating-hawp-structural-rims`, based on integration `c23fd2c`. The score-only runner imports two verified historical metric modules from the checkout containing `dee5caa`. The archived 33 DeepLSD segment arrays come from that checkout's private `runs/local-cues/segments` directory. The full chart handoffs and previously verified packs are read-only fixture inputs. [Historical runtime and restore instructions](https://github.com/jeremyepling/minecraft-image-reconstruction/blob/dee5caa/benchmark/reviews/floating-local-line-depth-cues/REPLAY.md)

## Pinned inputs

HAWP used the authors' HAWPv3 Wireframe checkpoint with the default HAWP architecture, grayscale OpenCV resize, original-coordinate postprocessing and line confidence >0.05. Its SHA-256 is `7878dc33ffa99d94b61bca48a67a275aa326b7a088e110bcafa1cfa6457f263f`. The published MD5 is `fdc5487a43e3d42f6b2addf79d8b930d`. Strict state-dict loading executed the official network. The adapter skips imports of unused training, display and CUDA ground-truth encoding modules. [Official source at the measured revision](https://github.com/cherubicXN/hawp/tree/92ae446875ef9296fc95de7313519aabd638ebb5) · [Authors' checkpoint](https://github.com/cherubicXN/hawp-torchhub/releases/download/HAWPv3/hawpv3-fdc5487a.pth)

DeepLSD used source `f7d9d6258c0cd25d4f6eea882853565403d289be`, MegaDepth weights with SHA-256 `56e9bae263977caa289ae49802987a67d4f00f376ae7e542176c8ae0a6cc2083` and PyTLSD `21381ca4c5c8da297ef44ce07dda115075c5a648` with the official normal filter. The 67 control views required new distance/angle fields. Its historical extraction utility also decoded 12 pre-existing pilot fields while extracting the control batch. The scorer takes the historical 33 from the original verified archive and the disjoint 67 from the control directory. Predictions at both HAWP resolutions and the native segments are keyed by source RGB and output hash. [Exact manifests and timings](runtime.json.gz)

The [frozen HAWP segment files](hawp-lines.zip) contain native endpoints and confidence scores for all 200 inferences. To replay scoring without running HAWP, extract the archive into `runs/hawp`. Its three directories match the paths consumed below. The frame IDs, RGB fingerprints and NPZ digests are included in each directory's manifest.

## Commands on this workstation

Use a new output root for a fresh replay. Inference requires the GPU environment. Scoring uses the benchmark Python with NumPy, Pillow and OpenCV. The new HAWP fields, proposals and decoded packs are private to this worktree.

```powershell
$root = 'C:/code/minecraft'
$runs = "$root/minecraft-image-reconstruction/runs"
$fixture = "$runs/floating-grid-headroom-round/grid-bank/guard-noon/appearance/fixtures.json"
$pilot = "$runs/front100-pretrained-pilot"
$models = "$root/workspace/artifacts/reconstruction-fixtures/runtime/pretrained-models"
$prior = "$root/minecraft-image-reconstruction-worktrees/floating-local-line-depth-cues"
$native = "$prior/runs/local-cues/segments"
$gpu = "$pilot/depth/venv/Scripts/python.exe"
$bench = 'C:/Users/jerem/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
$out = 'runs/hawp'
$review = 'benchmark/reviews/floating-hawp-structural-rims'
New-Item -ItemType Directory -Force $out | Out-Null
git clone https://github.com/cherubicXN/hawp.git "$out/source"
git -C "$out/source" checkout 92ae446875ef9296fc95de7313519aabd638ebb5
git clone https://github.com/rbgirshick/yacs.git "$out/yacs"
git -C "$out/yacs" checkout 32d5e4ac300eca6cd3b839097dde39c4017a1070
git clone https://github.com/makinacorpus/easydict.git "$out/easydict"
git -C "$out/easydict" checkout fae493a1380d9b77af0cc9e607571f836bdd2a2c
curl.exe -fL https://github.com/cherubicXN/hawp-torchhub/releases/download/HAWPv3/hawpv3-fdc5487a.pth -o "$out/hawpv3-fdc5487a.pth"
$cases = (Get-Content $fixture -Raw | ConvertFrom-Json).cases
$ids = (Get-Content "$native/manifest.json" -Raw | ConvertFrom-Json).cases.id
$rgb = @($cases | ForEach-Object { @{id=$_.id; image=$_.variants.original.image; source_sha256=$_.rgb_sha256} })
@{cases=@($rgb | Where-Object { $_.id -in $ids })} | ConvertTo-Json -Depth 4 | Set-Content "$out/inputs.json"
@{cases=@($rgb | Where-Object { $_.id -notin $ids })} | ConvertTo-Json -Depth 4 | Set-Content "$out/control-inputs.json"
@{cases=$rgb} | ConvertTo-Json -Depth 4 | Set-Content "$out/all-inputs.json"
$env:PYTHONPATH = "$out/yacs;$out/easydict"
& $gpu -m benchmark.hawp_structural_inference "$out/source" "$out/hawpv3-fdc5487a.pth" "$out/inputs.json" "$out/segments"
& $gpu -m benchmark.hawp_structural_inference "$out/source" "$out/hawpv3-fdc5487a.pth" "$out/control-inputs.json" "$out/control-segments"
& $gpu -m benchmark.hawp_structural_inference "$out/source" "$out/hawpv3-fdc5487a.pth" "$out/all-inputs.json" "$out/highres" --size 768
& $gpu "$prior/benchmark/front100_deeplsd_fields.py" --source "$pilot/line/reference" --weights "$models/deeplsd-megadepth/deeplsd_md.tar" --rgb-manifest "$out/control-inputs.json" --out "$out/control-fields" --device cuda
$env:PYTHONPATH = "$prior/runs/local-cues"
& $gpu "$prior/benchmark/floating_native_line_segments.py" $models $fixture "$out/control-fields" "$out/control-native"
$runtime = "$root/workspace/artifacts/reconstruction-fixtures/runtime"
$env:PYTHONPATH = "$runtime/onnxruntime-1.23.2;$runtime/opencv-4.12.0.88"
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
& $bench -m benchmark.hawp_structural_score $fixture $prior "$out/segments" $native "$out/scores" --highres "$out/highres"
& $bench -m benchmark.hawp_structural_score $fixture $prior "$out/control-segments" "$out/control-native" "$out/control-scores" --highres "$out/highres"
& $bench -m benchmark.hawp_structural_summary $review "$out/scores" "$out/control-scores"
& $bench -m benchmark.hawp_window_score $fixture $out $native "$review/windows.json"
& $bench -m benchmark.hawp_direction_guard $fixture "$out/scores" "$out/control-scores" "$review/guard.json"
& $bench -m benchmark.hawp_structural_repair propose $fixture $runs $out $native "$out/repair-all"
& $bench -m benchmark.hawp_structural_repair replay $fixture $runs $out $native "$out/repair-all"
$priorScore = "$root/minecraft-image-reconstruction-worktrees/floating-atlas-and-corner-checks/benchmark/reviews/floating-atlas-and-corner-checks/combined-summary.json"
& $bench -m benchmark.hawp_repair_evidence $fixture "$out/repair-all" $priorScore $review
& $bench -m benchmark.hawp_review_sheet $fixture "$out/repair-all" "$review/chart-repairs.jpg"
```

The unchanged chart replay checks every decoded block and material against an archived pack with the published SHA-256. Fresh ZIP file timestamps can differ. If replacing an input, start with a fresh private repair directory so the replay cannot reuse an older assembled pack.
