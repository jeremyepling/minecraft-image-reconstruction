# DeepLSD on Floating Front 100

**Decision for the next round**

Keep Expanded Split-Border as the baseline. Retire this half-cell phase adapter. Retain the MegaDepth checkpoint and native fields for later experiments. Both charts selected for rephasing lost correct placements. Test the learned field again when the Block Counter can offer alternatives with independent scale and visible neighborhood support, or when a source-only chart scorer can preserve boundary cells and material evidence during refitting.

## Visible grid evidence

DeepLSD estimates distance to a nearby line and its direction. We compared its native distance field with distance to classical OpenCV LSD segments and to Canny edges. For each sufficiently large visible coplanar shared face edge, eleven central samples compared the true edge with a parallel line half a block into the same face. At least eight samples had to pass frontmost ownership checks on both sides and at the control line. Distances were clipped at five pixels. A mean difference within 0.1 pixel counted as a tie. Counts are directed face-edge comparisons, so the two sides of a fully visible seam can both contribute. This diagnostic supplies the geometry of the alternatives. Ordinary reconstruction receives only the RGB and predicted fields.

| Frozen split | Directed comparisons | DeepLSD true / tie / false | OpenCV LSD true / tie / false | Canny true / tie / false |
|---|---:|---:|---:|---:|
| Train, 5 | 12,493 | 9,373 / 1,729 / 1,391 | 4,419 / 4,533 / 3,541 | 6,028 / 2,665 / 3,800 |
| Validation, 3 | 16,774 | 10,396 / 2,990 / 3,388 | 2,844 / 12,189 / 1,741 | 4,666 / 10,493 / 1,615 |
| Test, 4 | 1,301 | 844 / 184 / 273 | 635 / 306 / 360 | 594 / 381 / 326 |

The observatory had 430 true preferences against 860 false ones. The two test vaults accounted for 661 of the 844 true preferences. The field recognized many genuine block seams, with substantial variation by image. These local observations across all splits preceded adapter design. The export run used one fixed rule. Future transfer tests need fresh buildings.

## Source-only export

The adapter considered existing unsplit local-atlas wall charts with at least 24 supported neighboring cell pairs. It compared incumbent grid lines with a half-block shift along each grid axis. The strongest axis qualified at a mean improvement of 0.5 pixel and improvement on at least 60% of the strips. The ordinary mask and atlas sampler rebuilt those cells, restricted to the existing chart's visible footprint. The ordinary sky veto, joins and export followed.

Only Vault 014 and Windmill 055 changed. The mean measured image-distance gains were 0.81 and 0.86 pixel respectively. Vault lost four correct placements and removed 23 extras. Windmill lost eight correct placements, removed nine extras and lost five exact IDs. Across the twelve decoded exports, the adapter gained one correct placement, lost thirteen, added two extras and removed thirty-four. Correct masks, axes, pitch and block extents were never supplied to the adapter.

All twelve no-op assemblies and decoded coordinates and IDs matched the archived baseline. A second control ran the same mask and atlas resampler on the same two charts at their **original phase**. It matched every baseline position and lost three exact block IDs. The phase shift therefore accounts for the net loss of twelve correct positions and two additional exact IDs compared with identity resampling.

## Retesting

