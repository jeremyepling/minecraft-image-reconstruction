# Which wall-grid corrections survive export?

**Promotion.** Keep `experiment/floating-current-grid-factorial` experimental. Keep the ordinary Floating predictor at `d391937`, measured from integration revision `58bab0d`. The reference interventions are diagnostic. The source packet and its replay reproduced the archived decoded positions, IDs and scores on all 23 distinct layouts and three named Front 100 afternoon views. Two additional Cloister angle controls verified the remaining selected-wall compass fallbacks. [Input and compass verification](input-verification.json.gz)

**Challenger changes.** This branch adds benchmark code and evidence. The most promising new input on the layout set is a wall grid for an existing mask that produced no chart. Supplying only its missing whole faces to the corrected source charts recovered 847 net correct placements and removed three extras. Supplying only missing wall depths recovered 260 net correct placements and added three extras. The two effects interacted when both were present.

**Next planned test.** Generate source-only unit grids for chartless masks and offer each grid beside the current component. Start with a development layout, then freeze the reader and compare native whole faces, matching registered positions and extras on other families. The three Front controls show why a convincing local ruler still needs a stable attachment. [Mask IDs, native face IDs and pixel coverage](chartless-masks.json.gz)

## Four controlled interventions

All 119 source wall charts on the 23 layouts had a recorded wall plane that occupied a majority of the native pixels inside their existing chart footprint and parent mask. These cases span eight building families and contain 5,396 visible blocks. Twenty-three angle/palette/layout captures were used once each. The additional three afternoon controls were chosen from familiar failure cases and scored separately. The source-only predictor never receives the evaluator's owner buffer, recorded image projection or wall-plane labels.

- **Dimensions.** Match the two local derivative magnitudes, in pixels per block, to the recorded plane at a fixed central source grid corner. The corner and both vanishing points stay fixed. Agreement at that one point does not establish agreement elsewhere on a skewed grid.
- **Directions.** Replace the two vanishing directions with the recorded signed axes that best correspond to the source axes. Hold both derivative magnitudes and the anchor pixel fixed. Local dimensions can drift across the chart when the source directions were wrong.
- **Origin.** Move the existing lattice phase to land the same source corner on its nearest recorded lattice corner. This is a **best-fit origin** when pitches or directions disagree elsewhere. Every chart has its maximum pitch discrepancy and 95th-percentile remaining corner phase error recorded in the paired receipt.
- **Visible-cell membership.** Hold the homography fixed. Project each eligible recorded face center back into its grid. Keep a proposed unit only when its photographic face owns more than half the native pixels inside the unit and its projected full-face IoU is at least 0.50. Eligibility requires the parent mask to contain more than half of that face's visible pixels on the assigned plane. Split charts with a common parent divide eligible faces by proximity to source cells. Existing UVs retain their source material, and new UVs receive a source crop texture match. Prune-only and add-only controls isolate the two dictionary changes.

All 16 combinations rerun the ordinary orientation, horizontal chart generation, joins, anchored coplanar passes, projected material reranking, selected-wall orientation fallback, Java pack writer and registration. Geometry-only arms freeze UV indices, material IDs and chart confidence at the input. A reference correction can then move a source crop while the old ID remains at that UV. The four-way arm resamples new cells and retains existing IDs. A separate arm rereads every corrected source chart's materials. Both gave the same placement counts. The projected material pass requires a source parent mask ID. Synthetic recorded-wall chart IDs bypass that material pass and use native screenshot atlas ranking during chart creation. Interpret their position-plus-ID headroom with that handoff difference in mind.

The complete-wall interventions replace chart grouping, normals, grids and membership. One requires a single source wall mask to contain at least half of a face's visible pixels, and the other includes all photographed full-cube wall faces. Neither supplies a reference block ID to the texture matcher. Independent verification recovered exactly the eligible face IDs in each packet across 26 views. Every unit corner agreed with the recorded projection within 2.3 × 10⁻¹⁰ pixels. Regenerating the Twinspire 1 packets from the source RGB also reproduced every stored chart field. [Per-case proofs](input-verification.json.gz)

## Where faces disappear

