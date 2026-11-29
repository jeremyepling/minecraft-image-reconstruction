---
name: visible-block-training
description: Train and evaluate this repository's whole-wall grid reader on the verified Minecraft Java 26.3 visible-block dataset.
---

Read [product intent](../../../PRODUCT_INTENT.md), [training instructions](../../../training/AGENTS.md), and the [local runbook](../../../training/VISIBLE_BLOCK_V1.md). The live runner and all bulk processing must be scripts or local processes. Use one agent per responsibility and report completed checks from the machine-readable outputs.

- Keep training artifacts and weights in the shared fixture library. Use the standalone Unrenderer Dataset Creation repository for new native capture and verification work.
- Freeze whole template families before fitting. Keep all geometry relatives, palettes, views and light variants in the same split. Use train and validation until weights, proposal rules and thresholds are frozen. Record their digests before opening the sealed test.
- Use a fresh cohort from the daytime plan for training or evaluation. Reuse a screenshot-derived packet only if its frame ID and RGB hash match. Keep historical pilot results labeled with their original lighting mix.
- Use the actual incumbent screenshot-only wall handoff for the primary pilot. Keep whole-image context and exact native RGB chips. Audit the input paths and check image-to-grid transforms visually on low contrast, mortar, oblique views and decorative occlusion.
- Derive targets from the input frame's first-visible faces and rays. Camera pose, world coordinates, depth and truth masks stay on the supervision and scoring side. Distinguish photographed occupancy and clear rays from nearer occlusion. Leave unknown pixels out of occupancy loss and retain competing label extents as ambiguity evidence.
- Start with a 16–32-wall overfit check. At roughly 5–10% capture, fit a bounded family-holdout pilot and run the incumbent inventory by neither, one and both axes. Balance the previously uncounted walls while keeping general examples. Keep full fitting separate from capture and select the checkpoint and confidence gate by validation reconstruction.
- Compare against the same assembler and source-only ruler. Account for matching faces, retained faces, exact registered positions and IDs, extras and any lost neighbors. Report full-cube and decorated families separately and keep Front 100 as regression evidence.
