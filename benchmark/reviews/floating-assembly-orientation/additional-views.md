# additional-views

Every arm reuses the source packet and the ordinary horizontal charts for its grid input. Strict and facade scores use one geometry-selected translation. Counts are pooled across frames.

## ordinary-grid

69 views and 14,575 visible wall faces. Ordinary orientation accepted 353 of 356 supplied nonempty wall charts.

| Arm | Placed / missed / extra | Strict / facade placement F1 | Exact IDs | Strict / facade XYZ + ID F1 | Native faces / IDs |
| --- | --- | --- | ---: | --- | --- |
| ordinary | 5,093 / 11,999 / 3,081 | 40.32% / 43.26% | 1,902 | 15.06% / 16.46% | 4,002 / 2,209 |
| hint-only | 5,339 / 11,753 / 2,835 | 42.26% / 45.41% | 2,081 | 16.47% / 18.02% | 4,002 / 2,209 |
| lenient | 5,470 / 11,622 / 3,008 | 42.78% / 45.95% | 2,093 | 16.37% / 17.89% | 4,003 / 2,209 |
| seam | 5,470 / 11,622 / 3,008 | 42.78% / 45.95% | 2,093 | 16.37% / 17.89% | 4,003 / 2,209 |
| bypass | 5,470 / 11,622 / 3,008 | 42.78% / 45.95% | 2,093 | 16.37% / 17.89% | 4,003 / 2,209 |
| winding | 5,093 / 11,999 / 3,081 | 40.32% / 43.26% | 1,902 | 15.06% / 16.46% | 4,002 / 2,209 |
| winding-hint | 5,339 / 11,753 / 2,835 | 42.26% / 45.41% | 2,081 | 16.47% / 18.02% | 4,002 / 2,209 |
| winding-fallback | 5,339 / 11,753 / 2,835 | 42.26% / 45.41% | 2,081 | 16.47% / 18.02% | 4,002 / 2,209 |
| Perfect strict choice | 5,470 / 11,622 / 3,008 | 42.78% / 45.95% | 2,093 | 16.37% / 17.89% | – |
| Perfect ID choice | 5,339 / 11,753 / 2,835 | 42.26% / 45.41% | 2,081 | 16.47% / 18.02% | – |

| Arm | Rescued / remaining rejected | Joined / selected / contributed | Written by rescued charts | Local packs changed | Previously unresolved now registered | Correct gained / lost | Registered extras added / removed | Unresolved extra charge change |
| --- | --- | --- | ---: | ---: | ---: | --- | --- | ---: |
| ordinary | 0 / 3 | 0 / 0 / 0 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | +0 |
| hint-only | 0 / 3 | 0 / 0 / 0 | 0 | 0 | 2 | 246 / 0 | 5 / 0 | -251 |
| lenient | 3 / 0 | 3 / 3 / 3 | 304 | 3 | 2 | 380 / 3 | 986 / 808 | -251 |
| seam | 3 / 0 | 3 / 3 / 3 | 304 | 3 | 2 | 380 / 3 | 986 / 808 | -251 |
| bypass | 3 / 0 | 3 / 3 / 3 | 304 | 3 | 2 | 380 / 3 | 986 / 808 | -251 |
| winding | 0 / 3 | 0 / 0 / 0 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | +0 |
| winding-hint | 0 / 3 | 0 / 0 / 0 | 0 | 0 | 2 | 246 / 0 | 5 / 0 | -251 |
| winding-fallback | 0 / 3 | 0 / 0 / 0 | 0 | 0 | 2 | 246 / 0 | 5 / 0 | -251 |

A selected chart contributes only when the writer credits it with at least one visible cell. For an unresolved nonempty pack the scorer charges its full size as extras. Resolving it removes that charge before counting any newly registered extras. Perfect choice uses reference scores to choose one of the eight complete packs for each image. Each objective maximizes its own pooled strict F1.

## appearance-grid

69 views and 14,575 visible wall faces. Ordinary orientation accepted 357 of 360 supplied nonempty wall charts.

| Arm | Placed / missed / extra | Strict / facade placement F1 | Exact IDs | Strict / facade XYZ + ID F1 | Native faces / IDs |
| --- | --- | --- | ---: | --- | --- |
| ordinary | 5,100 / 11,992 / 2,392 | 41.49% / 44.91% | 3,005 | 24.45% / 26.90% | 4,078 / 3,175 |
| hint-only | 5,353 / 11,739 / 2,139 | 43.55% / 47.12% | 3,244 | 26.39% / 29.06% | 4,078 / 3,175 |
| lenient | 5,486 / 11,606 / 2,312 | 44.08% / 47.66% | 3,256 | 26.16% / 28.77% | 4,080 / 3,175 |
| seam | 5,486 / 11,606 / 2,312 | 44.08% / 47.66% | 3,256 | 26.16% / 28.77% | 4,080 / 3,175 |
| bypass | 5,486 / 11,606 / 2,312 | 44.08% / 47.66% | 3,256 | 26.16% / 28.77% | 4,080 / 3,175 |
| winding | 5,100 / 11,992 / 2,392 | 41.49% / 44.91% | 3,005 | 24.45% / 26.90% | 4,078 / 3,175 |
| winding-hint | 5,353 / 11,739 / 2,139 | 43.55% / 47.12% | 3,244 | 26.39% / 29.06% | 4,078 / 3,175 |
| winding-fallback | 5,353 / 11,739 / 2,139 | 43.55% / 47.12% | 3,244 | 26.39% / 29.06% | 4,078 / 3,175 |
| Perfect strict choice | 5,486 / 11,606 / 2,312 | 44.08% / 47.66% | 3,256 | 26.16% / 28.77% | – |
| Perfect ID choice | 5,353 / 11,739 / 2,139 | 43.55% / 47.12% | 3,244 | 26.39% / 29.06% | – |

| Arm | Rescued / remaining rejected | Joined / selected / contributed | Written by rescued charts | Local packs changed | Previously unresolved now registered | Correct gained / lost | Registered extras added / removed | Unresolved extra charge change |
| --- | --- | --- | ---: | ---: | ---: | --- | --- | ---: |
| ordinary | 0 / 3 | 0 / 0 / 0 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | +0 |
| hint-only | 0 / 3 | 0 / 0 / 0 | 0 | 0 | 2 | 253 / 0 | 5 / 0 | -258 |
| lenient | 3 / 0 | 3 / 3 / 3 | 306 | 3 | 2 | 389 / 3 | 986 / 808 | -258 |
| seam | 3 / 0 | 3 / 3 / 3 | 306 | 3 | 2 | 389 / 3 | 986 / 808 | -258 |
| bypass | 3 / 0 | 3 / 3 / 3 | 306 | 3 | 2 | 389 / 3 | 986 / 808 | -258 |
| winding | 0 / 3 | 0 / 0 / 0 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | +0 |
| winding-hint | 0 / 3 | 0 / 0 / 0 | 0 | 0 | 2 | 253 / 0 | 5 / 0 | -258 |
| winding-fallback | 0 / 3 | 0 / 0 / 0 | 0 | 0 | 2 | 253 / 0 | 5 / 0 | -258 |

A selected chart contributes only when the writer credits it with at least one visible cell. For an unresolved nonempty pack the scorer charges its full size as extras. Resolving it removes that charge before counting any newly registered extras. Perfect choice uses reference scores to choose one of the eight complete packs for each image. Each objective maximizes its own pooled strict F1.