A face counts once per frame when a cell's native first-hit majority and whole-face IoU both pass. “Selected” includes every selected wall chart. “Winning writer” follows chart overlap and material substitutions all the way to the decoded pack. The final column additionally requires the registered exported XYZ to equal the photographed block's XYZ. A wall face may lose writer ownership when another face describes the same block. The ordinary position score also includes horizontal and partly occluded evidence.

| Method | Offered | Oriented | Selected | Winning writer | Registered to photographed block |
| --- | ---: | ---: | ---: | ---: | ---: |
| Baseline · Appearance Grid | 2,368 | 2,368 | 1,249 | 1,176 | 1,112 |
| Dimensions | 2,410 | 2,410 | 1,243 | 1,189 | 1,095 |
| Directions / skew | 2,381 | 2,381 | 1,070 | 1,022 | 965 |
| Best-fit origin | 2,373 | 2,373 | 1,130 | 1,082 | 1,020 |
| Membership | 2,537 | 2,537 | 1,629 | 1,541 | 1,459 |
| Correct source charts, reread materials | 3,008 | 3,008 | 2,439 | 2,252 | 2,207 |
| Recorded groups, corrected chart faces only | 3,008 | 3,008 | 2,439 | 2,273 | 2,228 |
| Recorded walls inside source masks | 4,467 | 4,467 | 3,815 | 3,420 | 3,420 |
| All recorded visible walls | 4,484 | 4,484 | 3,830 | 3,428 | 3,428 |

On these layouts, the source charts offered 2,368 of 4,859 visible wall faces with whole-face evidence. All 2,368 survived orientation. Component selection kept 1,249. Of the 1,176 remaining after the pack writer resolved overlaps, 1,112 mapped back to the photographed block. Correcting only dimensions increased the offered count by 42, while the ordinary exported score lost 102 correct positions. Correcting directions added 13 local matches and cost 179 selected matches. The geometric corrections interacted. Together, dimensions, directions and origin recovered 377 net correct placements with the original cell list.

Correct membership gained 432 correct positions and lost 419, while removing 965 extras and adding zero. On positions backed by their own photographed wall face it gained 402 and lost 55. Pruning alone removed the same 965 extras but lost 66 net correct positions. Extending alone recovered 61 net correct positions with the existing extra count. On Cloister 3 the source component selected zero whole-face wall matches from 145 offers. The membership correction selected 138 of 147 and changed the strict score from 79 correct to 132. Cloister 1 went from 138 correct to 97 despite selected native matches rising from 95 to 96. [Cloister 3 gain](labeled/validation-cloister3-earth-low-left-wall-grid-ownership.jpg) · [Cloister 1 regression](labeled/validation-cloister1-earth-high-right-wall-grid-ownership.jpg) · [Twinspire 3](labeled/test-twinspire3-earth-low-left-wall-grid-ownership.jpg)

### Missing source charts

Fully corrected source charts offered 3,008 whole faces. Recorded groups inside existing masks offered 4,467. Of the 1,459 additional faces, 1,097 had majority coverage in a mask with no source chart. Another 362 were on a plane that no chart represented in a covering mask. Holding the 3,008 faces fixed and regrouping them into recorded components reproduced the corrected-chart strict correct count on **every layout**. Credited photographic provenance and material IDs can still change. Restoring all 4,467 whole faces on recorded components raised correct placements to 3,983. Including the partially occluded visible units in the same reference packets raised that to 4,217. Those extra units can affect joins and component selection as well as the writer.

A separate join to the archived Block Counter receipts examined the most complete axis count available across each chartless face's covering masks. Of 1,097 layout faces, 852 had neither dimension measured, 117 had one and 128 had both. On the three afternoon views the counts were 964, 146 and 22 of 1,132. This establishes which measurements existed when the grid was missing. The later rejection mechanism for a fully counted mask requires its chart-selection trace. [Count handoff by mask and frame](chartless-count-handoff.json)

Starting from corrected source charts, injecting the two omitted face sets together recovered 1,259 correct placements with unchanged extras. On the three afternoon controls, the same injection recovered 270 correct placements and added 143 extras, all on Gabled Hall 080. Its strict count went from 381 / 518 / 0 with the corrected source charts to 651 / 248 / 143 with the supplements. Crane and Portico kept their previous strict counts. The source-chart bundle gained 553 more correct placements than membership alone on Portico 075. [Gabled Hall 080](labeled/front-080-gabled-hall-full-afternoon-wall-grid-ownership.jpg) · [Crane 081](labeled/front-081-crane-full-afternoon-wall-grid-ownership.jpg) · [Portico 075](labeled/front-075-portico-full-afternoon-wall-grid-ownership.jpg)

