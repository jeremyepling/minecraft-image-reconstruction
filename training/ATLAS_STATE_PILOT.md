# Native state-atlas fixture

`floating-state-atlas-pilot-v1` tests whether the observed bark direction, cut end, slab outline or stepped silhouette can carry an explicit Java block state into a placement. The source-only predictor receives one vanilla 26.3 framebuffer image. Dense labels identify only the first opaque model quad hit by each camera ray, including partial faces within a stair or slab. An unseen half, back or support remains unknown.

## Scene selector

The `stage` action always stages four views. Display Rack belongs to development, Offset Steps to test. Keep each layout's clock variants together. At clear noon (6000) and dusk (12600) the layouts share a camera. The respective azimuth/elevation pairs are −28°/+14° and +35°/+22°. Vertical FOV is 55°. A native camera fit targets 90% of one frame axis. Both scenes float in a disposable void world with no floor or random ticking. The client resends vanilla light packets and verifies their arrival.

Each of four groups has three columns and three levels. Let group, level and column be zero-based indices. Display Rack places a block at `(4*group + column, 2*level, 0)` for a 15 × 5 × 1 arrangement. Offset Steps places it at `(3*group + column, group + 2*level, 2*(group % 2) + level)` for a 12 × 8 × 5 arrangement. Add origins (384,145,16) and (768,145,16) respectively.

| Group | Bottom level, columns left to right | Middle level | Top level |
| --- | --- | --- | --- |
| 0 | Oak log with X, Y and Z axes | South-facing bottom stone-brick stair, bottom smooth-stone slab, sandstone | Oxidized copper, stone, oak planks |
| 1 | Spruce log with X, Y and Z axes | West-facing top deepslate-tile stair, top deepslate-tile slab, chiseled sandstone | Waxed oxidized copper, smooth stone, spruce planks |
| 2 | Birch log with X, Y and Z axes | East-facing bottom oxidized-cut-copper stair, bottom waxed-oxidized-cut-copper slab, chiseled deepslate | Red terracotta, tuff, birch planks |
| 3 | Dark oak log with X, Y and Z axes | North-facing top spruce stair, top oak slab, polished tuff | Cyan concrete, vertical deepslate, dark oak planks |

All stairs are straight. Slabs and stairs have `waterlogged=false`. The placement function writes explicit states with strict updates. Each page has 36 occupied cells. Waxed and unwaxed copper deliberately offer an identical-texture pair. The diagnostic candidate catalog keeps all four straight stair facings and both halves available for every selected stair material.

## Capture and verify

Use a new checkout-private output root. The middle command is a scripted native client with its own game directory and disposable save. On the shared PC use the workspace ScriptedClient lock as described in the [targeted capture guide](TARGETED_CAPTURES.md). Point Python at the benchmark interpreter and its pinned OpenCV directory.

```powershell
python -m training.atlas_state_pilot stage --out runs/state-pilot
python -m runtime.capture capture --version 26.3 --run runs/state-pilot
python -m training.atlas_state_pilot labels --out runs/state-pilot
```

Success writes `state-pilot.json` with exactly four frame receipts, the expected dataset/client and layout/pack hashes, per-frame visible state counts and actual mean RGB change across the lighting pair. Verification rejects an incorrect ID/property, pose error over 0.03 blocks or 0.05°, a light resync mismatch, incomplete native framing, missing visible stair/slab geometry, and foreground mean RGB change below one intensity level. The existing renderer stores native PNG, camera, server readback, mesh-derived first-hit face IDs, depth, visible quads and corners for each frame.

The verified pilot contains 28 full cubes, four stairs and four slabs per Display Rack view. Offset Steps exposes 23 full cubes, three stairs and three slabs per view. Both clock pairs have identical owner/depth arrays and camera, with mean visible RGB differences of 41.24 and 31.32 levels. Initial 11000-tick afternoon renders matched noon pixel-for-pixel and were excluded. The admitted immutable frames live at `workspace/artifacts/reconstruction-fixtures/training-datasets/floating-state-atlas-dusk-v1`. [Capture receipt](../benchmark/reviews/floating-state-aware-atlas/pilot-receipt.json) · [Independent verification](../benchmark/reviews/floating-state-aware-atlas/pilot-verification.json) · [Offset Steps, native labels](../benchmark/reviews/floating-state-aware-atlas/labeled/offset-steps-noon-materials.jpg)

