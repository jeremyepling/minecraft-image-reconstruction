# Reviewing a reconstruction round

Start with the question Jeremy asked about the build. A score update can come straight from a scored release. A question about two missing blocks calls for tracing those two positions through the ordinary build.

A request to run or inspect one image uses the [single-run review workflow](MOBILE_REVIEW.md#review-one-run). A request for one experiment turn uses the comparison workflow below and stops after one matched candidate comparison, including scoring and delivery.

## Default Floating experiment loop

When Jeremy asks to run or continue experiments, start a 30-minute window at the beginning of the round unless he sets a different scope or stop condition. The coordinator shares that deadline with workers. After each completed comparison, check the evidence, record the outcome, and start the next useful test while time remains. Run independent tests in parallel when their inputs are ready. Pause the loop if a consequential decision requires Jeremy's input and give him the evidence needed to answer.

At 30 minutes, finish scoring, checking and recording any experiment already under way. If between experiments, close the round at that point. Report the results and candidate dispositions before starting another. An explicit stop or request to defer overrides the loop immediately. Questions about existing results and requests to change the process use their own scope.

Keep a results link for every experiment as it finishes. In the closing report, give each comparison its own link, measured outcome and disposition, including null results, regressions and superseded candidates. Use the mobile scorecard when available and link the saved report or receipt otherwise. For anything carried forward, say what changed, which later challenger received it, and whether that combination was tested. For a baseline promotion, name the method, branch and landed revision. When the baseline is retained, name it explicitly.

## Review the experiment log

Before selecting the next experiment, check [the reconstruction adjustment log](../MODEL_CHANGELOG.md) and the [current Floating baseline](FLOATING_BRANCH.md). Look for prior tests of the same handoff and evidence that would justify reopening a retired approach. Read the linked receipts only as needed. At the end of the round, record material gains, regressions and informative nulls in a dated log entry with the baseline and candidate, cohort, changed handoff, measured effect, disposition, and next discriminating test. Link the detailed report or code revision. Keep reference-assisted effects distinct from measured source-only improvements.

At round boundaries, lift repeatable checks and decision rules into the relevant skill. Leave case-specific measurements and unresolved hypotheses in the log and report. Update an agent's instructions when its responsibilities or handoffs change. A new agent is useful when it has a distinct assignment that the existing roles cannot cover.

## When a perfect-answer test earns its cost

Label each score with its dataset version, split and tested frame count. For production results lead with the fixed 104 trend and show Visible Builds v3 (144 new views) and Decorative Builds v1 (40 views) alongside it. For Floating results use the named Floating cohorts. For each cohort give coverage, strict and facade placement F1, and strict and facade position-plus-ID F1. Identify development and held-out results separately. Mark an unmeasured cohort explicitly and date or identify the revision of any carried-forward score. Compare candidates on identical images within each cohort. Report paired lighting changes separately when measured. Report camera failures as their own outcome alongside overall placement. Give failed views and the visible misses on them, placement F1 on camera-supported views, and supported views that exported zero blocks. Preserve the per-image camera reason and atlas fallback reason. Keep every camera failure in the overall denominator.

For an expensive model, a low-scoring handoff, or a feedback rule, run a small paired diagnostic first. Choose the test that answers the decision Jeremy needs to make.

| Question | Test |
| --- | --- |
| Does the correct option exist among the proposals? | Keep the existing output as one option. Let a reference-only chooser select the best available alternative by the final placement or position-and-ID score. Report the gain, the remaining misses and the options considered. This is a ceiling only within that choice set. |
| Would correcting an earlier measurement actually help? | Replace just that stage's output with its visible reference answer. Rerun the ordinary downstream consumers and decode the build. Record both the change at the handoff and the change in final geometry, material, and overall F1. The output may improve, tie, or regress. |
| Is there an interaction? | If a correct answer is ignored or hurts, compare the adjacent handoffs alone and together. For example, give the counter a true chart with measured counts, then supply true counts on that same chart. Check which fields the placer actually reads. |
| Can the source image deliver the gain? | Fit the source-only challenger using development views; freeze it, then compare it on other buildings. Only this last step supports changing the production default. |

Before calling an input perfect, verify its handoff: compare decoded mask ownership at each native pixel center, reproject integer world corners with the recorded camera and state the tolerance, or decode the pack and compare integer cell sets. Report the actual scope. A correct camera used only for reading textures leaves placement untouched. For a removal decision, bypass a single active sub-stage, check it actually changed the intermediate output, and run the remaining stages through export.

Use frame-identical controls and the same visible-only scoring and alignment. State the number of views, exact interventions, and any gap between the replay baseline and published packs. A ground-truth mask carries pixel grouping and coverage together; do not attribute a bundled result to a single cue. One-plane-at-a-time gains do not add up to a whole-build ceiling. For a small deterministic bug with a direct reproduction, the focused regression test is usually quicker. [Measured stage handoffs and source-only follow-ups](reviews/pipeline-impact-01/README.md)

## Round handoff

Open with the reason the round ended or paused. Use **Round ended at the 30-minute limit** for the timer and state that Jeremy has no action when the timer is the only reason. For a completed request, an explicit stop or a technical blocker, name that reason. Say what Jeremy needs to do, or say that no action is needed.

Use **Your decision needed** when a choice actually blocks the next test. Ask the exact question in plain language, give the recommended answer and say what each option changes. Link directly to the relevant image, surface, scorecard row or other evidence. Include enough context to answer from chat when no review link is available.

Always give the **Next planned test**. Name the change the agent intends to try, its comparator and views, and the result that would determine the next step. Say whether the test is planned, underway or awaiting Jeremy. When a choice blocks it, say what the agent would do for each answer. A timer ending a round leaves the next test planned.

State **Promotion** and **Challenger changes** explicitly, including when there were none. Name the default and its branch and revision. For an actual promotion, name the promoted method and explain why it earned the change. For an added or retained challenger, give its name, branch or revision, the changes it carries and whether the combined method was tested. Say what actually landed. Use the same handoff above the scores in chat, Markdown and mobile. Pass it through `--carry-forward`.

## Floating branch scorecard

Use **Baseline — method and cohort** for the measured comparator. Use **Challenger — method** for a named alternative added or retained for future rounds, or for an alternative promoted after that comparison. Use **Experiment — method** for other trials. Add numbering within a role when it aids navigation. Give each row a disposition such as current baseline, promoted to baseline, added or retained as challenger, retired, superseded, or reference only. If the comparator was replaced, keep its measured row and identify the new default in the handoff.

Give tested and available view counts, strict and facade placement F1, strict and facade position-plus-ID F1, and correct, missed and extra blocks. Label carried-forward results with their measured revision. Show correct positions gained and lost, extras added and removed, and any view that dominates the trade-off. Keep sparse connected atlas and other older controls in diagnostics when they answer a specific question. Include production trend scores only when Jeremy requests them.

Default to Expanded Split-Border on the 100 full-block noon views of Floating Front 100, or freeze a named subset for a focused comparison. Put those results in the main table. Use matched morning and afternoon views when testing lighting. Run the decorated noon views with `-Cohort front-decorative` when requested and report them in their own table. Otherwise mark **Decorated noon — unmeasured**. Use the pinned cohort and revision when reproducing historical scores. [Launcher and cohorts](FLOATING_SHARED_DATASETS.md)

Show a stage-by-stage comparison using the actual run's metrics. Include source framing or usable local orientation, Surface Finder and depth separation, Block Counter grids and counts, relative joins and placement, material matching, and decoded export as applicable. Use columns for stage, measure and denominator, Baseline, numbered candidates, and what failed or was lost at that handoff. Use consistent denominators when tracking attrition on the same views or visible targets. Give distinct measures and denominators when stages score different things. Mark a stage as unmeasured when its output or reference was unavailable. Show unresolved orientations and empty exports separately and keep their effects in the final denominator. Link an example where the stage evidence explains the placement delta.

For supported saved Floating comparisons, generate the stage table and component-loss queue with `python -m benchmark.floating_stage_report`. Use its Markdown and JSON output as the first pass before reading full case artifacts. The [Floating pipeline map and replay command](FLOATING_PIPELINE.md#generate-the-loss-report) describe the input formats and optional handoffs.

Put **Perfect from this stage** beside the measured handoff table when a checksum-matched diagnostic is available. Give each reference intervention its final F1 and percentage-point change against the same source-only arm and frame IDs. Explain what remains estimated beyond that handoff. Show coverage on every row and group stages that share an exact comparison set in the interactive chart. Label reference-assisted rows as reference-only Experiments. Record the input, output, downstream revision and per-view scores once and reuse them while those dependencies match. Regenerate the affected diagnostic after changing its intervention or consumer path. An accurate writer check measures serialization. Mark independent joins or component selection unmeasured when those inputs have no verified replay. [Perfect Stage archive and viewer](reviews/floating-perfect-stage-01/README.md)

For Floating experiment reports with visual evidence, publish a phone-friendly **Scores** link and an **Image review** link for the same run in the shared Vercel project. Start the review queue from the automatic comparison. Ask for feedback on a small number of remaining questions, with an aligned visible-reference view and a first-pass hypothesis. See the [mobile review workflow](MOBILE_REVIEW.md).

## From a reported error to a test

| Question | Evidence to bring back |
| --- | --- |
| Where did this block go? | Identify the source image, surface and concrete position. Follow the visible mask, axis, count and grid origin into the depth proposal, first visible face, final edits and decoded export. Name the first stage that lost the evidence. A detected wall can still lose a cell to an erroneous block in front of it. |
| Do those plank, concrete or roof errors have the same cause? | Trace which surface supplied each misplaced coordinate. Compare texture changes, repeats, adjoining faces and the visible rim. A cube projected over planks can originate on a different surface. Protect real platforms, detached pieces and openings when testing a foreground rule. |
| Is the block misplaced or made of the wrong material? | In the pipeline viewer select **Placement + material**. Amber locates the right cube with a wrong ID. Open **Inspect exported IDs and substitutions** to see the named blocks, source-to-export substitutions and scores for that structure. Report pooled exact-ID accuracy on correctly placed blocks and overall F1 on the decoded build. Compare the 104 fixed views and the separate 28 independent controls. |
| Would a decision model help? | First let a **perfect chooser** use reference answers to pick the best of the proposed options. Count distinct required positions it could recover, extras it could remove, and already-correct blocks the options might disturb. If there is headroom, test a simple source-image rule and a local learned chooser on held-out buildings. If the correct option is missing, improve proposal generation first. |
| Does an intermediate gain improve the build? | Join the new face or grid matches to the actual exported coordinates under the same whole-build translation. In the atlas audit, 303 of 304 additional face matches already belonged to correctly placed blocks. They may still constrain a neighbor’s depth. For an outline-only win, measure correct pixels, spill onto neighbors and openings, count changes and placement regressions. |
| What should get us closer to 95%? | Group **required** misses and extras by failure stage and layout. Name the largest actionable group and a counterexample that could disprove the fix. The viewer shows how much of the gap could close if selected images or entire layouts were perfect. Label that ceiling separately from any measured improvement. |

[Examples and per-view evidence from the pipeline review](reviews/pipeline-consistency-01/README.md)

## First pass before asking for annotations

For each candidate, put the source crop, both projected grids, and visible reference boundaries in the same pixel coordinates. Check the projection against native image ownership or reprojected visible corners. Compare coverage, alignment, scale and suspicious warp independently. When the measurements agree, record the preferred stage output and the evidence yourself. Keep a relative preference distinct from a complete or correct grid.

If the preferred grid yields a worse build, trace the affected coordinates into the exported pack. Check whether different charts were selected, a shared edge broke, the grid changed its depth, or the whole-build alignment moved. Report gained and lost positions as well as the net difference. Replaying the changed grid with its measured neighbor can isolate a corner compatibility problem. Use a reference-only replay at the exact handoff when that answers what improvement is possible. Use source-only tests for behavior changes.

Use an existing focused regression or add a small deterministic case when the check catches a specific failure. Run the ordinary export on the affected view and a relevant control. Use existing CI for portable checks. If a fixture exists only in the saved local archives, keep its paired checksum and replay receipt alongside the portable test and report CI separately.

For questions that remain, put the smallest useful prompt beside your own assessment in the viewer and phone PNG. Ask about ambiguous visible evidence or a preference that would change the result. Keep pending and resolved IDs in the report, check them before each new review, and close items answered by replay or by Jeremy.

## Produce the result

When launching or reassigning a worker, tell Jeremy its task, model and reasoning effort in chat.

1. **Freeze the comparison.** Use identical frame IDs, source hashes, visible targets and scoring rules. Report the fixed 104 whole-structure views and the other 100 controls separately for production comparisons. Use the historical 112 only for comparison with older work. Training uses the documented Visible Builds v2 split and its full-structure framing checks. Keep the visible-only scope and a single whole-build translation throughout.
2. **Parallelize independent work.** Fan out the baseline, independent hypotheses, per-image replays and regression checks as their inputs become available. Reuse a verified baseline and immutable model fields when their inputs, settings and code match. Give each writer its own outputs. When geometry or counting changes, rerun that stage and its consumers. Run the ordinary single-image command on affected cases and a relevant control. For an ordering or sharing change, compare the affected exits, matcher modes or fallbacks. Read the current manifest for artifact paths.
3. **Lead with the measured placement result.** Give previous and candidate strict and facade-priority F1, percentage-point change, and correct / missed / extra blocks. Name the cohort, branch and revision, and say what was newly built, replayed or carried forward. Report gains and losses on individual coordinates when available. Net totals alone can hide a swap. Distinguish an optional-mode repair from a change to the geometry default.
4. **Show where the difference is.** For a reported source image, link directly to its affected stage. For a weakest-structures review, show the ten lowest layouts by their weakest fixed view, preserve the full source image, and let the reader follow outlines, counted grids, face corners, projected export and required misses. Label the camera and grid mode. Update the viewer’s release chain and revision when the displayed default changes. Document what improved, what regressed or tied, and which method actually landed.

Generate a score report from a release containing paired `cases.json` and `summary.json` files. The example below compares the Workshop release with its embedded baseline. For two compatible releases, pass the earlier directory with `--baseline`.

```powershell
python -m benchmark.round_report benchmark/reviews/workshop-foreground-01
```

Use `python -m benchmark.current_placement_viewer` to regenerate the published review from its configured scored releases. To inspect a compatible placement challenger against the same upstream evidence before promotion, render a private page in a new directory. Repeat `--release` in order for a chain of changes. The fixed-view regrade uses parallel workers. Use `--workers N` to adjust concurrency for the machine.

```powershell
python -m benchmark.current_placement_viewer --out runs/my-preview --release PATH_TO_SCORED_RELEASE --revision CANDIDATE_REVISION
```

Refresh the published viewer when a displayed result or stage changes. An explanation of a previously scored run can link the existing view. Use the [stage-specific runners](OFFLINE_GEOMETRY.md#stage-specific-comparisons-and-review-sheets) when the question concerns a surface, texture, camera or count.

After grading a material release, run `python -m benchmark.material_review --workers 6` to regenerate the material overlays, clickable block IDs and per-structure scores. The ordinary viewer loads them on its **Placement + material** stage and checks the geometry pack hash for the selected image. Candidate geometry previews have their own scores and stage assets. [Material scoring and replay](reviews/typed-structures-01/README.md)

## What uses tokens

```mermaid
flowchart TD
    A["Codex · choose the hypothesis and control"] --> B["Local scripts · prepare frozen inputs"]
    B --> C["Local models and geometry code · reconstruct each source image"]
    B --> D["Local scripts · load or replay the verified baseline"]
    C --> E["Local scripts · decode, score and compare exports"]
    D --> E
    E --> F["Local scripts · render scores and source-image overlays"]
    F --> G["Codex · inspect failures, explain the decision and choose the next test"]
```

The ordinary reconstruction, scoring and rendering commands make zero language-model calls. Local vision inference consumes compute on this PC. Codex uses tokens for its own instructions, reasoning, tool inputs and outputs, and any images it inspects. Keep full results on disk and bring the relevant rows and overlays into the conversation. Measure wall time in a dedicated timing run when requested.

### Floating feedback rounds

Publish an annotatable comparison with each experiment report. Keep the full source image above matched crops, mark the changed wall, show both grids and let the reviewer choose either, neither, or only part. Save a comment per case and experiment and export the annotations as JSON. Include both a successful case and a transfer failure when available. Label any reference-assisted view and give the corresponding whole-export scores. Report the most promising next experiment alongside a table of measured reference controls, with the cohort, baseline and exact handoff for each. Distinguish a perfect chooser among existing options from an exact reference input and from a deployable source-only gain.

For grid reviews, keep the user's A/B preference distinct from absolute quality. Present cyan candidate lines and gold visible reference lines on registered crops. Include a gold-only view and a reasoned first-pass proposal. Collect independent coverage, alignment, and block-size ratings and notes for each candidate, plus a separate approve, adjust, or reject response to the proposed change. Leave missing ratings unknown, including when importing older comparative votes.

After the user submits a grid review and authorizes iteration, implement the supported first-pass hypotheses and run matched experiments before asking for another decision. Bring the reviewer a second-round comparison of the actual changed grids, a gold-only visible reference, and decoded whole-build outcomes. A blank dropdown stays unknown. A comment or general authorization to experiment can guide a test without becoming a recorded vote for a candidate.
