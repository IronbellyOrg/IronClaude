# Base Selection (second review)

Variants: Variant 1 = reviewer 1 card (analyzer persona, haiku class); Variant 2 = reviewer 2 card (qa persona, opus class). Scores are estimates built from the debate record and two independent judge passes (`scores_estimated: true`). Keys: P = the plan; S = its `source.md`; R = `merged-requirements.md`.

## Quantitative Scoring (50% weight)

Definitions adapted to review cards. RC: share of the 11 consensus findings graded Blocking or Medium after the debate (C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-010, C-011, C-012, X-001) that the card raised in its own findings table. IC: 1 minus the share of the card's finding rows that the debate retracted or re-graded.

| Metric | Weight | Variant 1 | Variant 2 | Computation |
|---|---|---|---|---|
| Requirement coverage (RC) | 0.30 | 0.2727 | 0.9091 | V1 raised 3 of 11 (C-001, C-002, X-001); V2 raised 10 of 11 (all but C-001, which it only confirmed as T1 finding G1) |
| Internal consistency (IC) | 0.25 | 1.0000 | 0.6429 | V1: 0 of 3 rows re-graded; V2: 5 of 14 rows re-graded or dropped (rows 1, 7, 8, 9, 13) |
| Specificity ratio (SR) | 0.15 | 0.9500 | 0.9500 | estimated; both cards cite a line and quote text for almost every row |
| Dependency completeness (DC) | 0.15 | 1.0000 | 0.9700 | calibrators: V1 no citation failed; V2 two small drifts (rows 3 and 5), form only |
| Section coverage (SC) | 0.15 | 1.0000 | 1.0000 | 5 top-level sections each |
| **quant_score** | | **0.7743** | **0.8715** | (RC x 0.30) + (IC x 0.25) + (SR x 0.15) + (DC x 0.15) + (SC x 0.15) |

## Qualitative Scoring (50% weight) - Additive Binary Rubric

Two independent judge agents (sonnet class, neither an advocate class) scored the 30 criteria with Claim-Evidence-Verdict rows: `qual-pass1.md` (order Variant 1, Variant 2) and `qual-pass2.md` (order Variant 2, Variant 1). Of 60 criterion-variant verdicts, 51 agreed and 9 disagreed; the 9 are resolved below.

### Dimension subtotals after resolution (out of 5)

| Dimension | Variant 1 | Variant 2 |
|---|---|---|
| Completeness | 3 | 4 |
| Correctness | 4 | 4 |
| Structure | 5 | 5 |
| Clarity | 4 | 4 |
| Risk Coverage | 3 | 4 |
| Invariant & Edge Case Coverage | 2 | 3 |
| **Total (out of 30)** | **21** | **24** |

Pass 1 totals: V1 21, V2 24. Pass 2 totals: V1 21, V2 25. Resolved totals: V1 21, V2 24. qual_score: V1 0.7000, V2 0.8000.

### Edge Case Floor Check

Invariant & Edge Case Coverage: V1 2 of 5, V2 3 of 5. Both are at or above the floor of 1 of 5, so both are eligible as base.

## Position-Bias Mitigation

| Criterion | Variant | Pass 1 | Pass 2 | Final | Reason |
|---|---|---|---|---|---|
| C3 (dependencies and prerequisites) | V1 | MET | NOT MET | MET | finding 3 names a prerequisite Task 14 needs from Task 1 (the baseline); the criterion is not limited to Depends-on links |
| C4 (each finding has a fix and a way to verify) | V1 | NOT MET | MET | NOT MET | finding 3 gives a fix and no check ("Record initial tracked differences and content hashes") |
| C4 | V2 | NOT MET | MET | NOT MET | rows 1, 3, 6, 8, 10, 11 and 12 give a fix and no check |
| R1 (no factual errors; retracted or re-graded claims count against) | V1 | NOT MET | MET | NOT MET | G4 "confirmed as Note" was re-graded to Medium (C-010); pass 2 did not count the re-grade |
| R4 (no internal contradictions) | V1 | MET | NOT MET | MET | pass 2 counted debate re-grades here; R1 already counts them, so R4 asks only whether the card contradicts itself; it does not |
| R4 | V2 | MET | NOT MET | MET | same reading; the card's verdict lines match its rows |
| K3 (failure modes and recovery) | V1 | MET | NOT MET | MET | finding 3 states a false-failure mode with a recovery fix |
| K5 (a way to detect each risk) | V1 | NOT MET | MET | NOT MET | finding 3 names no detecting check |
| K5 | V2 | NOT MET | MET | NOT MET | rows 1, 3, 6, 8, 10, 11 and 12 name no detecting check |

## Combined Scoring

| Variant | quant_score | qual_score | variant_score = 0.5 x quant + 0.5 x qual |
|---|---|---|---|
| Variant 1 (haiku, analyzer) | 0.7743 | 0.7000 | **0.7371** |
| Variant 2 (opus, qa) | 0.8715 | 0.8000 | **0.8357** |

Margin 0.0986, larger than the 5% tiebreaker band. No tiebreaker needed.

## Selected Base

**Variant 2 (reviewer 2 card, opus class, qa persona).** It raised 10 of the 11 consensus findings that matter; Variant 1 raised 3. Variant 1 contributes the sharper statement of X-001 (the negative test contradicts the classifier, with S:260), the tracked-file baseline finding C-001, and the single overall verdict line.

## Gate

The convergence gate is BLOCKED_BY_INVARIANTS: three HIGH invariant findings are unaddressed (INV-003, INV-010, INV-011). Debate convergence is 22 of 23 (0.9565) after round 2; round 3 is not run at depth standard. The adversarial status is `partial`.