The official MegaDepth checkpoint is 102,898,193 bytes with SHA-256 `56e9bae263977caa289ae49802987a67d4f00f376ae7e542176c8ae0a6cc2083`. Checkpoint and source are MIT-licensed. The inference wrapper loads every tensor strictly and uses the official VGG U-Net at `f7d9d6258c0cd25d4f6eea882853565403d289be`. It verifies the imported backbone file even with an extracted source archive. [Official model and license](https://github.com/cvg/DeepLSD/tree/f7d9d6258c0cd25d4f6eea882853565403d289be) · [Checkpoint](https://cvg-data.inf.ethz.ch/DeepLSD/deeplsd_md.tar) · [Paper](https://arxiv.org/abs/2212.07766)

The pilot used Python 3.12.14, PyTorch 2.8.0+cpu, NumPy 2.3.5 and OpenCV 4.12.0.88. Input was a 1440 × 900 native grayscale image decoded with OpenCV, divided by 255, single scale, six CPU threads. The NPZ files contain native H×W float16 arrays named `distance` (pixels, 0–5) and `angle` (line direction in radians modulo π). The tested adapter uses the distance field. Upstream segment extraction and vanishing-point refinement were outside this test.

On Jeremy's PC, the baseline and line run are under `minecraft-image-reconstruction/runs/front100-pretrained-pilot`. The reusable shared model is under `workspace/artifacts/reconstruction-fixtures/runtime/pretrained-models/deeplsd-megadepth`. From this branch, pass a checkout or extracted archive directory that contains `deeplsd/models/backbones/vgg_unet.py`. Use new output directories for a new replay.

```powershell
$shared = 'C:/code/minecraft/workspace/artifacts/reconstruction-fixtures'
$runtime = "$shared/runtime"
$repo = 'C:/code/minecraft/minecraft-image-reconstruction'
$pilot = "$repo/runs/front100-pretrained-pilot"
$line = "$pilot/line"
$base = "$repo/runs/front100-expanded-split-border-20261128"
$python = 'C:/Users/jerem/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
$env:PYTHONPATH = "$line/torch312;$runtime/opencv-4.12.0.88;$runtime/onnxruntime-1.23.2"
$env:MCIR_PREPARED_ATLAS_26_3 = "$shared/floating-front-100-v1-java26.3/atlas"
& $python -B -m benchmark.front100_deeplsd_fields --source "$line/reference" --weights "$runtime/pretrained-models/deeplsd-megadepth/deeplsd_md.tar" --rgb-manifest "$pilot/baseline/rgb-inputs.json" --out "$line/new-fields"
& $python -B -m benchmark.front100_deeplsd_phase --fixtures "$pilot/baseline/fixtures.json" --fields "$line/new-fields" --out "$line/new-phase.json"
& $python -B -m benchmark.front100_deeplsd_replay --baseline $base --fixtures "$pilot/baseline/fixtures.json" --fields "$line/new-fields" --out "$line/new-replay"
& $python -B -m benchmark.front100_deeplsd_replay --baseline $base --fixtures "$pilot/baseline/fixtures.json" --fields "$line/new-fields" --out "$line/new-identity" --identity-resample
```

The committed [field manifest](field-manifest.json) identifies every model output and RGB by SHA-256. The [paired results](results.json) include the baseline, candidate, identity resampler, per-image counts and register-then-decode score comparison. The full local receipts are `line/verified-pair.json`, `line/identity-verified.json`, `line/phase.json`, and `line/replay/original/<frame>`.

## Floating branch scorecard

On twelve of the one hundred clean full-block noon views, the archived Expanded Split-Border outputs measured at `b0b6e3b` were re-decoded against the pilot fixtures for integration revision `476f9cc`. The candidate runs on an experimental branch. Expanded Split-Border remains the integration behavior.

| Arm | Strict placement F1 | Strict correct / missed / extra | Facade placement F1 | Facade correct / missed / extra | Strict / facade exact position + ID F1 |
|---|---:|---:|---:|---:|---:|
| Baseline — Expanded Split-Border | 18.609% | 2,510 / 7,856 / 14,100 | 19.105% | 2,509 / 7,147 / 14,100 | 2.246% / 2.307% |
| Candidate 1 — DeepLSD half-cell phase | 18.550% | 2,498 / 7,868 / 14,068 | 19.046% | 2,497 / 7,159 / 14,068 | 2.213% / 2.273% |

Training and validation exports matched the ordinary baseline. Across the four test images, strict placement fell from 19.409% to 18.287%, facade placement from 19.571% to 18.437%, and exact strict/facade F1 from 2.954%/3.000% to 2.322%/2.360%.
