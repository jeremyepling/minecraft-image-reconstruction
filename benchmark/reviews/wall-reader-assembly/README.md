# Frozen wall-reader experiments

The two comparisons use the 48 previously reviewed development-validation screenshots from eight families, including 33 full-cube and 15 decorative views. They use cached screenshot-only Appearance Grid handoffs at `58bab0d`, validation fixture SHA-256 `c72c4e3d3f0e30135cdae968ba5eb2392fd934024b0d1c50a566aa87148af304`, the stock Java 26.3 atlas and the normal sparse pack writer and scorer. The experiment branch starts from the pinned training revision `cf42ae3` so it can reuse the exact scoring adapter and checkpoints. [Pilot protocol and baseline](../../../training/visible-block-v1-evidence/VALIDATION_PILOT.md)

## Atlas admission and placement

**Reference-only diagnostic.** Take the epoch-20 ungated proposals as originally sampled. The 24 targets are recorded first-hit face matches at projected IoU ≥ 0.80 that the empirical atlas filter dropped. Recheck each expected owner and the fallback flag. Admit those cells while preserving their measured grid, fallback ID and sky export veto. Keep the downstream assembler, material reranker and writer. For all 15 touched views, rebuilding the ordinary and original learned arms reproduced the archived orientation charts, assembly records and decoded coordinate-to-ID maps. The other 33 views use verified archived packs. [Runner](../../wall_reader_atlas_bypass.py) · [Case receipts](atlas-bypass.json)

Five of 24 admitted cells reached the winning component and were written and registered. **Zero reached the world coordinate of the block they depicted.** The five credited position gains landed on other visible coordinates, across two Cross Gable views and one Split Doorway view. Relative to the epoch-20 control there were zero new extras, zero lost neighbors and zero gained exact IDs. The earlier atlas gate suppressed real local geometry, and removing it alone exposed a downstream placement error. In Cross Gable 02, two neighboring photographed units remained beside each other with the same erroneous XYZ offset of (−6, −9, −3). This case can test whether a photographed boundary or adjacent ruler constrains the chart origin relative to the selected structure.

| Method, all 48 views | Strict / facade placement F1 | Strict / facade position + ID F1 | Correct / missed / extra |
| --- | ---: | ---: | ---: |
| Appearance Grid | 21.00% / 21.99% | 10.19% / 10.68% | 1,940 / 11,363 / 3,234 |
| Epoch 20 ungated, original atlas filter | 21.01% / 21.99% | 10.19% / 10.68% | 1,941 / 11,362 / 3,234 |
| Epoch 20, reference-only atlas bypass | 21.06% / 22.04% | 10.18% / 10.68% | 1,946 / 11,357 / 3,234 |

