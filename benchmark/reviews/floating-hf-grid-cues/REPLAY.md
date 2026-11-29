# Replay the HF grid evidence

Run from `experiment/floating-hf-grid-cues`, based on structural-line revision `20d95be`. The decoded comparison requires a separate unmodified integration checkout at `d39193754bcb62aa05bc4efe0e47c7e6a14d487c`. Give each replay a fresh private pack directory. Source screenshots, non-sky masks, chart packets and atlas offers are immutable inputs. Reference maps enter the scoring and provenance tools after source decisions. The saved field archive permits CPU scoring without running either HF model. [Frozen 100-image inputs and native DeepLSD arrays](../floating-hawp-structural-rims/REPLAY.md) · [Brick weights and family splits](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/de68b46/benchmark/reviews/floating-learned-block-seams)

The ScaleLSD adapter executes the authors’ v2 network and learned-only endpoint decoder. It skips eager training, C++ ground-truth encoding and plotting imports. The SuperPoint adapter loads the official Transformers detection classes from a hash-checked source file, constructs all three checkpoint modules, and strictly loads every state key. It executes the encoder and interest-point decoder on native grayscale. The model archive records source/field/checkpoint SHA-256 and per-image inference times. A line's score must exceed 10. The published SuperPoint config sets threshold 0.005 and NMS radius 4. [ScaleLSD source](https://github.com/ant-research/scalelsd/tree/e2751fcd0eb82694abeb12ef7ec9d46237e2ca06) · [SuperPoint source](https://github.com/huggingface/transformers/blob/v4.57.3/src/transformers/models/superpoint/modeling_superpoint.py) · [timm source](https://github.com/huggingface/pytorch-image-models/tree/6e6f3686a7e06bcba37bbd3b7c755f04a516a1e7)

```powershell
$mc = 'C:/code/minecraft'
$integration = "$mc/minecraft-image-reconstruction"
$bank = "$integration/runs/floating-grid-headroom-round/grid-bank"
$fixture = "$bank/guard-noon/appearance/fixtures.json"
$runtime = "$mc/workspace/artifacts/reconstruction-fixtures/runtime"
$models = "$runtime/pretrained-models"
$gpu = "$integration/runs/front100-pretrained-pilot/depth/venv/Scripts/python.exe"
$bench = 'C:/Users/jerem/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
$prior = '../floating-local-line-depth-cues'
$hawp = '../floating-hawp-structural-rims'
$seam = '../floating-learned-block-seams'
$archive = '../floating-atlas-and-corner-checks/benchmark/reviews/floating-atlas-and-corner-checks/atlas-and-corner.json.gz'
$native = "$prior/runs/local-cues/segments"
$out = 'runs/hf-grid-replay'
$review = "$out/review"
New-Item -ItemType Directory -Force "$review/labeled" | Out-Null
git clone https://github.com/ant-research/scalelsd.git "$out/scalelsd"
git -C "$out/scalelsd" checkout e2751fcd0eb82694abeb12ef7ec9d46237e2ca06
git clone --branch v0.9.16 --depth 1 https://github.com/huggingface/pytorch-image-models.git "$out/timm"
curl.exe -fL https://raw.githubusercontent.com/huggingface/transformers/v4.57.3/src/transformers/models/superpoint/modeling_superpoint.py -o "$out/modeling_superpoint.py"

# Alternatively extract fields.zip to "$out/fields" to reuse the measured predictions.
& $gpu -m benchmark.hf_grid_fields $fixture $models $out "$out/fields"

$env:PYTHONPATH = "$runtime/onnxruntime-1.23.2;$runtime/opencv-4.12.0.88"
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
& $bench -m benchmark.hf_grid_score $fixture "$out/fields" $prior $hawp "$review/intersections.json.gz"
& $bench -m benchmark.hf_grid_rims $fixture "$out/fields" $prior benchmark/reviews/floating-hawp-structural-rims/frames.json.gz "$review/structural.json.gz"
& $gpu -m benchmark.hf_grid_offers $bank "$out/fields" $hawp $native $seam "$review/offers.json.gz"
& $bench -m benchmark.hf_grid_headroom $bank "$review/offers.json.gz" "$review/headroom.json.gz"
& $bench -m benchmark.hf_grid_replay $bank "$review/offers.json.gz" $integration $seam "$out/decoded" "$review/decoded.json.gz"
& $bench -m benchmark.hf_grid_replay $bank "$review/offers.json.gz" $integration $seam "$out/oracle" "$review/oracle.json.gz" --archive $archive --oracle
& $gpu -m benchmark.hf_grid_offers $bank "$out/fields" $hawp $native $seam "$review/lighting-offers.json.gz" --lighting-check
& $bench -m benchmark.hf_grid_replay $bank "$review/lighting-offers.json.gz" $integration $seam "$out/lighting" "$review/lighting-decoded.json.gz" --archive $archive
& $bench -m benchmark.hf_grid_trace $bank "$review/offers.json.gz" "$out/decoded" front-066-gabled-hall-full-noon brick $review
& $bench -m benchmark.hf_grid_trace $bank "$review/offers.json.gz" "$out/decoded" front-071-arcade-full-noon scale $review
```

Each changed frame decodes and checks the archived baseline, including its source hash and prior score. Source-only reranking changes a chart's homography in its original coordinate gauge while retaining all original cell slots. The optional oracle decodes each single-wall offer independently with the same assembly path. The transfer scorecard carries forward the verified 56 source-family-disjoint scores and updates the three Cloister registrations from the current integration receipt. [Integration receipts](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/d391937/benchmark/reviews/floating-selected-wall-orientation)