## Replay

Use the prepared Java 26.3 atlas and the benchmark Python environment described in [the shared dataset guide](../../FLOATING_SHARED_DATASETS.md). The checkout-local replay stores packs, charts, component origins, source reassignment traces and aligned blocks under `runs/current-grid-factorial/<case>/<arm>/`. Its source inputs come from the archived Appearance Grid guard and lighting handoffs. Run the main command sequence in a fresh experiment worktree. The checker also verifies the three fallback cases using their independent ordinary-build receipts.

```powershell
python -m benchmark.floating_current_grid_factorial
python -m benchmark.floating_current_grid_factorial --transfer
python -m benchmark.floating_current_grid_factorial --fallback
python -m benchmark.floating_current_grid_audit
python -m benchmark.floating_current_grid_audit --transfer
python -m benchmark.floating_current_grid_verify
python -m benchmark.floating_current_grid_figures
```

Detailed receipts include per-case strict and facade scores, counts of gained and lost coordinates and exact IDs, extra changes, selected and rejected chart IDs, native face IDs, transformation parameters, source RGB and evaluator checksums, and measured Java pack hashes. These are offline research inputs. No predictor, model weight or public production setting changed. [23-layout paired receipts](paired.json.gz) · [Three afternoon control receipts](transfer.json.gz)

## Floating branch scorecard

Integration `58bab0d` measures the Appearance Grid predictor at `d391937`. All rows except the baseline are reference-only experiments. F1 and counts below come from the decoded Java packs. Counts are strict correct / missed / extra. The other 97 afternoon buildings and decorative cohort were unmeasured here.

**23 of 23 distinct layouts.** Source charts and four isolated interventions, followed by the combinations. The full recorded-wall inputs can alter component selection, so their scores are measured results rather than mathematical upper bounds.

| Method | Placement F1 strict / facade | Position + material F1 strict / facade | Correct / missed / extra | Δ correct / extra |
| --- | ---: | ---: | ---: | ---: |
| Baseline · Appearance Grid | 40.83% / 42.28% | 24.08% / 25.13% | 1,633 / 3,763 / 970 | 0 / 0 |
| Dimensions | 40.08% / 41.57% | 25.79% / 26.97% | 1,531 / 3,865 / 712 | -102 / -258 |
| Directions / skew | 36.69% / 38.02% | 22.45% / 23.49% | 1,394 / 4,002 / 809 | -239 / -161 |
| Best-fit origin | 38.77% / 40.09% | 25.13% / 26.30% | 1,481 / 3,915 / 762 | -152 / -208 |
| Membership | 46.71% / 48.66% | 34.79% / 36.53% | 1,646 / 3,750 / 5 | +13 / -965 |
| dimensions + directions | 37.78% / 39.15% | 22.95% / 24.01% | 1,445 / 3,951 / 809 | -188 / -161 |
| dimensions + origin | 40.96% / 42.47% | 26.99% / 28.21% | 1,583 / 3,813 / 750 | -50 / -220 |
| dimensions + membership | 48.42% / 50.34% | 35.05% / 36.80% | 1,724 / 3,672 / 1 | +91 / -969 |
| directions + origin | 38.15% / 39.19% | 24.82% / 26.01% | 1,465 / 3,931 / 819 | -168 / -151 |
| directions + membership | 46.46% / 48.42% | 34.57% / 36.29% | 1,633 / 3,763 / 1 | 0 / -969 |
| origin + membership | 45.37% / 47.29% | 37.09% / 38.95% | 1,584 / 3,812 / 3 | -49 / -967 |
| dimensions + directions + origin | 48.84% / 50.41% | 35.35% / 36.90% | 2,010 / 3,386 / 825 | +377 / -145 |
| dimensions + directions + membership | 48.70% / 50.69% | 35.58% / 37.33% | 1,737 / 3,659 / 1 | +104 / -969 |
| dimensions + origin + membership | 49.21% / 51.26% | 38.39% / 40.26% | 1,765 / 3,631 / 13 | +132 / -957 |
| directions + origin + membership | 48.32% / 49.96% | 38.31% / 40.29% | 1,723 / 3,673 / 13 | +90 / -957 |
| dimensions + directions + origin + membership | 66.30% / 68.36% | 52.64% / 55.10% | 2,695 / 2,701 / 39 | +1,062 / -931 |
| Correct source charts, reread materials | 66.30% / 68.36% | 53.92% / 56.44% | 2,695 / 2,701 / 39 | +1,062 / -931 |
| Prune existing cells only | 44.98% / 46.86% | 33.50% / 35.19% | 1,567 / 3,829 / 5 | -66 / -965 |
| Add missing cells only | 42.03% / 43.52% | 24.76% / 25.84% | 1,694 / 3,702 / 970 | +61 / 0 |
| Recorded groups, current chart faces only | 52.32% / 54.05% | 43.46% / 45.66% | 1,920 / 3,476 / 24 | +287 / -946 |
| Recorded groups, corrected chart faces only | 66.30% / 68.36% | 54.78% / 57.34% | 2,695 / 2,701 / 39 | +1,062 / -931 |
| Recorded groups, only native whole faces | 84.58% / 86.57% | 69.17% / 72.15% | 3,983 / 1,413 / 39 | +2,350 / -931 |
| Add faces in chartless masks to corrected charts | 78.94% / 81.29% | 64.01% / 66.65% | 3,542 / 1,854 / 36 | +1,909 / -934 |
| Add missing planes to corrected charts | 70.42% / 71.99% | 56.09% / 58.85% | 2,955 / 2,441 / 42 | +1,322 / -928 |
| Add both sets to corrected charts | 84.23% / 86.20% | 67.55% / 70.47% | 3,954 / 1,442 / 39 | +2,321 / -931 |
| Recorded walls inside source masks | 87.38% / 89.44% | 70.45% / 73.41% | 4,217 / 1,179 / 39 | +2,584 / -931 |
| All recorded visible walls | 87.70% / 89.76% | 70.61% / 73.57% | 4,244 / 1,152 / 39 | +2,611 / -931 |

