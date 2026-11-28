# Pretrained models for Floating experiments

On this PC the shared cache is `C:/code/minecraft/workspace/artifacts/reconstruction-fixtures/runtime/pretrained-models`. Each model directory retains the original checkpoint and a ZIP of the pinned upstream source. Verify checkpoint hashes before reuse. The pinned upstream pages below provide the downloads when setting up another machine.

| Model | Cached checkpoint and source | Checkpoint SHA-256 | License |
| --- | --- | --- | --- |
| [DeepLSD MegaDepth](https://github.com/cvg/DeepLSD/tree/f7d9d6258c0cd25d4f6eea882853565403d289be) | `deeplsd-megadepth/deeplsd_md.tar`, source `f7d9d6258c0c` | `56e9bae263977caa289ae49802987a67d4f00f376ae7e542176c8ae0a6cc2083` | MIT |
| [Depth Anything 3 Mono Large](https://huggingface.co/depth-anything/DA3MONO-LARGE/tree/f465978e618db8cc79c83b8bbf24964857db1875) | `depth-anything-3-mono-large/model.safetensors`, [source `3d835ec1a580`](https://github.com/ByteDance-Seed/Depth-Anything-3/tree/3d835ec1a5802d64a8b8b15f817a1ab54809bfe4) | `7a799a7f95eb8d4c404c2ca8be3dc3276b350a417ddc4420db72ba850cc0e960` | Apache-2.0 |

Each model also has a `front100-pilot-noon` folder with 12 source-derived NPZs and a manifest of image hashes, field hashes and preprocessing. DeepLSD stores line distance in native image pixels and direction in radians. The depth cache retains the raw relative prediction and its reciprocal in the units expected by the current inverse-depth consumer.

## When to retest

At round planning, check whether a changed stage now consumes a cue the cached model can supply, or whether a different source-only goal or configuration makes it relevant. Record the last tested handoff and why the new test could change the decision. Reuse matching model outputs when checkpoint, preprocessing and source hashes match. Rerun the affected downstream consumers and pair them with the current baseline. Fit new options on development buildings and use fresh families for consequential promotions.

- **DeepLSD.** Revisit native line distance and direction after better wall crops, pitch hypotheses or junction evidence arrive. Test phase, pitch and junction support as distinct uses. A negative result for one use still leaves the other uses open.
- **Depth Anything 3.** Revisit the raw relative depth after changes to normalization, foreground masking, same-facing plane separation or grid attachment. Compare a direct swap and a local disagreement cue separately when both can plausibly help. Keep the depth representation and sign explicit at each consumer.

Keep any new configurations alongside prior receipts, including null results. Record the checkpoint version, source image hashes, preprocessing, output units, affected handoff, stage result and decoded export result. [First pilot](reviews/front100-pretrained-pilot/README.md)
