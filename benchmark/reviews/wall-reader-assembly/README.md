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
