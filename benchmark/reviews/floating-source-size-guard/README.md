# Checking the size of a proposed wall owner

**Portico development and the transfer replay are complete.** On afternoon Portico 075, 18 of 40 proposed unit cells contained at least three smaller, independently recognizable whole sprites. Falling back to the original compass choice on that ambiguity restored 178 photographed faces and 91 photographed material matches. Compared with the ordinary build, even the repaired challenger lost 153 photographed faces and 68 photographed material matches. Across 92 captures of 23 other physical layouts, no source refit qualified for an ownership decision.

**Promotion.** Keep `experiment/floating-source-size-guard` experimental. Expanded Split-Border on `main` remains the default. The rule changed one development image across 300 Front 100 captures. The other 16 eligible ownership switches retained their previous components. The 23 different physical layouts measured below supplied no ownership switches.

**Challenger changes.** The optional `compass-area-owner-size` arm adds one decision to the frozen repeated-grid, original-compass and area-ownership challenger. The earlier area and orientation arms remain available. The rule was frozen at `437d390` using only Portico 075 afternoon, before transfer scoring.

## Source decision

When the area check proposes switching components, evaluate each changed incumbent member of the proposed component. Sample up to 40 evenly spaced cells in sorted export UV order, including weak and fallback matches. Warp the full quadrilateral and each of its four projective quarters from the same native RGB. Use the existing Java 26.3 whole-sprite validator, including its texture-half checks. Out-of-frame cells contribute no votes. A failed match scores zero.

Accept ownership when at least four cells were tested, at least one third of tested full cells verified with a minimum of four, and the mean full-cell correlation exceeds the four-quarter mean by at least 0.10. At three or more quarter matches a cell supplies evidence of a finer grid. If this occurs in at least a quarter of tested cells with a minimum of three cells, keep the orientation-only component. The test uses no recorded projections, camera poses, world coordinates, material labels or reference sizes. The median warm check on 17 actual proposals took 0.049 seconds on this PC, ranging from 0.026 to 0.176 seconds. [Implementation](../../floating_owner_size_guard.py) · [Per-case timing](timings.json)

## Portico 075, afternoon

The area rule favored mask-0 because 141,729 source pixels covered by verified cells exceeded the competing component's entire 98,338-pixel footprint. The proposed cell passed the full atlas check at 27 of 40 samples. Its full and quarter mean scores were 0.505 and 0.368. The full-cell score alone would retain it. The three-or-more-quarters test triggered at 18 of 40 samples and kept mask-1. Recorded face corners independently show mask-0's median cell covered 3.99 faces by area, versus 0.69 on mask-1.

| Export | Correct / missed / extra | Placement F1, strict / facade | Position + material F1, strict / facade | Unique photographed face / exact ID matches |
|---|---:|---:|---:|---:|
| Ordinary Expanded Split-Border | 968 / 4,005 / 555 | 29.803% / 31.121% | 11.330% / 11.856% | 331 / 159 |
| Repeated grid with original compass | 507 / 4,466 / 247 | 17.706% / 18.603% | 4.330% / 4.559% | 178 / 91 |
| Repeated grid with compass and area | 256 / 4,717 / 23 | 9.749% / 10.310% | 0% / 0% | 0 / 0 |
| Area plus source-size safeguard | 507 / 4,466 / 247 | 17.706% / 18.603% | 4.330% / 4.559% | 178 / 91 |

Against the area rule, the safeguard gained 252 registered correct positions, lost one, added 225 extras and removed one. None of the 252 newly credited coordinates had pixels from the world block credited at that coordinate. The independent face measure requires the dominant first-hit face to cover at least half the source cell and its projected quadrilateral to overlap the cell at IoU ≥ 0.50. It recovered all 178 independent matches, 91 with the correct ID. Against ordinary, the safeguard lost all 331 ordinary photographed faces and gained 178 different ones. Their 509-face union describes potential source coverage across two exports. Combining their positions in a consistent build remains untested. [Full versus guard attribution](portico-size-provenance.json) · [Ordinary versus guard attribution](portico-original-size-provenance.json)

## Independent scale checks

On the 17 historical Front 100 captures where area ownership requested a component switch, 15 accepted owners had a median native area between 0.75 and 1.33 times a recorded face. The rejected Portico owner covered 3.99 times a face. Morning Gatehouse 037 exposed the inverse failure. The test accepted its owner, whose median cell covered 0.248 times a face. Both its orientation-only and area-owner builds had zero photographed full-face matches. Comparing an already undersized cell to still smaller quarters cannot identify its missing 2×2 grouping. [Noon checks](size-decisions-noon.json) · [Morning checks](size-decisions-morning.json) · [Afternoon checks](size-decisions-afternoon.json) · [Gatehouse source attribution](gatehouse037-undersize-provenance.json)

To measure how the predicate behaves away from a component switch, a separate diagnostic presented it with **every ordinary source chart** and froze its predictions before loading first-hit data. Across the primary 23 captures, none of the 117 charts had a median native cell covering at least twice a face. Among the 96 charts within 0.75–1.33 times a face, 48 passed and 48 abstained. Passing charts contained 777 of 2,207 distinct photographed face matches, with 1,430 found only in abstaining charts. On the other 69 camera/palette views, 153 of 311 near-unit charts passed, 158 abstained and none of 356 charts reached twice a face. Passing charts on these views contained 2,940 of 7,534 distinct photographed face matches. Counts deduplicate faces within each input view. The predicate would discard substantial intact geometry if applied as a general chart filter. This diagnostic changed zero exports. [Primary chart-level receipts](isolated-23-chart-probe.json) · [Paired chart-level receipts](isolated-69-chart-probe.json.gz)

