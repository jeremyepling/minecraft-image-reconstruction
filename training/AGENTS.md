# Planned learned reconstruction work

Read [the shared product intent](../PRODUCT_INTENT.md), [the learning plan](README.md), [the published dataset contract](DATASET.md) and the repository's [AGENTS.md](../AGENTS.md). Build and verify the active v2 archives with the whole-structure framing check. Omit rejected screenshots and their labels from every training and count dataset. Use only accepted parent frames for local texture measurements. Preserve retained screenshots, checksums and family assignments. Use [targeted scripted captures](TARGETED_CAPTURES.md) whenever a specific label or scene is missing, held-out performance flattens, or a manual guard repeatedly fails. Agents may define and generate these captures, then train and evaluate a bounded model as part of an authorized reconstruction experiment.

The user explicitly excludes predicting hidden areas. Train and evaluate recovery of visible surfaces and blocks only. Derive each target from visibility in the actual supplied image(s), even when the complete source world and other views are available. Keep unknown cells separate from observed air. Do not introduce completion, inpainting, hidden thickness, shell closure or extra unseen support blocks. Placing a whole Minecraft cube for an observed face is valid.

Keep source worlds and camera metadata available for labeling and scoring, without leaking them into ordinary evaluation predictions. Preserve building-level splits. Compare a learned stage with the existing stage on identical inputs, and evaluate the resulting visible block placements as well as intermediate measurements. Count unsupported added cells as errors and retain unresolved outputs rather than filling unseen space.

Use the shared `minecraft-algorithm-benchmark` skill for controlled comparisons. Preserve historical results and mark proposed work, diagnostics and implemented behavior accurately.

Before training a placement chooser, measure its headroom on proposed alternatives and join improved 2D matches to currently missed visible block positions. Keep the candidate inputs available at inference time and freeze building-level splits before fitting. Report the change against the ordinary pipeline on the same source images. [Round review guide](../benchmark/ROUND_REVIEW.md)

For visible-block training v1, use the repo-scoped [visible-block training skill](../.agents/skills/visible-block-training/SKILL.md) and the [local runbook](VISIBLE_BLOCK_V1.md).
