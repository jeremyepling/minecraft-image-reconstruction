---
name: floating-single-run-review
description: Run or inspect one Floating reconstruction and explain its saved surfaces, grid attempts, and export. Use for a supplied screenshot or saved run when Jeremy asks what the build did. Prepare a verified hosted review when requested.
---

Read [the single-run workflow](../../../benchmark/MOBILE_REVIEW.md#review-one-run). Use [the shared publisher skill](../floating-mobile-review/SKILL.md) for a requested hosted review. One owner uses the requested revision and existing settings and verifies the saved handoffs. "One turn of experiments" goes to the experiment coordinator with a one-comparison budget.

1. Confirm the source and revision. For a fresh screenshot, run the ordinary single-image entry point documented in the README. For a saved run, verify its screenshot, handoff and pack receipts.
2. Run `python -m benchmark.build_floating_single_review --source <original-image> --baseline <build-directory> --revision <revision> --summary-only`. Report its counts, selected and unselected chart IDs, guard records and score status directly. If the requested cause remains unclear, return the question, source hash, build path and implicated chart IDs to the coordinator for `floating_failure_analyst` (Astra high). Show the earliest failure and link directly to its surface when the evidence supports it. Include an existing comparison only when requested. Without matched reference geometry, report observed counts and mark accuracy unmeasured.
3. For a requested hosted review, package the verified evidence with `python -m benchmark.build_floating_single_review` and the separate review app checkout. Follow the mobile review skill to deploy the bundle to the existing review project. Verify the hosted routes before treating it as delivered. When access or upload authorization blocks delivery, state the exact blocker promptly.