## Replay

Use the shared prepared Java 26.3 atlas and pinned Python/OpenCV runtime in [the fixture guide](../../FLOATING_SHARED_DATASETS.md). The transfer launcher takes an ordinary manifest and per-case source handoffs, fits parent cells, fits split children, retries prior abstentions with repeated centers, and regenerates all three assembly arms. When the producer abstains, its chart packet and final build are carried forward.

```powershell
& $python -B -m benchmark.floating_size_transfer --baseline $newBaseline --out "$sizeRoot/new-layouts" --workers 4
& $python -B -m benchmark.floating_size_transfer --baseline $pairedBaseline --out "$sizeRoot/paired-views" --workers 5
& $python -B -m benchmark.front100_harmonic_assembly --fixtures "$lightBaseline/fixtures.json" --baseline $lightBaseline --fitted $repeated --out "$sizeRoot/controls/$light" --arms compass-area-owner-size --workers 4
& $python -B -m benchmark.floating_size_scores --lighting-root $lightingRoot --new-baseline $newBaseline --paired-baseline $pairedBaseline --noon-baseline $noonBaseline --noon-fitted $noonRepeated --size-root $sizeRoot --out "$sizeRoot/scores.json"
& $python -B -m benchmark.floating_size_probe --baseline $newBaseline --out "$sizeRoot/predicate-audit" --native-audit $lightingNativeAudit
```

The score report verifies each stored score against its source, reference and exported ZIP fingerprints and verifies equivalence using chart, orientation, assembly and aligned-placement hashes. The separate native attribution replay used `benchmark.front100_grid_match_provenance` at `20e3596` and verified its reconstructed source cells against the decoded packs.

**Next planned test.** Check 2×2 neighboring cells together on an undersized proposal such as morning Gatehouse 037 and measure whether the resulting alternative gains a photographed face. Measure any two-sided safeguard on different buildings with actual component switches before promotion.

## Floating branch scorecard

Integration revision `e5d37d6` retains the ordinary Expanded Split-Border predictor. On the first transfer panel, each of the 23 physical layouts contributed one full-cube view, and 14 belonged to families absent from Front 100. Three charts met the initial density and confidence gate, on Cloister 3, Steppedhall 1 and Arcade 1. No proposed grid passed the frozen source acceptance test. Exports on all 23 views reproduced ordinary chart, orientation, assembly and aligned-placement fingerprints across all three challengers. The four rows for this panel coincide at 1,491 correct, 3,905 missed and 1,156 extra, with strict/facade placement F1 of 37.076% / 38.329% and position-plus-material F1 of 14.547% / 15.181%.

The remaining 69 accepted views change camera or palette on the same layouts. One of 356 source wall charts met the density and confidence gate, on Sawtooth 1 cool low-left. Its best scale proposal scored zero. All 69 end exports for all three challengers reproduced ordinary fingerprints. Ordinary, orientation, area and guarded area each scored 5,093 correct, 11,999 missed and 3,081 extra, with strict/facade placement F1 of 40.315% / 43.262% and position-plus-material F1 of 15.056% / 16.459%. The primary and paired panels each changed zero correct positions and zero extras.

The following historical controls use 100 matched Front 100 layouts in each light. Baseline and two earlier arm scores are carried forward from verified saved receipts. The safeguarded arm was reassembled or carried through from the unchanged producer per case. [Per-frame input, source, arm and paired-change records](scores.json.gz)

| Light | Arm | Correct / missed / extra | Strict / facade placement F1 | Strict / facade position + material F1 | Δ correct / extra vs ordinary |
|---|---|---:|---:|---:|---:|
| Noon | Ordinary | 25,960 / 115,612 / 52,734 | 23.571% / 24.664% | 4.671% / 4.893% | — |
| Noon | Orientation | 25,851 / 115,721 / 24,098 | 26.995% / 28.453% | 6.810% / 7.184% | −109 / −28,636 |
| Noon | Area and safeguarded area, identical | 25,778 / 115,794 / 22,727 | 27.124% / 28.601% | 6.879% / 7.261% | −182 / −30,007 |
| Morning | Ordinary | 27,941 / 113,631 / 69,680 | 23.363% / 24.354% | 4.542% / 4.738% | — |
| Morning | Orientation | 27,661 / 113,911 / 35,072 | 27.078% / 28.443% | 5.844% / 6.143% | −280 / −34,608 |
| Morning | Area and safeguarded area, identical | 27,579 / 113,993 / 32,349 | 27.374% / 28.774% | 5.968% / 6.278% | −362 / −37,331 |
| Afternoon | Ordinary | 29,200 / 112,372 / 64,942 | 24.776% / 25.844% | 4.819% / 5.031% | — |
| Afternoon | Orientation | 28,679 / 112,893 / 30,294 | 28.601% / 30.068% | 6.390% / 6.723% | −521 / −34,648 |
| Afternoon | Area | 28,336 / 113,236 / 28,793 | 28.521% / 30.000% | 6.398% / 6.734% | −864 / −36,149 |
| Afternoon | Safeguarded area | 28,587 / 112,985 / 29,017 | 28.705% / 30.189% | 6.507% / 6.848% | −613 / −35,925 |