**3 of 100 Front 100 afternoon views.** Portico 075, Gabled Hall 080, and Crane 081 share the same source, scorer and atlas in every row.

| Method | Placement F1 strict / facade | Position + material F1 strict / facade | Correct / missed / extra | Δ correct / extra |
| --- | ---: | ---: | ---: | ---: |
| Baseline · Appearance Grid | 55.21% / 58.61% | 52.11% / 55.32% | 3,062 / 4,893 / 75 | 0 / 0 |
| Dimensions | 55.21% / 58.61% | 51.97% / 55.17% | 3,062 / 4,893 / 75 | 0 / 0 |
| Directions / skew | 55.21% / 58.61% | 52.83% / 56.09% | 3,062 / 4,893 / 75 | 0 / 0 |
| Best-fit origin | 55.21% / 58.61% | 52.85% / 56.11% | 3,062 / 4,893 / 75 | 0 / 0 |
| Membership | 57.60% / 61.13% | 52.64% / 55.86% | 3,218 / 4,737 / 0 | +156 / -75 |
| Correct source charts, reread materials | 64.32% / 68.06% | 60.82% / 64.36% | 3,771 / 4,184 / 0 | +709 / -75 |
| Recorded walls inside source masks | 65.17% / 68.93% | 63.36% / 67.01% | 3,845 / 4,110 / 0 | +783 / -75 |
| All recorded visible walls | 65.20% / 68.97% | 63.27% / 66.92% | 3,848 / 4,107 / 0 | +786 / -75 |
| Prune existing cells only | 55.52% / 58.97% | 52.40% / 55.65% | 3,057 / 4,898 / 0 | -5 / -75 |
| Add missing cells only | 57.28% / 60.76% | 52.36% / 55.54% | 3,223 / 4,732 / 75 | +161 / 0 |
| Add faces in chartless masks to corrected charts | 64.71% / 68.43% | 60.76% / 64.26% | 3,834 / 4,121 / 60 | +772 / -15 |
| Add missing planes to corrected charts | 63.19% / 66.77% | 59.48% / 62.86% | 3,788 / 4,167 / 247 | +726 / +172 |
| Add both sets to corrected charts | 66.58% / 70.31% | 61.97% / 65.44% | 4,041 / 3,914 / 143 | +979 / +68 |