Reproduce with the benchmark Python and environment in the [training runbook](../../../training/VISIBLE_BLOCK_V1.md#learning-validation). Pass the local dataset root and a fresh private output directory.

```powershell
& $scorePython -B -m benchmark.wall_reader_atlas_bypass $data runs/wall-reader-atlas-bypass
```

## Five dimension ranks through the ordinary pipeline

Run frozen epoch 25 on the CPU with the saved image inputs. The original preprocessing yielded 724 usable inputs from 760 eligible masks and 2,692 complete grid proposals from 3,620 attempted rank and mask pairs. Rank 1 matched the archived GPU dimensions and UV cells on all 534 decoded walls and reproduced the learned pack on all 48 images. The five rank arms each use a single rank across a frame's eligible masks, with the model's corner and support heads held fixed. For each candidate pair the decoder computes a new homography and resamples the projected cells. The common empirical atlas filter and assembler run before opening references for scoring. The bank includes Appearance Grid and the deterministic source ruler. [Runner](../../wall_reader_grid_candidates.py) · [Rank and chooser receipts](grid-candidates.json)

Ranks 1–5 offered 20, 18, 22, 4 and 18 face matches at IoU ≥ 0.80, summed over eligible masks. Rank 3 retained two on Offset Span 14 and rank 5 retained one on Open Belfry 00. Both charts still exported zero cells when offered individually. **None of the five ranks exported a photographed match at that threshold.** The per-image reference chooser selected a model rank on three images and added eight coordinate-overlap credits over the best of Appearance Grid and the source ruler. It gained zero exact IDs and added zero extras or further lost neighbors relative to that two-arm chooser. The position-first and ID-first chooser picked the same options. This is a ceiling only over the seven complete builds tested per image. Different ranks mixed within an image, separate candidate alignments, and a different attachment policy can have different outcomes.

| Method, all 48 views | Strict / facade placement F1 | Strict / facade position + ID F1 | Correct / missed / extra |
| --- | ---: | ---: | ---: |
| Deterministic source ruler | 21.26% / 22.27% | 10.13% / 10.62% | 1,971 / 11,332 / 3,264 |
| Epoch 25 rank 1, ungated | 21.03% / 22.02% | 10.18% / 10.68% | 1,943 / 11,360 / 3,234 |
| Epoch 25 rank 3, ungated | 21.05% / 22.04% | 10.18% / 10.68% | 1,945 / 11,358 / 3,234 |
| Reference chooser, incumbent and ruler | 21.28% / 22.28% | 10.16% / 10.66% | 1,970 / 11,333 / 3,246 |
| Reference chooser, all seven arms | 21.35% / 22.36% | 10.16% / 10.65% | 1,978 / 11,325 / 3,246 |

Run inference with the training Python from the runbook and OpenCV on `PYTHONPATH`. Run the other phases with the scoring Python and prepared atlas. Use an empty private output directory for a new inference run.

```powershell
& $python -B -m benchmark.wall_reader_grid_candidates infer --data $data --out runs/wall-reader-grid-candidates
& $scorePython -B -m benchmark.wall_reader_grid_candidates source --data $data --out runs/wall-reader-grid-candidates
& $scorePython -B -m benchmark.wall_reader_grid_candidates score --data $data --out runs/wall-reader-grid-candidates
```

**Disposition.** Keep the reader experimental. The completed bank offers little end-to-end headroom for a chooser under the current alignment and placement policy. The next useful comparison fixes the photographed grid and its fallback ID for a known displaced chart and swaps only its relative origin against the same selected anchor. A reference-only origin establishes whether the assembler can use those cells at the right offset. Follow it with the cheapest source-only junction or return-face check if the reference origin yields photo-backed gains.

## Reference-only relative-origin replay

**Cross Gable 02 is a registration control.** The incumbent exported zero blocks. The atlas bypass exported only the two cells from `mask-5`, so there was no neighboring chart against which to correct its offset. Shifting the entire exported chart by local XYZ (+6, +9, +3) changed its local pack coordinates. The scorer moved its registration translation by (−6, −9, −3) and produced the same registered coordinates and scores. The same manipulation preserved scores on the other two singleton exports. None of those three controls tests relative placement.

**Use the other cases with independent anchors.** Screen the same 15 views that supplied the 24 atlas-bypass targets. Require a selected chart outside the target walls with an exported projected face that matches its own first-hit owner and registered coordinate. Six views across five families passed, covering nine target cells in nine chart trials. The other nine views lacked such an anchor. In each trial the control is the saved atlas bypass and only one target chart is tested, so the nine results are separate interventions. Replay the selected group's writer unchanged first and require identical decoded coordinates, IDs and assignment. Then supply the reference-derived origin for the candidate chart in the same local frame, keeping its signed axes, homography, UV cells, export veto and original fallback material. The ordinary material pass still runs for the incumbent charts. The diagnostic inserts the prescribed origin into the selected group after join and component selection. It therefore tests placement with known attachment, including the downstream writer, and cannot show that the ordinary join logic would accept an equivalent source-only offset. Compare whole-build scoring and attribution at the control's fixed registration. [Runner](../../wall_reader_origin_replay.py) · [Receipts](origin-replay.json)

**Result.** All nine independently attached cells reached their own photographed positions, with zero extras, zero lost neighbors and zero new exact IDs with fallback materials frozen. Each trial gained one position. Recessed Loggia 00 went from 79 to 80 correct, with zero extras. Its one tested chart moved from unselected to a local origin of (10, 0, 0) relative to the selected anchor at (0, 0, 0). These are small, reference-assisted comparisons on known problem cases and do not estimate a deployable improvement.

**Recommendation.** Keep the production assembler and reader policy. On the experimental path, add a typed attachment proposal with a chart ID, anchor ID, signed integer offset, evidence references, and an abstain result. Preserve the current selected group as a comparison option. Test a source-only rule that uses a visible return or shared junction to propose a signed offset. Start with these six anchor-supported views and score transfer on fresh family-separated views before broadening the policy. Require coordinates to match their own photographed faces, and track lost neighbors and unsupported extras. Cases without a usable anchor need additional independently placed geometry or an unresolved result. The offset interface alone cannot supply that evidence.

```powershell
& $scorePython -B -m benchmark.wall_reader_origin_replay $data runs/wall-reader-atlas-bypass runs/wall-reader-origin
```

## Screenshot-only shared-junction trial

Run the depth-independent perpendicular edge matcher on the **48 frozen development-validation views** and ungated epoch-20 offers before empirical atlas admission. Use the ordinary epoch-20 selected build as the control. The experiment uses the same source-only chart packet, selected local axes, native screenshot, and wall masks. It writes its decisions before scoring. The typed attachment proposal carries chart and anchor IDs, the signed integer shift, projected edge samples, and error in pixels. The gate requires a perpendicular selected wall, corresponding unit-grid edge endpoints within the ordinary 2.5 px cap and relative tolerance, and a source-image edge. At least six of nine samples along the interior segment must be near the Canny edge and both masks, with a minimum projected edge length of seven pixels. A unique proposed origin may append cells only if every proposed cell is unoccupied. A synthetic two-wall control recovered the expected signed offset (+1, 0, 0) and abstained with the supporting image edge removed. [Runner](../../wall_reader_junction_attachment.py) · [Per-view decisions and score receipt](junction-attachment.json)

**Result.** The frozen reader offered 489 unselected donor charts. Of these, 401 had a selected wall anchor available in 40 views. The rule stopped at orientation for 42, found no perpendicular anchor for 138, found no aligned grid edge for 220, and rejected the one alignment that reached the photograph check. It accepted zero. Both arms scored **21.01% / 21.99%** strict / facade placement and **10.19% / 10.68%** strict / facade placement-plus-ID, with **1,941 correct / 11,362 missed / 3,234 extra** positions. The 48 views were previously reviewed validation examples. This rule produced no candidate to take into a fresh-family transfer comparison.

**Why this missed the earlier recoveries.** The six anchored views from the reference-origin replay contained nine independently recoverable cells. Against the reference-verified anchor in each view, six donors share the anchor's signed normal but lie one or two blocks away along that normal. A perpendicular-junction rule has no applicable anchor for those six. A same-plane shortcut would force the wrong depth. On the three perpendicular targets, the visible grid edges did not align within the ordinary tolerance. This audit uses reference-derived offsets for explanation after the source-only run.

**Disposition.** Keep the typed proposal and abstention trace as experiment infrastructure. Retire this match-only shared-edge rule for this cohort and retain the existing production behavior. A source-supported recess or return can potentially establish the signed depth between parallel surfaces. Test that cue on the six offset examples and controls with same-plane, opposite-sign and unsupported offsets before adding a general offset selector. For the three perpendicular cases, test whether current chart corners miss a real photographed junction before changing pixel tolerance. A family-separated transfer comparison requires fresh source packets and frozen epoch-20 offers with compatible inference settings.

```powershell
& $scorePython -B -m benchmark.wall_reader_junction_attachment $data runs/wall-reader-junction-attachment
```
