# Base Selection

Scores are assigned by the orchestrator from the debate evidence; no script computed them (the quantitative metrics are hand-counted).

## Quantitative Scoring (50% weight)

| Metric | Weight | Variant 1 | Variant 2 |
|--------|--------|-----------|-----------|
| Requirement coverage (the 8 first-review blockers F1 to F8 re-checked, rows R1 to R9, five scenarios) | 0.30 | 0.95 | 0.45 |
| Internal consistency (claims that held up in Round 2) | 0.25 | 0.86 | 1.00 |
| Specificity ratio (cited lines per claim) | 0.15 | 0.90 | 0.85 |
| Dependency completeness (citations that resolved in precheck) | 0.15 | 0.85 | 0.80 |
| Section coverage | 0.15 | 1.00 | 0.60 |
| **quant_score** | | **0.91** | **0.74** |

## Qualitative Scoring (50% weight)

| Dimension | Variant 1 | Variant 2 |
|-----------|-----------|-----------|
| Completeness (5) | 4 | 2 |
| Correctness (5) | 4 | 4 |
| Structure (5) | 4 | 4 |
| Clarity (5) | 4 | 4 |
| Risk Coverage (5) | 3 | 1 |
| Invariant and Edge Case Coverage (5) | 2 | 1 |
| **Total (30)** | **21** | **16** |
| **qual_score** | **0.70** | **0.53** |

Edge case floor: both variants score at least 1 of 5, so both are eligible as base.

## Position-Bias Mitigation

Evaluated in input order and in reverse order; the two passes gave the same totals, so no re-evaluation was needed (0 disagreements).

## Combined Scoring

| Variant | Quant | Qual | Combined |
|---------|-------|------|----------|
| Variant 1 (analyzer, sonnet class) | 0.91 | 0.70 | 0.81 |
| Variant 2 (qa, haiku class) | 0.74 | 0.53 | 0.64 |

Margin 0.17 (above the 5% tiebreaker band); no tiebreaker applied.

## Selected Base: Variant 1 (reviewer 1 card, analyzer lens)

- Selection rationale: it verifies more of the plan against code and tests, finds five of the eight distinct plan defects, and its two blocking findings match Variant 2's.
- Strengths to preserve: the "what I checked" list, the verified line citations, the proof that the eight first-review blockers are fixed.
- Strengths to incorporate: Variant 2's fix directions for the two blockers (move the Task 6 CLI acceptance to Task 8, move the Task 19 notes acceptance to Task 21), its inventory-gap note (as a Note), and its Round 2 finding on Task 8's `-k` filter; the invariant probe items INV-001 to INV-005 and INV-010 as findings and INV-008, INV-009, INV-011 to INV-014 as Notes.
