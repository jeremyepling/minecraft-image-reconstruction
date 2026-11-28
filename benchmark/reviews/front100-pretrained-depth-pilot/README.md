# DA3 monocular depth on twelve Front 100 views

**Decision for the next round** — Keep Expanded Split-Border with Depth Anything V2. Retain DA3 as a depth-order challenger after changes to the pipeline. Substituting the DA3 field throughout the predictor cost 1,004 correct positions. Using DA3 only to order or partition walls already proposed by the baseline deserves a separate replay.

## Handoff and provenance

Input was one clean noon RGB per independent forward pass. The twelve frame IDs, source hashes, output hashes, model revision, and per-frame timings are in [the inference manifest](inference-manifest.json). Five frames were training, three validation and four test. The sampler and adapter used no evaluator data. The frozen twelve-frame fixture SHA-256 was `14d3eabb595f62fe36babd0aa0d24c55b0e586476b00d8d0bfb3b4ad8e79ede0`. The base checkout was `476f9cc`. The previously measured Expanded Split-Border predictor was `b0b6e3b`.

The Apache-2.0 DA3MONO-LARGE checkpoint predicts positive relative depth. The downstream code expects relative inverse depth with larger values for nearer surfaces. The adapter takes the reciprocal and uses bilinear interpolation to map the 322 × 504 field to the V2 518 × 826 lattice. Each method retains its native relative units. The mask consumer then resizes to its working resolution and scales by its own 1st and 99th percentiles. Later partition consumers can use raw relative-depth ratios, so differences in scale, distribution and field quality travel together through the full replacement. The official DA3 input processor used its default 504-pixel long side, patch-aligned resize, ImageNet normalization and one independent input view. The official model ran with CUDA bfloat16 autocast and seed zero, including its native sky handling. Weight size was 1,336,734,448 bytes and the checksum matched the Hugging Face LFS object. [Official model card](https://huggingface.co/depth-anything/DA3MONO-LARGE/tree/f465978e618db8cc79c83b8bbf24964857db1875) · [Pinned model source](https://github.com/ByteDance-Seed/Depth-Anything-3/tree/3d835ec1a5802d64a8b8b15f817a1ab54809bfe4)

The candidate retained each verified V2 run's MoGe normal field. The normal field, source image, geometry and material logic, atlas, assembly, pack writer and scorer were fixed. The same adapter in V2 no-op mode reproduced all twelve saved normal and depth fields, assemblies, decoded local coordinates and IDs, aligned world IDs, and scores in 161.0 seconds. The existing textual surface-stage labels still say Depth Anything V2 in some downstream files. The per-image field receipts identify the model actually used.

## Local measurement and visible export

Across independent short-range comparisons the DA3 near/far sign was correct on 41,072 of 42,026 pixel pairs (97.73%), up from 38,168 (90.82%). A majority of samples was correctly ordered for 231 of 239 visible surface pairs, up from 214. A pair spans eight horizontal or vertical pixels on a two-pixel sampling lattice. Both endpoints must hit different visible surfaces with the same vertical wall direction and differ by at least half a block of camera-space Z. This evaluates the ordering at selected surface boundaries. It does not measure metric depth or the correctness of an entire fitted plane. [Exact per-image counts](signed.json)

Correct positions fell from 2,510 to 1,506. The registered output gained 637 correct positions and lost 1,641. Extras fell from 14,100 to 12,256 through 5,497 additions and 7,341 removals. Counted masks fell from 314 to 293 while oriented charts rose from 40 to 49. On Crane 081 the winning chart changed from mask-0 to mask-1-wall-0. The two arms both oriented two charts and selected one. The export shrank from 1,171 to 145 placements and correct positions from 884 to 132. The same image improved from 1,733 to 1,767 correct depth signs out of 1,776. All twelve exported orientations resolved in both arms.

## Replay

On the prepared PC, use the original frozen inputs and fresh output directories for repeated runs. The runtime package versions are in [the environment lock](runtime-lock.txt). Use the existing private checkpoint and upstream checkout or restore their pinned versions from the official sources. The full ordinary downstream run used the established benchmark Python plus the shared ONNX and OpenCV packages.

```powershell
$root = 'C:/code/minecraft/minecraft-image-reconstruction'
$pilot = "$root/runs/front100-pretrained-pilot"
$depth = "$pilot/depth"
$fixture = 'C:/code/minecraft/workspace/artifacts/reconstruction-fixtures'
$donor = "$root/runs/front100-main-loop-20261128/baseline"
& "$depth/venv/Scripts/python.exe" benchmark/front100_da3_inference.py "$pilot/baseline/rgb-inputs.json" "$depth/da3" "$depth/model.safetensors" "$depth/retest-fields"
$py = 'C:/Users/jerem/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
$env:PYTHONPATH = "$fixture/runtime/onnxruntime-1.23.2;$fixture/runtime/opencv-4.12.0.88"
$env:OMP_NUM_THREADS = '1'
$env:OPENBLAS_NUM_THREADS = '1'
& $py -m benchmark.front100_da3_replay "$pilot/baseline/fixtures.json" $donor "$depth/retest-fields" "$fixture/floating-front-100-v1-java26.3/atlas" "$depth/retest-candidate" --workers 5
& $py -m benchmark.front100_da3_replay "$pilot/baseline/fixtures.json" $donor "$depth/retest-fields" "$fixture/floating-front-100-v1-java26.3/atlas" "$depth/retest-noop" --noop --workers 3
& $py -m benchmark.front100_da3_signed "$pilot/baseline/fixtures.json" $donor "$depth/retest-fields" "$depth/retest-signed.json"
```

Loading the model took 1.954 seconds. Processing the twelve frames took 1.034 seconds in total, including a 0.464-second first frame. Peak allocated tensor memory was 1,614,571,008 bytes on the RTX 4080. The 5-worker candidate geometry and scoring replay took 101.4 seconds, with the no-op replay also running. The retained model fields include both direct and reciprocal arrays. A future predictor can reuse these fields without repeating DA3 inference.

## Floating branch scorecard

Twelve of 100 original full-block noon views. Counts are correct / missed / extra. Typed F1 requires the exact material at the registered position.

| Method | Strict placement F1 | Facade placement F1 | Strict / facade typed F1 | Strict counts | Facade counts |
| --- | ---: | ---: | ---: | --- | --- |
| Baseline — Expanded Split-Border, carried forward | 18.61% | 19.11% | 2.25% / 2.31% | 2,510 / 7,856 / 14,100 | 2,509 / 7,147 / 14,100 |
| Candidate 1 — DA3 inverse depth | 12.48% | 12.85% | 1.76% / 1.81% | 1,506 / 8,860 / 12,256 | 1,504 / 8,152 / 12,256 |

The candidate lost 6.13 strict and 6.26 facade placement F1 points, lost 1,004 strict correct placements, and removed 1,844 extras. The experiment remains on its own branch. Integration keeps V2.
