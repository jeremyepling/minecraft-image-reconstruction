# Replay the frozen depth-split transfer

Start in the experiment checkout on this PC. Use a fresh private `runs/depth-split-transfer` output to reproduce the comparison. The predictor is the selected-wall fallback from `d391937`. The plane partition, refit and original witness threshold come from `123e1e2`. The shared DA3 checkpoint and source are pinned by the inference command. The ordinary chart pack and all scored geometry and appearance features are screenshot-only. Reference camera, structure and first-hit files enter evaluation.

The named V1 and Front captures use the existing frozen appearance bank beneath the stable checkout's `runs/floating-grid-headroom-round/grid-bank`. `floating_plane_review.verify_noop` independently locates the published comparator pack by its release digest and decodes both local XYZ-to-ID maps. The external controls use native RGB plus two fresh ordinary baseline evaluations (the ordinary command and its frozen-chart assembly control). Their decoded maps must match. The scorer checks every camera, labels JSON and labels raster SHA. The [score manifest](provenance.json) records the scorer, model-output and training hashes.

Use the numbered source-bank commands in the following order. Each case has its own score/pack directory. Independent external baseline builds can run alongside the fixed bank. Minecraft remains closed.

~~~powershell
$rt='C:/code/minecraft/workspace/artifacts/reconstruction-fixtures/runtime'
$env:PYTHONPATH="$rt/opencv-4.12.0.88;$rt/onnxruntime-1.23.2"
$env:MCIR_PREPARED_ATLAS_26_3='C:/code/minecraft/workspace/artifacts/reconstruction-fixtures/floating-front-100-v1-java26.3/atlas'
$env:MINECRAFT_MOGE_ONNX="$rt/surface-models/moge-2-vits.onnx"
$env:MINECRAFT_DEPTH_ONNX="$rt/surface-models/depth-v2-small-uint8.onnx"
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
$py='C:/Users/jerem/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
$da3='C:/code/minecraft/minecraft-image-reconstruction/runs/front100-pretrained-pilot/depth'
$out='runs/depth-split-transfer'

& $py -m benchmark.floating_depth_split_shapes --build
& $py -m benchmark.floating_depth_transfer_native --build
& $py -m benchmark.floating_depth_transfer_native --additional --build
& $py -m benchmark.floating_depth_split_transfer --field-inputs "$out/inputs.json"
& $py -m benchmark.floating_depth_split_transfer --afternoon --field-inputs "$out/afternoon-inputs.json"
foreach ($field in @(
    @('inputs.json','da3'),
    @('afternoon-inputs.json','afternoon-da3'),
    @('shapes/inputs.json','shapes-da3'),
    @('native/inputs.json','native-da3'),
    @('native-extra/inputs.json','native-extra-da3')
)) {
    & "$da3/venv/Scripts/python.exe" -m benchmark.front100_da3_inference "$out/$($field[0])" "$da3/da3" "$rt/pretrained-models/depth-anything-3-mono-large/model.safetensors" "$out/$($field[1])"
    if ($LASTEXITCODE -ne 0) { throw 'DA3 inference failed' }
}

& $py -m benchmark.floating_depth_split_transfer --workers 6
& $py -m benchmark.floating_depth_split_transfer --afternoon --workers 6
& $py -m benchmark.floating_depth_split_transfer --shapes --workers 4
& $py -m benchmark.floating_depth_split_transfer --native native --workers 4
& $py -m benchmark.floating_depth_split_transfer --native native-extra --workers 4
foreach ($group in 'v1','afternoon','shapes','native','native-extra') {
    & $py -m benchmark.floating_depth_transfer_bank --set $group --workers 4
    if ($LASTEXITCODE -ne 0) { throw 'Option bank failed' }
    & $py -m benchmark.floating_depth_offset_bypass $group --workers 4
    if ($LASTEXITCODE -ne 0) { throw 'Depth bypass failed' }
}
& $py -m benchmark.floating_depth_transfer_results
& $py -m benchmark.floating_depth_transfer_offset_report
& $py -m benchmark.floating_depth_transfer_outliers
& $py -m benchmark.floating_depth_transfer_overlay
~~~

The DA3 helper verifies the model weights SHA-256 and official source commit before inference. It uses the official 504-pixel upper-bound resize, bfloat16 inference and reciprocal positive relative depth. New source SHA-checked fields took median times of 0.065 to 0.121 seconds per image across the five cohorts on the local RTX 4080 after loading. [Per-image inference times, model revision, weights and field SHA-256](fields.json.gz) The normal and depth baseline fields for independently built external controls use the ordinary fixed ONNX models. Per-case source, surface, chart, DA3 and pack hashes can be checked in [the archived rows](rows.json.gz). Timing fields in a regenerated model manifest will vary. The V1 field producer includes 12 excluded Terrace images in its original inference manifest for reproducibility. The predictor, scorer and learner exclude every one.

The [chooser archive](models.json.gz) gives each training-layout list and fitted model. The incumbent is offered with zero utility, the model abstains below 0.03 and held-out families never enter fitting. The feature and stump implementation is ported from `5b28271`. The transfer-specific neighbor feature compares retained parent-external charts, their relative integer coordinates and material IDs. The [outlier archive](outliers.json.gz) includes all baseline frames with at least 900 extra blocks and the after-grid when the guard fired. The [bypass receipts](offsets.json.gz) compare the fitted signed gap with zero, after holding all other chart and source-offset inputs fixed.
