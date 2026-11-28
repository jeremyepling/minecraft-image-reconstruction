# Stage measurements by experiment

Pooled results use identical images within each table. Grid, oriented and matched refer to distinct verified visible wall faces. Packed blocks are decoded Java positions. The strict and facade scores use the ordinary alignment and truth · reference-assisted variants stay labeled.

## Shared early handoffs

| Matched view set | Photographed wall faces | Surface Finder mask | Atlas grid seed | Expanded grid |
| --- | ---: | ---: | ---: | ---: |
| new-layouts | 4,859 | 4,830 | 1,124 | 2,207 |
| additional-views | 14,575 | 14,421 | 3,982 | 7,534 |
| noon | 135,897 | 128,146 | 1,836 | 16,302 |
| morning | 135,897 | 129,237 | 2,595 | 19,119 |
| afternoon | 135,897 | 128,345 | 2,157 | 17,827 |

The saved masks, ordinary chart seeds and expansion checkpoint are shared for assembly-only testing. For split-before-fit, the arms edit one candidate chart after obtaining the ordinary input, then reapply ordinary downstream assembly. Relative choices never add unseen geometry.

For the orientation and joining experiments, their detailed tables include differences between native source and registered counts. [Orientation](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/c341f8db599e3973fa2f014a4ef2758a6abea922/benchmark/reviews/floating-assembly-orientation) · [Joining](https://github.com/jeremyepling/minecraft-image-reconstruction/blob/7d82973a669ceae00b7d245ef13ce4add5afba0c/benchmark/reviews/floating-relaxed-joining/paired-results.md)

## Split source depth before fitting

### additional-views · 69 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 7,534 | 7,529 | 4,002 | 8,174 | 40.32% / 43.26% | 15.06% / 16.46% | 5,093 / 11,999 / 3,081 | — |
| Experiment | Refit the same whole mask | 7,602 | 7,597 | 3,955 | 7,970 | 39.78% / 42.81% | 15.73% / 17.20% | 4,985 / 12,107 / 2,985 | -108 / -96 |
| Experiment | Split first, then refit | 7,557 | 7,552 | 3,996 | 8,061 | 40.23% / 43.18% | 15.17% / 16.59% | 5,059 / 12,033 / 3,002 | -34 / -79 |
| Experiment | Require independent fits in every major layer | 7,534 | 7,529 | 4,002 | 8,174 | 40.32% / 43.26% | 15.06% / 16.46% | 5,093 / 11,999 / 3,081 | +0 / +0 |
| Experiment | Reject the unsupported fine ruler | 7,534 | 7,529 | 4,025 | 7,238 | 41.45% / 44.64% | 15.64% / 17.16% | 5,042 / 12,050 / 2,196 | -51 / -885 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 0 / 2 · Refit the same whole mask 0 / 2 · Split first, then refit 0 / 2 · Require independent fits in every major layer 0 / 2 · Reject the unsupported fine ruler 0 / 3.

### afternoon · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 17,827 | 17,038 | 11,928 | 94,142 | 24.78% / 25.84% | 4.82% / 5.03% | 29,200 / 112,372 / 64,942 | — |
| Experiment | Refit the same whole mask | 17,827 | 17,038 | 11,928 | 94,142 | 24.78% / 25.84% | 4.82% / 5.03% | 29,200 / 112,372 / 64,942 | +0 / +0 |
| Experiment | Split first, then refit | 17,827 | 17,038 | 11,928 | 94,142 | 24.78% / 25.84% | 4.82% / 5.03% | 29,200 / 112,372 / 64,942 | +0 / +0 |
| Experiment | Require independent fits in every major layer | 17,827 | 17,038 | 11,928 | 94,142 | 24.78% / 25.84% | 4.82% / 5.03% | 29,200 / 112,372 / 64,942 | +0 / +0 |
| Experiment | Reject the unsupported fine ruler | 17,827 | 17,038 | 11,928 | 94,142 | 24.78% / 25.84% | 4.82% / 5.03% | 29,200 / 112,372 / 64,942 | +0 / +0 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 7 / 0 · Refit the same whole mask 7 / 0 · Split first, then refit 7 / 0 · Require independent fits in every major layer 7 / 0 · Reject the unsupported fine ruler 7 / 0.

### morning · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 19,119 | 18,806 | 13,925 | 97,621 | 23.36% / 24.35% | 4.54% / 4.74% | 27,941 / 113,631 / 69,680 | — |
| Experiment | Refit the same whole mask | 19,135 | 18,822 | 13,925 | 97,621 | 23.36% / 24.35% | 4.54% / 4.74% | 27,941 / 113,631 / 69,680 | +0 / +0 |
| Experiment | Split first, then refit | 18,989 | 18,676 | 13,699 | 96,677 | 23.05% / 24.03% | 4.37% / 4.56% | 27,456 / 114,116 / 69,221 | -485 / -459 |
| Experiment | Require independent fits in every major layer | 19,119 | 18,806 | 13,925 | 97,621 | 23.36% / 24.35% | 4.54% / 4.74% | 27,941 / 113,631 / 69,680 | +0 / +0 |
| Experiment | Reject the unsupported fine ruler | 19,119 | 18,806 | 13,925 | 97,621 | 23.36% / 24.35% | 4.54% / 4.74% | 27,941 / 113,631 / 69,680 | +0 / +0 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 5 / 0 · Refit the same whole mask 5 / 0 · Split first, then refit 5 / 0 · Require independent fits in every major layer 5 / 0 · Reject the unsupported fine ruler 5 / 0.

### new-layouts · 23 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 2,207 | 2,207 | 1,094 | 2,647 | 37.08% / 38.33% | 14.55% / 15.18% | 1,491 / 3,905 / 1,156 | — |
| Experiment | Refit the same whole mask | 2,207 | 2,207 | 1,094 | 2,647 | 37.08% / 38.33% | 14.55% / 15.18% | 1,491 / 3,905 / 1,156 | +0 / +0 |
| Experiment | Split first, then refit | 2,207 | 2,207 | 1,094 | 2,647 | 37.08% / 38.33% | 14.55% / 15.18% | 1,491 / 3,905 / 1,156 | +0 / +0 |
| Experiment | Require independent fits in every major layer | 2,207 | 2,207 | 1,094 | 2,647 | 37.08% / 38.33% | 14.55% / 15.18% | 1,491 / 3,905 / 1,156 | +0 / +0 |
| Experiment | Reject the unsupported fine ruler | 2,207 | 2,207 | 1,094 | 2,647 | 37.08% / 38.33% | 14.55% / 15.18% | 1,491 / 3,905 / 1,156 | +0 / +0 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 0 / 1 · Refit the same whole mask 0 / 1 · Split first, then refit 0 / 1 · Require independent fits in every major layer 0 / 1 · Reject the unsupported fine ruler 0 / 1.

### noon · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 16,302 | 15,474 | 8,633 | 78,694 | 23.57% / 24.66% | 4.67% / 4.89% | 25,960 / 115,612 / 52,734 | — |
| Experiment | Refit the same whole mask | 16,302 | 15,474 | 8,633 | 78,694 | 23.57% / 24.66% | 4.67% / 4.89% | 25,960 / 115,612 / 52,734 | +0 / +0 |
| Experiment | Split first, then refit | 16,302 | 15,474 | 8,633 | 78,694 | 23.57% / 24.66% | 4.67% / 4.89% | 25,960 / 115,612 / 52,734 | +0 / +0 |
| Experiment | Require independent fits in every major layer | 16,302 | 15,474 | 8,633 | 78,694 | 23.57% / 24.66% | 4.67% / 4.89% | 25,960 / 115,612 / 52,734 | +0 / +0 |
| Experiment | Reject the unsupported fine ruler | 16,302 | 15,474 | 8,633 | 78,694 | 23.57% / 24.66% | 4.67% / 4.89% | 25,960 / 115,612 / 52,734 | +0 / +0 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 8 / 1 · Refit the same whole mask 8 / 1 · Split first, then refit 8 / 1 · Require independent fits in every major layer 8 / 1 · Reject the unsupported fine ruler 8 / 1.

### sawtooth-source-proof · 1 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 24 | 24 | 0 | 968 | 9.05% / 9.05% | 0.00% / 0.00% | 51 / 108 / 917 | — |
| Experiment | Refit the same whole mask | 24 | 24 | 0 | 968 | 9.05% / 9.05% | 0.00% / 0.00% | 51 / 108 / 917 | +0 / +0 |
| Experiment | Split first, then refit | 24 | 24 | 0 | 968 | 9.05% / 9.05% | 0.00% / 0.00% | 51 / 108 / 917 | +0 / +0 |
| Experiment | Require independent fits in every major layer | 24 | 24 | 0 | 968 | 9.05% / 9.05% | 0.00% / 0.00% | 51 / 108 / 917 | +0 / +0 |
| Experiment | Reject the unsupported fine ruler | 24 | 24 | 23 | 32 | 0.00% / 0.00% | 0.00% / 0.00% | 0 / 159 / 32 | -51 / -885 |
| Experiment | Reference-only mask split | 24 | 24 | 0 | 968 | 9.05% / 9.05% | 0.00% / 0.00% | 51 / 108 / 917 | +0 / +0 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 0 / 0 · Refit the same whole mask 0 / 0 · Split first, then refit 0 / 0 · Require independent fits in every major layer 0 / 0 · Reject the unsupported fine ruler 0 / 1 · Reference-only mask split 0 / 0.

## Reference placements for already oriented detached components

### additional-views / appearance · 69 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 7,541 | 7,536 | 4,078 | 7,492 | 41.49% / 44.91% | 24.45% / 26.90% | 5,100 / 11,992 / 2,392 | — |
| Experiment | Reference-only rigid component offset | 7,541 | 7,536 | 6,461 | 10,235 | 55.88% / 60.21% | 34.67% / 37.81% | 7,635 / 9,457 / 2,600 | +2,535 / +208 |
| Experiment | Reference-only rigid offset with opportunity filter | 7,541 | 7,536 | 6,447 | 10,126 | 55.98% / 60.34% | 34.68% / 37.84% | 7,618 / 9,474 / 2,508 | +2,518 / +116 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 0 / 2 · Reference-only rigid component offset 0 / 2 · Reference-only rigid offset with opportunity filter 0 / 2.

### additional-views / ordinary · 69 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 7,534 | 7,529 | 4,002 | 8,174 | 40.32% / 43.26% | 15.06% / 16.46% | 5,093 / 11,999 / 3,081 | — |
| Experiment | Reference-only rigid component offset | 7,534 | 7,529 | 6,354 | 10,972 | 54.52% / 58.40% | 24.59% / 26.74% | 7,650 / 9,442 / 3,322 | +2,557 / +241 |
| Experiment | Reference-only rigid offset with opportunity filter | 7,534 | 7,529 | 6,340 | 10,863 | 54.61% / 58.52% | 24.57% / 26.72% | 7,633 / 9,459 / 3,230 | +2,540 / +149 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 0 / 2 · Reference-only rigid component offset 0 / 2 · Reference-only rigid offset with opportunity filter 0 / 2.

### afternoon / appearance · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 45,856 | 45,067 | 33,276 | 57,094 | 35.96% / 37.85% | 23.66% / 24.91% | 35,719 / 105,853 / 21,375 | — |
| Experiment | Reference-only rigid component offset | 45,856 | 45,067 | 42,575 | 66,574 | 43.25% / 45.42% | 29.50% / 30.99% | 45,010 / 96,562 / 21,564 | +9,291 / +189 |
| Experiment | Reference-only rigid offset with opportunity filter | 45,856 | 45,067 | 42,561 | 66,544 | 43.24% / 45.41% | 29.50% / 30.99% | 44,998 / 96,574 / 21,546 | +9,279 / +171 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 2 / 0 · Reference-only rigid component offset 2 / 0 · Reference-only rigid offset with opportunity filter 2 / 0.

### afternoon / ordinary · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 17,827 | 17,038 | 11,928 | 94,142 | 24.78% / 25.84% | 4.82% / 5.03% | 29,200 / 112,372 / 64,942 | — |
| Experiment | Reference-only rigid component offset | 17,827 | 17,038 | 13,615 | 97,396 | 26.87% / 28.01% | 5.78% / 6.03% | 32,101 / 109,471 / 65,295 | +2,901 / +353 |
| Experiment | Reference-only rigid offset with opportunity filter | 17,827 | 17,038 | 13,610 | 97,386 | 26.86% / 28.01% | 5.78% / 6.03% | 32,097 / 109,475 / 65,289 | +2,897 / +347 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 7 / 0 · Reference-only rigid component offset 7 / 0 · Reference-only rigid offset with opportunity filter 7 / 0.

### morning / appearance · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 41,218 | 40,891 | 31,246 | 62,459 | 33.93% / 35.66% | 17.79% / 18.70% | 34,614 / 106,958 / 27,845 | — |
| Experiment | Reference-only rigid component offset | 41,218 | 40,891 | 37,336 | 69,042 | 38.71% / 40.62% | 20.78% / 21.81% | 40,766 / 100,806 / 28,276 | +6,152 / +431 |
| Experiment | Reference-only rigid offset with opportunity filter | 41,218 | 40,891 | 37,234 | 68,690 | 38.68% / 40.59% | 20.79% / 21.83% | 40,660 / 100,912 / 28,030 | +6,046 / +185 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 2 / 0 · Reference-only rigid component offset 2 / 0 · Reference-only rigid offset with opportunity filter 2 / 0.

### morning / ordinary · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 19,119 | 18,806 | 13,925 | 97,621 | 23.36% / 24.35% | 4.54% / 4.74% | 27,941 / 113,631 / 69,680 | — |
| Experiment | Reference-only rigid component offset | 19,119 | 18,806 | 15,342 | 99,703 | 24.62% / 25.65% | 5.23% / 5.46% | 29,696 / 111,876 / 70,007 | +1,755 / +327 |
| Experiment | Reference-only rigid offset with opportunity filter | 19,119 | 18,806 | 15,261 | 99,524 | 24.57% / 25.61% | 5.21% / 5.44% | 29,620 / 111,952 / 69,904 | +1,679 / +224 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 5 / 0 · Reference-only rigid component offset 5 / 0 · Reference-only rigid offset with opportunity filter 5 / 0.

### new-layouts / appearance · 23 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 2,368 | 2,368 | 1,176 | 2,603 | 38.68% / 40.03% | 19.95% / 20.82% | 1,547 / 3,849 / 1,056 | — |
| Experiment | Reference-only rigid component offset | 2,368 | 2,368 | 1,814 | 3,286 | 51.14% / 52.81% | 29.74% / 30.95% | 2,220 / 3,176 / 1,066 | +673 / +10 |
| Experiment | Reference-only rigid offset with opportunity filter | 2,368 | 2,368 | 1,814 | 3,286 | 51.14% / 52.81% | 29.74% / 30.95% | 2,220 / 3,176 / 1,066 | +673 / +10 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 0 / 1 · Reference-only rigid component offset 0 / 1 · Reference-only rigid offset with opportunity filter 0 / 1.

### new-layouts / ordinary · 23 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 2,207 | 2,207 | 1,094 | 2,647 | 37.08% / 38.33% | 14.55% / 15.18% | 1,491 / 3,905 / 1,156 | — |
| Experiment | Reference-only rigid component offset | 2,207 | 2,207 | 1,791 | 3,438 | 50.89% / 52.51% | 23.64% / 24.58% | 2,248 / 3,148 / 1,190 | +757 / +34 |
| Experiment | Reference-only rigid offset with opportunity filter | 2,207 | 2,207 | 1,791 | 3,438 | 50.89% / 52.51% | 23.64% / 24.58% | 2,248 / 3,148 / 1,190 | +757 / +34 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 0 / 1 · Reference-only rigid component offset 0 / 1 · Reference-only rigid offset with opportunity filter 0 / 1.

### noon / appearance · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 48,612 | 47,773 | 35,958 | 53,458 | 38.76% / 40.84% | 32.17% / 33.90% | 37,798 / 103,774 / 15,660 | — |
| Experiment | Reference-only rigid component offset | 48,612 | 47,773 | 44,948 | 62,749 | 45.79% / 48.12% | 38.48% / 40.46% | 46,775 / 94,797 / 15,974 | +8,977 / +314 |
| Experiment | Reference-only rigid offset with opportunity filter | 48,612 | 47,773 | 44,895 | 62,554 | 45.78% / 48.12% | 38.50% / 40.48% | 46,725 / 94,847 / 15,829 | +8,927 / +169 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 2 / 0 · Reference-only rigid component offset 2 / 0 · Reference-only rigid offset with opportunity filter 2 / 0.

### noon / ordinary · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 16,302 | 15,474 | 8,633 | 78,694 | 23.57% / 24.66% | 4.67% / 4.89% | 25,960 / 115,612 / 52,734 | — |
| Experiment | Reference-only rigid component offset | 16,302 | 15,474 | 12,185 | 83,354 | 26.63% / 27.84% | 6.38% / 6.67% | 29,946 / 111,626 / 53,408 | +3,986 / +674 |
| Experiment | Reference-only rigid offset with opportunity filter | 16,302 | 15,474 | 12,109 | 83,082 | 26.60% / 27.81% | 6.35% / 6.64% | 29,875 / 111,697 / 53,207 | +3,915 / +473 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 8 / 1 · Reference-only rigid component offset 8 / 1 · Reference-only rigid offset with opportunity filter 8 / 1.

## Source-only component offset from joined grid rulers

### additional-views / appearance · 69 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 7,541 | 7,536 | 4,078 | 7,492 | 41.49% / 44.91% | 24.45% / 26.90% | 5,100 / 11,992 / 2,392 | — |
| Experiment | Source ruler offset, strict | 7,541 | 7,536 | 4,204 | 7,618 | 42.23% / 45.71% | 25.26% / 27.78% | 5,218 / 11,874 / 2,400 | +118 / +8 |
| Experiment | Source ruler offset, wider | 7,541 | 7,536 | 4,378 | 7,892 | 43.22% / 46.70% | 25.82% / 28.38% | 5,399 / 11,693 / 2,493 | +299 / +101 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 0 / 2 · Source ruler offset, strict 0 / 2 · Source ruler offset, wider 0 / 2.

### additional-views / ordinary · 69 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 7,534 | 7,529 | 4,002 | 8,174 | 40.32% / 43.26% | 15.06% / 16.46% | 5,093 / 11,999 / 3,081 | — |
| Experiment | Source ruler offset, strict | 7,534 | 7,529 | 4,015 | 8,187 | 40.40% / 43.35% | 15.15% / 16.56% | 5,106 / 11,986 / 3,081 | +13 / +0 |
| Experiment | Source ruler offset, wider | 7,534 | 7,529 | 4,121 | 8,329 | 40.88% / 43.81% | 15.28% / 16.71% | 5,196 / 11,896 / 3,133 | +103 / +52 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 0 / 2 · Source ruler offset, strict 0 / 2 · Source ruler offset, wider 0 / 2.

### afternoon / appearance · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 45,856 | 45,067 | 33,276 | 57,094 | 35.96% / 37.85% | 23.66% / 24.91% | 35,719 / 105,853 / 21,375 | — |
| Experiment | Source ruler offset, strict | 45,856 | 45,067 | 33,493 | 57,311 | 36.13% / 38.03% | 23.85% / 25.10% | 35,928 / 105,644 / 21,383 | +209 / +8 |
| Experiment | Source ruler offset, wider | 45,856 | 45,067 | 33,493 | 57,311 | 36.13% / 38.03% | 23.85% / 25.10% | 35,928 / 105,644 / 21,383 | +209 / +8 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 2 / 0 · Source ruler offset, strict 2 / 0 · Source ruler offset, wider 2 / 0.

### afternoon / ordinary · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 17,827 | 17,038 | 11,928 | 94,142 | 24.78% / 25.84% | 4.82% / 5.03% | 29,200 / 112,372 / 64,942 | — |
| Experiment | Source ruler offset, strict | 17,827 | 17,038 | 11,928 | 94,142 | 24.78% / 25.84% | 4.82% / 5.03% | 29,200 / 112,372 / 64,942 | +0 / +0 |
| Experiment | Source ruler offset, wider | 17,827 | 17,038 | 11,928 | 94,142 | 24.78% / 25.84% | 4.82% / 5.03% | 29,200 / 112,372 / 64,942 | +0 / +0 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 7 / 0 · Source ruler offset, strict 7 / 0 · Source ruler offset, wider 7 / 0.

### morning / appearance · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 41,218 | 40,891 | 31,246 | 62,459 | 33.93% / 35.66% | 17.79% / 18.70% | 34,614 / 106,958 / 27,845 | — |
| Experiment | Source ruler offset, strict | 41,218 | 40,891 | 31,278 | 62,491 | 33.96% / 35.69% | 17.82% / 18.74% | 34,645 / 106,927 / 27,846 | +31 / +1 |
| Experiment | Source ruler offset, wider | 41,218 | 40,891 | 31,313 | 62,526 | 33.98% / 35.71% | 17.85% / 18.77% | 34,678 / 106,894 / 27,848 | +64 / +3 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 2 / 0 · Source ruler offset, strict 2 / 0 · Source ruler offset, wider 2 / 0.

### morning / ordinary · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 19,119 | 18,806 | 13,925 | 97,621 | 23.36% / 24.35% | 4.54% / 4.74% | 27,941 / 113,631 / 69,680 | — |
| Experiment | Source ruler offset, strict | 19,119 | 18,806 | 13,925 | 97,621 | 23.36% / 24.35% | 4.54% / 4.74% | 27,941 / 113,631 / 69,680 | +0 / +0 |
| Experiment | Source ruler offset, wider | 19,119 | 18,806 | 13,925 | 97,621 | 23.36% / 24.35% | 4.54% / 4.74% | 27,941 / 113,631 / 69,680 | +0 / +0 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 5 / 0 · Source ruler offset, strict 5 / 0 · Source ruler offset, wider 5 / 0.

### new-layouts / appearance · 23 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 2,368 | 2,368 | 1,176 | 2,603 | 38.68% / 40.03% | 19.95% / 20.82% | 1,547 / 3,849 / 1,056 | — |
| Experiment | Source ruler offset, strict | 2,368 | 2,368 | 1,201 | 2,629 | 39.20% / 40.57% | 20.34% / 21.22% | 1,573 / 3,823 / 1,056 | +26 / +0 |
| Experiment | Source ruler offset, wider | 2,368 | 2,368 | 1,248 | 2,676 | 40.14% / 41.54% | 21.38% / 22.31% | 1,620 / 3,776 / 1,056 | +73 / +0 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 0 / 1 · Source ruler offset, strict 0 / 1 · Source ruler offset, wider 0 / 1.

### new-layouts / ordinary · 23 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 2,207 | 2,207 | 1,094 | 2,647 | 37.08% / 38.33% | 14.55% / 15.18% | 1,491 / 3,905 / 1,156 | — |
| Experiment | Source ruler offset, strict | 2,207 | 2,207 | 1,094 | 2,647 | 37.08% / 38.33% | 14.55% / 15.18% | 1,491 / 3,905 / 1,156 | +0 / +0 |
| Experiment | Source ruler offset, wider | 2,207 | 2,207 | 1,094 | 2,647 | 37.08% / 38.33% | 14.55% / 15.18% | 1,491 / 3,905 / 1,156 | +0 / +0 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 0 / 1 · Source ruler offset, strict 0 / 1 · Source ruler offset, wider 0 / 1.

### noon / appearance · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 48,612 | 47,773 | 35,958 | 53,458 | 38.76% / 40.84% | 32.17% / 33.90% | 37,798 / 103,774 / 15,660 | — |
| Experiment | Source ruler offset, strict | 48,612 | 47,773 | 35,958 | 53,458 | 38.76% / 40.84% | 32.17% / 33.90% | 37,798 / 103,774 / 15,660 | +0 / +0 |
| Experiment | Source ruler offset, wider | 48,612 | 47,773 | 35,991 | 53,491 | 38.79% / 40.87% | 32.20% / 33.93% | 37,831 / 103,741 / 15,660 | +33 / +0 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 2 / 0 · Source ruler offset, strict 2 / 0 · Source ruler offset, wider 2 / 0.

### noon / ordinary · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 16,302 | 15,474 | 8,633 | 78,694 | 23.57% / 24.66% | 4.67% / 4.89% | 25,960 / 115,612 / 52,734 | — |
| Experiment | Source ruler offset, strict | 16,302 | 15,474 | 8,633 | 78,694 | 23.57% / 24.66% | 4.67% / 4.89% | 25,960 / 115,612 / 52,734 | +0 / +0 |
| Experiment | Source ruler offset, wider | 16,302 | 15,474 | 8,633 | 78,694 | 23.57% / 24.66% | 4.67% / 4.89% | 25,960 / 115,612 / 52,734 | +0 / +0 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 8 / 1 · Source ruler offset, strict 8 / 1 · Source ruler offset, wider 8 / 1.

## One-block wall-normal reference replay

### additional-views / appearance · 69 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 7,541 | 7,536 | 4,078 | 7,492 | 41.49% / 44.91% | 24.45% / 26.90% | 5,100 / 11,992 / 2,392 | — |
| Experiment | Reference-only fixed wall-normal move | 7,541 | 7,536 | 4,078 | 7,492 | 41.49% / 44.91% | 24.45% / 26.90% | 5,100 / 11,992 / 2,392 | +0 / +0 |
| Experiment | Reference-only contiguous wall-normal move | 7,541 | 7,536 | 4,078 | 7,492 | 41.49% / 44.91% | 24.45% / 26.90% | 5,100 / 11,992 / 2,392 | +0 / +0 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 0 / 2 · Reference-only fixed wall-normal move 0 / 2 · Reference-only contiguous wall-normal move 0 / 2.

### additional-views / ordinary · 69 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 7,534 | 7,529 | 4,002 | 8,174 | 40.32% / 43.26% | 15.06% / 16.46% | 5,093 / 11,999 / 3,081 | — |
| Experiment | Reference-only fixed wall-normal move | 7,534 | 7,529 | 4,002 | 8,174 | 40.60% / 43.58% | 15.31% / 16.74% | 5,129 / 11,963 / 3,045 | +36 / -36 |
| Experiment | Reference-only contiguous wall-normal move | 7,534 | 7,529 | 4,002 | 8,174 | 40.60% / 43.58% | 15.31% / 16.74% | 5,129 / 11,963 / 3,045 | +36 / -36 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 0 / 2 · Reference-only fixed wall-normal move 0 / 2 · Reference-only contiguous wall-normal move 0 / 2.

### new-layouts / appearance · 23 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 2,368 | 2,368 | 1,176 | 2,603 | 38.68% / 40.03% | 19.95% / 20.82% | 1,547 / 3,849 / 1,056 | — |
| Experiment | Reference-only fixed wall-normal move | 2,368 | 2,368 | 1,176 | 2,603 | 38.68% / 40.03% | 19.95% / 20.82% | 1,547 / 3,849 / 1,056 | +0 / +0 |
| Experiment | Reference-only contiguous wall-normal move | 2,368 | 2,368 | 1,176 | 2,603 | 38.68% / 40.03% | 19.95% / 20.82% | 1,547 / 3,849 / 1,056 | +0 / +0 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 0 / 1 · Reference-only fixed wall-normal move 0 / 1 · Reference-only contiguous wall-normal move 0 / 1.

### new-layouts / ordinary · 23 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 2,207 | 2,207 | 1,094 | 2,647 | 37.08% / 38.33% | 14.55% / 15.18% | 1,491 / 3,905 / 1,156 | — |
| Experiment | Reference-only fixed wall-normal move | 2,207 | 2,207 | 1,094 | 2,647 | 38.07% / 39.37% | 14.97% / 15.62% | 1,531 / 3,865 / 1,116 | +40 / -40 |
| Experiment | Reference-only contiguous wall-normal move | 2,207 | 2,207 | 1,094 | 2,647 | 38.07% / 39.37% | 14.97% / 15.62% | 1,531 / 3,865 / 1,116 | +40 / -40 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 0 / 1 · Reference-only fixed wall-normal move 0 / 1 · Reference-only contiguous wall-normal move 0 / 1.

### noon / appearance · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 48,612 | 47,773 | 35,958 | 53,458 | 38.76% / 40.84% | 32.17% / 33.90% | 37,798 / 103,774 / 15,660 | — |
| Experiment | Reference-only fixed wall-normal move | 48,612 | 47,773 | 35,958 | 53,458 | 38.88% / 40.97% | 32.21% / 33.95% | 37,918 / 103,654 / 15,540 | +120 / -120 |
| Experiment | Reference-only contiguous wall-normal move | 48,612 | 47,773 | 35,958 | 53,458 | 38.87% / 40.96% | 32.21% / 33.95% | 37,907 / 103,665 / 15,551 | +109 / -109 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 2 / 0 · Reference-only fixed wall-normal move 2 / 0 · Reference-only contiguous wall-normal move 2 / 0.

### noon / ordinary · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 16,302 | 15,474 | 8,633 | 78,694 | 23.57% / 24.66% | 4.67% / 4.89% | 25,960 / 115,612 / 52,734 | — |
| Experiment | Reference-only fixed wall-normal move | 16,302 | 15,474 | 8,633 | 78,694 | 23.59% / 24.69% | 4.68% / 4.90% | 25,982 / 115,590 / 52,712 | +22 / -22 |
| Experiment | Reference-only contiguous wall-normal move | 16,302 | 15,474 | 8,633 | 78,694 | 23.59% / 24.68% | 4.68% / 4.90% | 25,980 / 115,592 / 52,714 | +20 / -20 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 8 / 1 · Reference-only fixed wall-normal move 8 / 1 · Reference-only contiguous wall-normal move 8 / 1.

## One- to three-block wall-normal reference replay

### additional-views / appearance · 69 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 7,541 | 7,536 | 4,078 | 7,492 | 41.49% / 44.91% | 24.45% / 26.90% | 5,100 / 11,992 / 2,392 | — |
| Experiment | Reference-only fixed wall-normal move | 7,541 | 7,536 | 4,078 | 7,492 | 41.49% / 44.91% | 24.45% / 26.90% | 5,100 / 11,992 / 2,392 | +0 / +0 |
| Experiment | Reference-only contiguous wall-normal move | 7,541 | 7,536 | 4,078 | 7,492 | 41.49% / 44.91% | 24.45% / 26.90% | 5,100 / 11,992 / 2,392 | +0 / +0 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 0 / 2 · Reference-only fixed wall-normal move 0 / 2 · Reference-only contiguous wall-normal move 0 / 2.

### additional-views / ordinary · 69 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 7,534 | 7,529 | 4,002 | 8,174 | 40.32% / 43.26% | 15.06% / 16.46% | 5,093 / 11,999 / 3,081 | — |
| Experiment | Reference-only fixed wall-normal move | 7,534 | 7,529 | 4,002 | 8,174 | 40.60% / 43.58% | 15.31% / 16.74% | 5,129 / 11,963 / 3,045 | +36 / -36 |
| Experiment | Reference-only contiguous wall-normal move | 7,534 | 7,529 | 4,002 | 8,174 | 40.60% / 43.58% | 15.31% / 16.74% | 5,129 / 11,963 / 3,045 | +36 / -36 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 0 / 2 · Reference-only fixed wall-normal move 0 / 2 · Reference-only contiguous wall-normal move 0 / 2.

### afternoon / appearance · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 45,856 | 45,067 | 33,276 | 57,094 | 35.96% / 37.85% | 23.66% / 24.91% | 35,719 / 105,853 / 21,375 | — |
| Experiment | Reference-only fixed wall-normal move | 45,856 | 45,067 | 33,276 | 57,094 | 36.15% / 38.05% | 23.72% / 24.98% | 35,911 / 105,661 / 21,183 | +192 / -192 |
| Experiment | Reference-only contiguous wall-normal move | 45,856 | 45,067 | 33,276 | 57,094 | 36.13% / 38.03% | 23.72% / 24.97% | 35,887 / 105,685 / 21,207 | +168 / -168 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 2 / 0 · Reference-only fixed wall-normal move 2 / 0 · Reference-only contiguous wall-normal move 2 / 0.

### afternoon / ordinary · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 17,827 | 17,038 | 11,928 | 94,142 | 24.78% / 25.84% | 4.82% / 5.03% | 29,200 / 112,372 / 64,942 | — |
| Experiment | Reference-only fixed wall-normal move | 17,827 | 17,038 | 11,928 | 94,142 | 24.83% / 25.90% | 4.84% / 5.06% | 29,263 / 112,309 / 64,879 | +63 / -63 |
| Experiment | Reference-only contiguous wall-normal move | 17,827 | 17,038 | 11,928 | 94,142 | 24.82% / 25.90% | 4.84% / 5.05% | 29,258 / 112,314 / 64,884 | +58 / -58 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 7 / 0 · Reference-only fixed wall-normal move 7 / 0 · Reference-only contiguous wall-normal move 7 / 0.

### morning / appearance · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 41,218 | 40,891 | 31,246 | 62,459 | 33.93% / 35.66% | 17.79% / 18.70% | 34,614 / 106,958 / 27,845 | — |
| Experiment | Reference-only fixed wall-normal move | 41,218 | 40,883 | 31,246 | 62,459 | 34.43% / 36.18% | 17.92% / 18.84% | 35,121 / 106,451 / 27,338 | +507 / -507 |
| Experiment | Reference-only contiguous wall-normal move | 41,218 | 40,883 | 31,246 | 62,459 | 34.42% / 36.17% | 17.92% / 18.84% | 35,110 / 106,462 / 27,349 | +496 / -496 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 2 / 0 · Reference-only fixed wall-normal move 2 / 0 · Reference-only contiguous wall-normal move 2 / 0.

### morning / ordinary · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 19,119 | 18,806 | 13,925 | 97,621 | 23.36% / 24.35% | 4.54% / 4.74% | 27,941 / 113,631 / 69,680 | — |
| Experiment | Reference-only fixed wall-normal move | 19,119 | 18,806 | 13,925 | 97,621 | 23.84% / 24.85% | 4.65% / 4.85% | 28,506 / 113,066 / 69,115 | +565 / -565 |
| Experiment | Reference-only contiguous wall-normal move | 19,119 | 18,806 | 13,925 | 97,621 | 23.83% / 24.84% | 4.65% / 4.85% | 28,502 / 113,070 / 69,119 | +561 / -561 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 5 / 0 · Reference-only fixed wall-normal move 5 / 0 · Reference-only contiguous wall-normal move 5 / 0.

### new-layouts / appearance · 23 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 2,368 | 2,368 | 1,176 | 2,603 | 38.68% / 40.03% | 19.95% / 20.82% | 1,547 / 3,849 / 1,056 | — |
| Experiment | Reference-only fixed wall-normal move | 2,368 | 2,368 | 1,176 | 2,603 | 38.68% / 40.03% | 19.95% / 20.82% | 1,547 / 3,849 / 1,056 | +0 / +0 |
| Experiment | Reference-only contiguous wall-normal move | 2,368 | 2,368 | 1,176 | 2,603 | 38.68% / 40.03% | 19.95% / 20.82% | 1,547 / 3,849 / 1,056 | +0 / +0 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 0 / 1 · Reference-only fixed wall-normal move 0 / 1 · Reference-only contiguous wall-normal move 0 / 1.

### new-layouts / ordinary · 23 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 2,207 | 2,207 | 1,094 | 2,647 | 37.08% / 38.33% | 14.55% / 15.18% | 1,491 / 3,905 / 1,156 | — |
| Experiment | Reference-only fixed wall-normal move | 2,207 | 2,207 | 1,094 | 2,647 | 38.07% / 39.37% | 14.97% / 15.62% | 1,531 / 3,865 / 1,116 | +40 / -40 |
| Experiment | Reference-only contiguous wall-normal move | 2,207 | 2,207 | 1,094 | 2,647 | 38.07% / 39.37% | 14.97% / 15.62% | 1,531 / 3,865 / 1,116 | +40 / -40 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 0 / 1 · Reference-only fixed wall-normal move 0 / 1 · Reference-only contiguous wall-normal move 0 / 1.

### noon / appearance · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 48,612 | 47,773 | 35,958 | 53,458 | 38.76% / 40.84% | 32.17% / 33.90% | 37,798 / 103,774 / 15,660 | — |
| Experiment | Reference-only fixed wall-normal move | 48,612 | 47,773 | 35,958 | 53,458 | 38.92% / 41.01% | 32.22% / 33.96% | 37,953 / 103,619 / 15,505 | +155 / -155 |
| Experiment | Reference-only contiguous wall-normal move | 48,612 | 47,773 | 35,958 | 53,458 | 38.90% / 40.99% | 32.22% / 33.96% | 37,937 / 103,635 / 15,521 | +139 / -139 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 2 / 0 · Reference-only fixed wall-normal move 2 / 0 · Reference-only contiguous wall-normal move 2 / 0.

### noon / ordinary · 100 views

| Role | Run | Grid offered | Oriented wall | Visible wall faces matched | Packed blocks | Strict / facade placement F1 | Strict / facade XYZ + ID F1 | Correct / missed / extra | Δ correct / extra |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | Baseline of the named input | 16,302 | 15,474 | 8,633 | 78,694 | 23.57% / 24.66% | 4.67% / 4.89% | 25,960 / 115,612 / 52,734 | — |
| Experiment | Reference-only fixed wall-normal move | 16,302 | 15,474 | 8,633 | 78,694 | 23.60% / 24.70% | 4.69% / 4.91% | 25,995 / 115,577 / 52,699 | +35 / -35 |
| Experiment | Reference-only contiguous wall-normal move | 16,302 | 15,474 | 8,633 | 78,694 | 23.60% / 24.69% | 4.69% / 4.91% | 25,992 / 115,580 / 52,702 | +32 / -32 |

Empty and unresolved exports by arm, respectively, Baseline of the named input 8 / 1 · Reference-only fixed wall-normal move 8 / 1 · Reference-only contiguous wall-normal move 8 / 1.
