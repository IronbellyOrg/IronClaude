# Base Selection Report

Scores are orchestrator-computed from the three cards and the re-Read evidence; they are estimates, not measurements. Requirement coverage here means the share of the 16 merged findings a card raised.

## Quantitative Scoring (50% weight)

| Metric | Weight | V1 (analyzer) | V2 (qa) | V3 (refactorer) |
|--------|--------|---------------|---------|-----------------|
| requirement_coverage | 0.30 | 0.63 (10 of 16) | 0.44 (7 of 16) | 0.25 (4 of 16) |
| internal_consistency | 0.25 | 0.95 | 0.85 (labels vs severity column disagree on F2, F4, F6) | 0.90 (F2 labelled Blocking while calling the change safe) |
| specificity_ratio | 0.15 | 0.95 | 0.80 | 0.95 |
| dependency_completeness | 0.15 | 0.95 (two source line cites wrong) | 0.95 | 0.98 |
| section_coverage | 0.15 | 1.00 | 0.85 | 0.70 |
| **quant_score** | | **0.862** | **0.735** | **0.707** |

## Qualitative Scoring (50% weight), 30-criterion rubric (6 dimensions x 5)

| Dimension | V1 | V2 | V3 |
|-----------|----|----|----|
| Completeness | 4/5 | 4/5 | 2/5 |
| Correctness | 4/5 | 3/5 | 5/5 |
| Structure | 4/5 | 3/5 | 4/5 |
| Clarity | 4/5 | 3/5 | 4/5 |
| Risk Coverage | 3/5 | 3/5 | 2/5 |
| Invariant and Edge Case Coverage | 3/5 | 3/5 | 1/5 |
| **qual_score** | **22/30 = 0.733** | **19/30 = 0.633** | **18/30 = 0.600** |

Evidence (abbreviated CEV): V1 covers the dry-run path, Task 9 rules and the seen_status pruning with file:line; V2 uniquely covers acceptance-check realism and the test inventory; V3 is the most accurate per cite but covers only Tasks 4 and 8. Edge-case floor (at least 1/5): all three pass (V3 at the floor).

## Position-Bias Mitigation
Pass 1 (order V1, V2, V3) and pass 2 (reverse) gave the same ranking and the same dimension scores; disagreements re-evaluated: 0; verdicts changed: 0.

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | Final Score |
|---------|---------------|--------------|-------------|
| V1 | 0.431 | 0.367 | **0.797** |
| V2 | 0.368 | 0.317 | 0.684 |
| V3 | 0.354 | 0.300 | 0.654 |

Margin V1 over V2: 11.3 points (above the 5% tiebreak threshold). Tiebreaker applied: No.

## Selected Base: Variant 1 (reviewer-1 card)

### Selection Rationale
It has the widest coverage and consistent labels. Its two wrong source line cites are corrected in the merge.

### Strengths to Preserve from Base
1. F1(a), F2, F4, F5, F8 and the seen_status advisory.
2. The "grounding" and "not verified" lists.

### Strengths to Incorporate from Non-Base Variants
1. V2: byte-identical dispatch.json (F2), test inventory gaps (F4), operation-id prerequisite (F6), coverage matrix (F1).
2. V3: damaged-store migration (F1), `_examine` reader (F2), full Task 4 test-edit list (F3), line-cite notes.
