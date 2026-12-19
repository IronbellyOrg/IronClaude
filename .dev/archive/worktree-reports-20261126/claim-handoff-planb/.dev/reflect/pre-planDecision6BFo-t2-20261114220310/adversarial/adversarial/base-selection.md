# Base Selection (hybrid 50/50, dual pass)

Valid distinct findings (CONFIRMED or PARTIAL) = 15 (M1-M9, M12-M17). Rejected = 2 (M10, M11).

## Quantitative (0.50)
| Metric | V1 | V2 | V3 |
|---|---|---|---|
| Coverage of valid findings | 4/15 = 0.27 | 4/15 = 0.27 | 9/15 = 0.60 |
| Precision (valid / raised) | 4/6 = 0.67 | 4/4 = 1.00 | 9/9 = 1.00 |
| Severity accuracy (grade equals ruling) | 4/6 | 1/4 | 8/9 |
| Quant score (mean of the three) | 0.54 | 0.52 | 0.83 |

## Qualitative (0.50): 30-criterion rubric, orchestrator estimate, both passes (A,B,C then C,B,A) agreed
| Dimension (of 5) | V1 | V2 | V3 |
|---|---|---|---|
| Completeness | 3 | 2 | 4 |
| Correctness | 3 | 2 | 5 |
| Structure | 3 | 3 | 4 |
| Clarity | 4 | 4 | 4 |
| Risk coverage | 2 | 3 | 4 |
| Invariant and edge-case | 2 | 3 | 4 |
| Total / 30 | 17 = 0.57 | 17 = 0.57 | 25 = 0.83 |
Edge-case floor (1/5): all three pass.

## Combined
V1 = 0.55, V2 = 0.54, V3 = 0.83. Margin over second place far above 5%; no tiebreaker.

**Base: V3 (opus:refactorer).** Caveat: the qualitative layer is an orchestrator judgment, not an independent second model.
