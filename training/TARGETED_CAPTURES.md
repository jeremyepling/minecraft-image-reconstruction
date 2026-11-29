# Targeted Minecraft captures for reconstruction models

Use the scripted Minecraft client when a saved dataset lacks a failure mode, recent gains are flattening, or a manual rule keeps trading one error for another. Within an authorized reconstruction experiment agents may author targeted scenes, capture them, derive visible labels and train a bounded model locally. The training model may address surfaces, grid fitting, depth, assembly decisions, materials or another named handoff.

## Brief the scenario author

Name the handoff and the result that would justify the extra data. Specify actual block IDs and states, dimensions, structure coordinates or shapes, camera placement, lighting, and a counterexample that should keep the incumbent. A useful grid brief could ask for a 15-block smooth-stone wall, a second wall at a right angle, and a shallow recess with the same material on both depths. Pair true block boundaries with deceptive texture lines, shadows, silhouettes and same-plane material changes. Give the model both valid cues and plausible wrong answers.

For broader material coverage, emphasize stone and smooth stone, tuff, deepslate, copper at varied weathering states, and a range of wood species and grain directions. Include terracotta and concrete. Use lower coverage for wool unless a particular failure calls for it. This is a collection priority, with per-material counts to show the actual mix. Capture explicitly rotated logs and other state-dependent faces. Score slabs, stairs and other shaped decorations separately from a full-cube grid when their targets differ.

Choose viewpoints and lighting that expose the failure. Capture real morning, noon and afternoon when illumination matters. Use close, distant and oblique views and check that the parent screenshot passes the applicable framing rules before deriving crops. For scale or convergence, use both native-detail crops and views showing several cells. Reserve whole structure families before tuning, keeping their variants, angles and lights together. Report independent layouts as well as screenshot and crop counts.

## Capture and verify

Use a disposable world, scripted placement and camera positioning, server block-state readback and native framebuffer capture. Reuse the checkout's capture runtime and visible label generator. Assign fixture authoring to the Minecraft scenario author and verification to the Minecraft playtester. Prefer offscreen capture when the renderer supports it. Run an internally scripted capture as ScriptedClient when a window is needed. [Capture runtime](../runtime/README.md)

Record raw RGB, build and camera IDs, requested and observed clock and view, Java version, block-state readback, actual camera, per-pixel frontmost face IDs and depth, visible face directions, projected corners and exact block IDs. Retain the recipe, split, capture and label checksums, and a labeled visual spot check. Derive targets from the visible pixels in each individual view. The unobserved world stays unknown. Exclude reference pose, readback and labels from ordinary predictor inputs.

Verify at least one small batch through the normal capture and label path before broadening the recipe. Freeze the admitted list and compare a new model with the source-only incumbent on the same images. For a grid model, report source-projected errors in both block dimensions, direction/convergence, phase and visible-cell coverage before scoring chart selection, final placement and position plus material. A Perfect grid often corrects several inputs together. Change one handoff at a time to measure its separate contribution. For a chooser, measure reference-only best choice over the actual candidates, including the incumbent, before training.

For atlas work, compare canonical appearance and any illumination correction on matched face crops and frozen positions. Verify face directions and state-dependent sprites, score errors by material and lighting, and check decoded IDs through the normal matcher before promotion. Record which capture and calibration conditions were actually used.
