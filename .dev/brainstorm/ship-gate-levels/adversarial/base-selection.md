# Base Selection (quick depth, inline scoring)

Not the full 30-criterion, dual-pass rubric: depth quick, so one pass with the evidence cited below.

## Quantitative (50%)
| Metric | V1 | V2 |
|---|---|---|
| Requirement coverage (recommendation, observations, confinement, tests, files, UNVERIFIED) | 1.00 | 1.00 |
| Internal consistency | 0.95 | 0.90 (`guard_ready` import rule unresolved) |
| Specificity | 0.85 | 0.85 |
| Dependency completeness | 0.85 | 0.80 |
| Section coverage | 0.95 | 1.00 |
| quant_score | 0.92 | 0.91 |

## Qualitative (50%) summary
V1 verified more of the guard grid first-hand and kept the change small. V2 gave the better statement of what a runtime check can and cannot prove, and the L2 observation. Edge-case floor met by both.
qual_score: V1 0.78, V2 0.76.

## Combined
V1 0.85, V2 0.84. Margin about 1%, under 5%, so the tiebreaker applies.
- Level 1, debate points won: V1 2 (C-002, C-005), V2 3 (C-003, C-004, X-001). V2 wins the tiebreaker.

## Selected Base: Variant 2 (sonnet:analyzer), by tiebreaker only
The base only fixes the document structure. The merge applies the scoring matrix, so the content decision on C-002 follows the matrix (V1 wins):
- Drop from the base: `guard_ready`, `level_guard_absent`, the hash pin, the new audit reason.
- Keep from the base: second check after `_revalidate`, L2 observation, limit statement, per-level tests of the coupling.
- Incorporate from V1: the unconditional "Full Submit never open" and subset test, and the verified guard-grid facts.
