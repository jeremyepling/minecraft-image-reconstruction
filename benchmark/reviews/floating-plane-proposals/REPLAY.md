# Reproduce receiver-plane proposals

Use the pinned Front capture bank, source handoffs, DA3 fields and 26.3 atlas on this PC. Each script writes under the experiment worktree's ignored `runs/plane-proposals`. For a new measurement, start in a fresh checkout of this branch so earlier per-arm score receipts are not reused. The files under `benchmark/reviews/floating-plane-proposals` are the published results. The benchmark environment must include NumPy, Pillow and OpenCV. Minecraft stays closed.

The existing cache at `floating-local-line-depth-cues/runs/local-cues/da3` supplies the new-layout and afternoon depth fields and most noon fields. The remaining noon fields come from `runtime/pretrained-models/depth-anything-3-mono-large`. Every field is matched by ID, source SHA-256 and NPZ SHA-256 before use.

~~~powershell
$fixtureRuntime = 'C:/code/minecraft/workspace/artifacts/reconstruction-fixtures/runtime'
$benchPython = 'C:/Users/jerem/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
$env:PYTHONPATH = "$fixtureRuntime/opencv-4.12.0.88;$fixtureRuntime/onnxruntime-1.23.2"
$env:MCIR_PREPARED_ATLAS_26_3 = 'C:/code/minecraft/workspace/artifacts/reconstruction-fixtures/floating-front-100-v1-java26.3/atlas'
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
& $benchPython -m benchmark.floating_plane_split_proposals
& $benchPython -m benchmark.floating_plane_local_fit
~~~

For SAM, place the official repository at `runs/plane-proposals/sam2-source` and the official tiny checkpoint at `runs/plane-proposals/sam2.1_hiera_tiny.pt`. The measured source revision was `2b90b9f5ceec907a1c18123530e92e794ad901a4`. Checkpoint SHA-256 was `7402e0d864fa82708a20fbd15bc84245c2f26dff0eb43a4b5b93452deb34be69`. Install the official image inference dependencies in a CUDA-enabled Python environment and run the following from the experiment checkout. The original GPU runtime used torch 2.11.0+cu128, the official 2.1 tiny Hydra config and no CUDA connected-component postprocessing. [Official SAM 2.1 repository](https://github.com/facebookresearch/sam2/tree/2b90b9f5ceec907a1c18123530e92e794ad901a4) · [Official tiny checkpoint](https://dl.fbaipublicfiles.com/segment_anything_2/092824/sam2.1_hiera_tiny.pt)

~~~powershell
$gpuPython = 'C:/code/minecraft/minecraft-image-reconstruction/runs/front100-pretrained-pilot/depth/venv/Scripts/python.exe'
$savedPath = $env:PYTHONPATH
$env:PYTHONPATH = "runs/plane-proposals/sam2-source;runs/plane-proposals/hydra-src;runs/plane-proposals/iopath-src;runs/plane-proposals/portalocker-src;runs/plane-proposals/aiofiles-src/src;$fixtureRuntime/opencv-4.12.0.88"
& $gpuPython -m benchmark.floating_plane_prompted_sam
$env:PYTHONPATH = $savedPath
~~~

The original run used Hydra v1.3.2 source with `python setup.py antlr` in its private checkout to generate its parser. Each frame records the native partition, checkpoint and source hashes, point prompts, selected masks, model scores and duration. The audit opens the native first-hit buffers after the source partitions are frozen.

~~~powershell
& $benchPython -m benchmark.floating_plane_partition_audit
& $benchPython -m benchmark.floating_plane_split_export baseline da3 local sam2 exact exact-zero exact-depth --workers 4
& $benchPython -m benchmark.floating_plane_split_export da3-refit local-refit sam2-refit da3-signed local-signed sam2-signed --workers 4
& $benchPython -m benchmark.floating_plane_split_export exact-refit --workers 3 --ids front-060-terrace-full-afternoon front-080-gabled-hall-full-afternoon validation-cloister3-cool-high-right
& $benchPython -m benchmark.floating_plane_split_export local-refit-lift sam2-refit-lift --workers 3
& $benchPython -m benchmark.floating_plane_source_choice
& $benchPython -m benchmark.floating_plane_change_evidence local-refit sam2-refit exact-refit --ids front-060-terrace-full-afternoon front-080-gabled-hall-full-afternoon
& $benchPython -m benchmark.floating_plane_review
& $benchPython -m benchmark.floating_plane_full_noon --workers 6
& $benchPython -m benchmark.floating_plane_change_evidence local-refit --ids front-018-terrace-full-noon front-053-crane-full-noon front-060-terrace-full-noon
& $benchPython -m benchmark.floating_plane_review --full-noon
~~~

Each source option is saved at `<id>/<arm>/option.json.gz` before scoring. It includes the source SHA, chart cells, grids and parent membership. Modified options also have `export/reconstruction.zip`, assembly, oriented charts and aligned placements. A fallback with `choice: baseline` points to that frame's baseline export. Every pack is decoded. The final review additionally checks each fresh baseline's complete local XYZ-to-block-ID map against the published current pack, which is first located through its verified SHA-256 receipt. Per-frame records in the two published archives contain those hashes and independently scored geometry and material results.
