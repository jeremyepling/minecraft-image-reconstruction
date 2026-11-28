# morning

Every arm reuses the source packet and the ordinary horizontal charts for its grid input. Strict and facade scores use one geometry-selected translation. Counts are pooled across frames.

## ordinary-grid

100 views and 135,897 visible wall faces. Ordinary orientation accepted 337 of 365 supplied nonempty wall charts.

| Arm | Placed / missed / extra | Strict / facade placement F1 | Exact IDs | Strict / facade XYZ + ID F1 | Native faces / IDs |
| --- | --- | --- | ---: | --- | --- |
| ordinary | 27,941 / 113,631 / 69,680 | 23.36% / 24.35% | 5,432 | 4.54% / 4.74% | 13,925 / 4,692 |
| hint-only | 27,941 / 113,631 / 69,680 | 23.36% / 24.35% | 5,432 | 4.54% / 4.74% | 13,925 / 4,692 |
| lenient | 27,948 / 113,624 / 69,680 | 23.37% / 24.36% | 5,435 | 4.54% / 4.74% | 13,929 / 4,695 |
| seam | 27,948 / 113,624 / 69,680 | 23.37% / 24.36% | 5,435 | 4.54% / 4.74% | 13,929 / 4,695 |
| bypass | 28,004 / 113,568 / 69,680 | 23.41% / 24.40% | 5,435 | 4.54% / 4.74% | 13,929 / 4,695 |
| winding | 27,997 / 113,575 / 69,680 | 23.40% / 24.40% | 5,432 | 4.54% / 4.74% | 13,925 / 4,692 |
| winding-hint | 27,997 / 113,575 / 69,680 | 23.40% / 24.40% | 5,432 | 4.54% / 4.74% | 13,925 / 4,692 |
| winding-fallback | 27,997 / 113,575 / 69,680 | 23.40% / 24.40% | 5,432 | 4.54% / 4.74% | 13,925 / 4,692 |
| Perfect strict choice | 28,004 / 113,568 / 69,680 | 23.41% / 24.40% | 5,435 | 4.54% / 4.74% | – |
| Perfect ID choice | 27,948 / 113,624 / 69,680 | 23.37% / 24.36% | 5,435 | 4.54% / 4.74% | – |

| Arm | Rescued / remaining rejected | Joined / selected / contributed | Written by rescued charts | Local packs changed | Previously unresolved now registered | Correct gained / lost | Registered extras added / removed | Unresolved extra charge change |
| --- | --- | --- | ---: | ---: | ---: | --- | --- | ---: |
| ordinary | 0 / 28 | 0 / 0 / 0 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | +0 |
| hint-only | 0 / 28 | 0 / 0 / 0 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | +0 |
| lenient | 5 / 23 | 1 / 1 / 1 | 7 | 1 | 0 | 7 / 0 | 0 / 0 | +0 |
| seam | 1 / 27 | 1 / 1 / 1 | 7 | 1 | 0 | 7 / 0 | 0 / 0 | +0 |
| bypass | 28 / 0 | 2 / 2 / 2 | 63 | 2 | 0 | 63 / 0 | 0 / 0 | +0 |
| winding | 14 / 14 | 1 / 1 / 1 | 56 | 1 | 0 | 56 / 0 | 0 / 0 | +0 |
| winding-hint | 14 / 14 | 1 / 1 / 1 | 56 | 1 | 0 | 56 / 0 | 0 / 0 | +0 |
| winding-fallback | 1 / 27 | 0 / 1 / 1 | 56 | 1 | 0 | 56 / 0 | 0 / 0 | +0 |

A selected chart contributes only when the writer credits it with at least one visible cell. For an unresolved nonempty pack the scorer charges its full size as extras. Resolving it removes that charge before counting any newly registered extras. Perfect choice uses reference scores to choose one of the eight complete packs for each image. Each objective maximizes its own pooled strict F1.

## appearance-grid

100 views and 135,897 visible wall faces. Ordinary orientation accepted 359 of 387 supplied nonempty wall charts.

| Arm | Placed / missed / extra | Strict / facade placement F1 | Exact IDs | Strict / facade XYZ + ID F1 | Native faces / IDs |
| --- | --- | --- | ---: | --- | --- |
| ordinary | 34,614 / 106,958 / 27,845 | 33.93% / 35.66% | 18,146 | 17.79% / 18.70% | 31,246 / 18,321 |
| hint-only | 34,614 / 106,958 / 27,845 | 33.93% / 35.66% | 18,146 | 17.79% / 18.70% | 31,246 / 18,321 |
| lenient | 34,661 / 106,911 / 27,845 | 33.97% / 35.70% | 18,196 | 17.83% / 18.75% | 31,292 / 18,368 |
| seam | 34,661 / 106,911 / 27,845 | 33.97% / 35.70% | 18,196 | 17.83% / 18.75% | 31,292 / 18,368 |
| bypass | 34,727 / 106,845 / 27,861 | 34.02% / 35.75% | 18,194 | 17.82% / 18.74% | 31,318 / 18,379 |
| winding | 34,677 / 106,895 / 27,846 | 33.98% / 35.71% | 18,141 | 17.78% / 18.69% | 31,254 / 18,316 |
| winding-hint | 34,677 / 106,895 / 27,846 | 33.98% / 35.71% | 18,141 | 17.78% / 18.69% | 31,254 / 18,316 |
| winding-fallback | 34,670 / 106,902 / 27,845 | 33.98% / 35.71% | 18,146 | 17.78% / 18.70% | 31,246 / 18,321 |
| Perfect strict choice | 34,727 / 106,845 / 27,846 | 34.02% / 35.75% | 18,194 | 17.82% / 18.74% | – |
| Perfect ID choice | 34,664 / 106,908 / 27,845 | 33.97% / 35.70% | 18,199 | 17.84% / 18.75% | – |

| Arm | Rescued / remaining rejected | Joined / selected / contributed | Written by rescued charts | Local packs changed | Previously unresolved now registered | Correct gained / lost | Registered extras added / removed | Unresolved extra charge change |
| --- | --- | --- | ---: | ---: | ---: | --- | --- | ---: |
| ordinary | 0 / 28 | 0 / 0 / 0 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | +0 |
| hint-only | 0 / 28 | 0 / 0 / 0 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | +0 |
| lenient | 5 / 23 | 2 / 2 / 2 | 19 | 2 | 0 | 47 / 0 | 0 / 0 | +0 |
| seam | 2 / 26 | 2 / 2 / 2 | 19 | 2 | 0 | 47 / 0 | 0 / 0 | +0 |
| bypass | 28 / 0 | 8 / 7 / 7 | 109 | 6 | 0 | 147 / 34 | 16 / 0 | +0 |
| winding | 14 / 14 | 2 / 2 / 2 | 72 | 2 | 0 | 97 / 34 | 1 / 0 | +0 |
| winding-hint | 14 / 14 | 2 / 2 / 2 | 72 | 2 | 0 | 97 / 34 | 1 / 0 | +0 |
| winding-fallback | 1 / 27 | 0 / 1 / 1 | 56 | 1 | 0 | 56 / 0 | 0 / 0 | +0 |

A selected chart contributes only when the writer credits it with at least one visible cell. For an unresolved nonempty pack the scorer charges its full size as extras. Resolving it removes that charge before counting any newly registered extras. Perfect choice uses reference scores to choose one of the eight complete packs for each image. Each objective maximizes its own pooled strict F1.
