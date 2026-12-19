# Base Selection (reflect-2)

Judge: the orchestrator session (not one of the three debaters). Scores below are the quantitative layer from `quant-scores.json` (script `adv_quant_949_r2.py`, deterministic) and a 30-criterion qualitative rubric scored by two passes (input order V1, V2, V3; reverse order V3, V2, V1). Both passes agreed on every total, so no re-evaluation was needed.

| Variant | quant (0.50) | qual /30 | qual score (0.50) | combined |
|---|---|---|---|---|
| V1 (reviewer-1, analyzer, sonnet class) | 0.8375 | 22 | 0.7333 | 0.7854 |
| V2 (reviewer-2, qa, haiku class) | 0.9491 | 26 | 0.8667 | 0.9079 |
| V3 (reviewer-3, refactorer, sonnet class) | 0.9458 | 26 | 0.8667 | 0.9062 |

Rubric notes (Claim-Evidence-Verdict): V1 loses on Completeness (missed C-006 and C-007), Correctness (R1-F3 "cannot pass" overstated; verdict count "four defects" against five rows) and Structure. V2 gains on Correctness (the only card with the null-key defect, verified at orca_worktree.py:549,745), Clarity and Risk coverage; loses on grading INV-015 above its evidence and on weaker coverage of Medium items. V3 gains on Completeness (17 of 18 points) and Risk coverage; loses on Correctness (missed C-007; R3-F3 overreach on Task 6) and on one over-long structure. Edge-case floor (at least 1 of 5 on Invariant and Edge Case Coverage): all three pass.

Top two within 5 percent (0.9079 against 0.9062): tiebreaker level 1, debate performance (points won in Round 1 and 2): V2 7 (C-003, C-005, C-007, C-008, X-001, X-002, X-006), V3 6 (C-009, C-011, C-012, C-014, C-015, X-004), V1 3 (C-001, C-002, C-004, shared).

Base: **V2** (reviewer-2 qa card). V3's Medium findings (C-012, C-014, C-015) and V1's wording corrections are merged in per `refactor-plan.md`.
