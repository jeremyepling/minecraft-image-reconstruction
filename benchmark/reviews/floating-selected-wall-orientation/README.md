# Use a selected wall to finish the compass reference

**Promotion.** Use a selected wall with established local axes when the original orientation reference is absent. Eligible walls are ranked by the number of verified cells. The pass records the resulting camera normal and signed local normal, with the selected chart ID in `orientation_anchor`. Placement and materials have already been exported when the hint is recorded.

Three Cloister views exported a visible wall group with no orientation hint because the orientation routine's original largest chart did not qualify. A learned candidate-grid chooser recovered those registrations after changing an unselected chart. The simpler control reproduced every gain using the current packs and a selected wall's existing normal. All 339 now-registered correct coordinates had majority source pixels and a projected whole-face IoU of at least 0.50. It recovered 325 exact position-plus-ID matches.

All 392 saved guard cases were considered. On unchanged cases the ordinary hint is retained. On the three changed cases, ordinary screenshot builds with pinned source fields reproduced the unchanged packs, selected hints and scores. The portable review output also verified each pack. [Full saved replay and ordinary build receipts](verification.json.gz)

## Floating branch scorecard

The strict counts below describe registration of identical visible blocks. Neither pass moves, adds, deletes, or reassigns a block. The prior production baseline is `1ee192c`.

| Matched views | Arm | Placement strict / facade F1 | Position + material strict / facade F1 | Correct / missed / extra |
| --- | --- | ---: | ---: | ---: |
| All 392 | Baseline | 38.14% / 40.14% | 28.41% / 29.94% | 121,504 / 325,700 / 68,471 |
| All 392 | Selected-wall fallback | 38.24% / 40.25% | 28.52% / 30.05% | 121,843 / 325,361 / 68,132 |
| Front 100 noon | Both | 41.16% / 43.33% | 36.31% / 38.23% | 40,763 / 100,809 / 15,719 |
