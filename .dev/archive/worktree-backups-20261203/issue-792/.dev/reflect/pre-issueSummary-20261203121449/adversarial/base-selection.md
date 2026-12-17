# Base Selection

Scores are orchestrator estimates over two review cards (not long documents); the metrics that need a source requirement list use the findings that the debate confirmed as real (5 real: C-001, C-002, C-003, C-005, C-006).

## Quantitative Scoring (50% weight)
| Metric | Weight | Variant 1 | Variant 2 |
|---|---|---|---|
| Requirement coverage (confirmed real findings present) | 0.30 | 2/5 = 0.40 | 3/5 = 0.60 |
| Internal consistency | 0.25 | 0.90 (N2 coverage cite points to a path that does not exist) | 1.00 |
| Specificity ratio | 0.15 | 0.85 | 0.95 |
| Dependency completeness | 0.15 | 0.80 | 1.00 |
| Section coverage | 0.15 | 0.90 | 1.00 |
| quant_score | | 0.69 | 0.84 |

## Qualitative Scoring (50% weight)
Dimension subtotals (of 5): Completeness V1 3 / V2 4; Correctness V1 4 / V2 5; Structure V1 4 / V2 4; Clarity V1 4 / V2 5; Risk coverage V1 2 / V2 4; Invariant and edge-case coverage V1 2 / V2 4. Totals V1 19/30 = 0.63, V2 26/30 = 0.87. Edge-case floor (>= 1/5): both eligible.
Position-bias check: both orders give the same ranking (no criterion flipped the total).

## Combined Scoring
variant_score = 0.5 x quant + 0.5 x qual: V1 = 0.66, V2 = 0.855. Margin 19.5 points, above the 5% tiebreak band; no tiebreaker.

## Selected Base: Variant 2 (reviewer 2, qa)
Selection rationale: higher evidence density (every claim cites a line the orchestrator re-read), carries the highest-impact defect (report host), and lists test-impact checks it found sound.
Strengths to preserve: F1 (report host), F2 (side effect on test helper), F3 (edge-case rows), the "found sound" list.
Strengths to incorporate from variant 1: C-001 (commit exception, narrowed through the `body_text` first line), C-002 (acceptance bullet conflict).
