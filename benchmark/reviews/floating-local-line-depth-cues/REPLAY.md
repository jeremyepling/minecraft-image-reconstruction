# Replay the frozen cue experiments

Use a private output directory in this worktree. The baseline and restored model/fixture directories are read-only inputs.

```powershell
$runs = 'C:/code/minecraft/minecraft-image-reconstruction/runs'
$fixtures = 'C:/code/minecraft/workspace/artifacts/reconstruction-fixtures/runtime'
$models = "$fixtures/pretrained-models"
$pilot = "$runs/front100-pretrained-pilot"
$gpu = "$pilot/depth/venv/Scripts/python.exe"
$bench = 'C:/Users/jerem/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
$worktrees = 'C:/code/minecraft/minecraft-image-reconstruction-worktrees'
$guard = "$worktrees/floating-independent-depth-full-guard/runs/idguard-final"
$layouts = "$worktrees/floating-visible-builds-v1/runs/v1-fields"
$bank = "$runs/floating-grid-headroom-round/grid-bank"
$noon = "$bank/guard-noon/appearance/fixtures.json"
$previous = "$runs/floating-boundary-depth-round/grid-atlas-front-100.json.gz"
$out = 'runs/local-cues'
$review = 'benchmark/reviews/floating-local-line-depth-cues'
$env:PYTHONPATH = "$fixtures/onnxruntime-1.23.2;$fixtures/opencv-4.12.0.88"
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
& $bench -m benchmark.floating_local_cue_inputs $runs $models $guard $out
Remove-Item Env:PYTHONPATH
& $gpu -m benchmark.front100_da3_inference "$out/rgb-inputs.json" "$pilot/depth/da3" "$models/depth-anything-3-mono-large/model.safetensors" "$out/da3"
& $gpu -m benchmark.front100_da3_inference "$out/extra-inputs.json" "$pilot/depth/da3" "$models/depth-anything-3-mono-large/model.safetensors" "$out/da3-active"
& $gpu -m benchmark.front100_deeplsd_fields --source "$pilot/line/reference" --weights "$models/deeplsd-megadepth/deeplsd_md.tar" --rgb-manifest "$out/deep-inputs.json" --out "$out/deeplsd" --device cuda
```

The source manifests contain only RGB image paths, hashes and IDs. The official inference adapters were taken from `01aa1f9` (DA3) and `b7ce32d` (DeepLSD). The latter adapter also supports native-resolution float32 CUDA forward passes. The prepared GPU environment used torch 2.11.0+cu128. The adapters verify checkpoint and upstream source revisions. [Fresh inference manifests and timings](field-manifests.json.gz)

For field-to-line decoding install the official [PyTLSD source](https://github.com/iago-suarez/pytlsd/tree/21381ca4c5c8da297ef44ce07dda115075c5a648) into the extraction environment or build its Python module in the private output directory. On this PC the build used MSVC 2019, Python 3.13 headers and the Torch distribution's pybind11 headers. Run the following in an x64 Visual Studio developer command prompt from this worktree.

```bat
git clone https://github.com/iago-suarez/pytlsd.git runs/local-cues/pytlsd
git -C runs/local-cues/pytlsd checkout 21381ca4c5c8da297ef44ce07dda115075c5a648
cl /nologo /O2 /LD /EHsc /std:c++17 /MD /Fo"runs/local-cues/" /I"C:/Python313/include" /I"C:/code/minecraft/minecraft-image-reconstruction/runs/front100-pretrained-pilot/depth/venv/Lib/site-packages/torch/include" runs/local-cues/pytlsd/src/PYAPI.cpp runs/local-cues/pytlsd/src/lsd.cpp /link /LIBPATH:C:/Python313/libs /IMPLIB:runs/local-cues/pytlsd.lib /OUT:runs/local-cues/pytlsd.pyd
```

The decoder verifies the source archive hash before loading the upstream NumPy functions. Native extraction records the compiled PyTLSD binary hash.

```powershell
$env:PYTHONPATH = (Resolve-Path $out).Path
& $gpu -m benchmark.floating_native_line_segments $models $noon "$out/deeplsd" "$out/segments"
$env:PYTHONPATH = "$fixtures/onnxruntime-1.23.2;$fixtures/opencv-4.12.0.88"
& $bench -m benchmark.floating_native_line_test $noon "$out/segments" $previous "$review/line.json.gz"
& $bench -m benchmark.floating_native_line_guard $noon "$review/line.json.gz" "$review/line-guard.json"
& $bench -m benchmark.floating_close_wall_depth $runs $models "$out/da3" $layouts "$review/depth.json.gz"
& $bench -m benchmark.floating_depth_chart_confirmation $runs $guard $models "$out/da3" "$out/da3-active" "$review/confirmation.json.gz"
& $bench -m benchmark.floating_depth_chart_trace "$review/confirmation.json.gz" $runs $models "$out/da3" "$out/da3-active" "$review/chart-trace.json"
& $bench -m benchmark.floating_local_cue_summary $review $previous
& $bench -m benchmark.floating_chart_witness_sheet $bank $review
```
