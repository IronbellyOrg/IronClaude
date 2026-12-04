# Base Selection (Step 3)

Scored by the orchestrator (the `debate-orchestrator` role) from the three variants and the debate record. Limitation stated up front: the position-bias dual pass was not run as two separate agent passes; the six dimension subtotals were scored once, in input order, and the 10 point margin below makes an order effect immaterial.

## Quantitative Scoring (50% weight)

Source requirements for RC are the 15 content diff points C-001 to C-015 (the topics the debate found worth deciding). A variant "matches" a point when its card raises the defect with a correct direction.

| Metric | Weight | Variant 1 | Variant 2 | Variant 3 |
|--------|--------|-----------|-----------|-----------|
| Requirement coverage (RC) | 0.30 | 0.40 (6 of 15: C-001, C-002, C-004, C-009, C-014, C-015) | 0.27 (4 of 15: C-003, C-008, C-013, and the missing-start half of C-001) | 0.73 (11 of 15: C-002, C-003 in part, C-004, C-005, C-006, C-007, C-008 in part, C-010, C-011, C-012, C-015) |
| Internal consistency (IC) | 0.25 | 0.93 (one claim contradicted by the debate: "no test pins lines 292-293") | 0.88 (two: Tasks 7 and 9 called sound) | 0.95 (one: the prediction that the Task 6 stop branch is reached) |
| Specificity ratio (SR) | 0.15 | 0.95 | 0.93 | 0.96 |
| Dependency completeness (DC) | 0.15 | 1.00 | 1.00 | 1.00 |
| Section coverage (SC) | 0.15 | 0.60 (3 of 5) | 1.00 (5 of 5) | 0.80 (4 of 5) |
| **quant_score** | | **0.735** | **0.740** | **0.872** |

## Qualitative Scoring (50% weight)

Binary criteria met out of 5 per dimension, each with a cited basis in the card or the debate record.

| Dimension | Variant 1 | Variant 2 | Variant 3 |
|-----------|-----------|-----------|-----------|
| Completeness | 4 | 3 | 5 |
| Correctness | 4 (one false clearance) | 3 (two false clearances, one over-grade) | 4 (one wrong prediction, one under-grade of X-003) |
| Structure | 4 | 5 | 4 |
| Clarity | 4 | 4 | 4 |
| Risk coverage | 4 | 3 | 5 |
| Invariant and edge-case coverage | 4 | 2 | 4 |
| **Total of 30** | **24** | **20** | **26** |
| **qual_score** | **0.800** | **0.667** | **0.867** |

Edge-case floor (at least 1 of 5): all three variants pass.

## Combined Scoring

| Variant | Quant (x0.5) | Qual (x0.5) | Combined |
|---------|--------------|-------------|----------|
| Variant 3 (opus:refactorer) | 0.436 | 0.433 | **0.869** |
| Variant 1 (sonnet:analyzer) | 0.368 | 0.400 | 0.768 |
| Variant 2 (haiku:qa) | 0.370 | 0.333 | 0.703 |

Margin between first and second: 10.1 points. No tiebreaker applied.

## Selected Base: Variant 3 (opus:refactorer)

- Rationale: highest coverage of the debated defects, the most Blocking defects confirmed unanimously after Round 2 (C-006, C-007), and the only card with dependency and rule-text findings.
- Strengths to preserve: the findings table with citations, the "checked and found sound" list, the advisory correctness-gap table.
- Strengths to incorporate from Variant 1: the fixture evidence for C-001 (captured-task-list.json:38,40 against captured-worker-show-3.json:27), the full fix for C-002 (exclude kept copies from every fallback and compare `kept_dispatch` in `_rule_finished`), C-004, C-009, C-014.
- Strengths to incorporate from Variant 2: C-003 (the parse check enforces nothing), X-003 (the missing-start branch), the C-008 wording point, C-013.
- Added from the invariant probe: INV-001 to INV-009 (graded by the review severity rule).
