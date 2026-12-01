# Base Selection

Variants: Variant 1 = reviewer 1 card (analyzer persona, haiku class); Variant 2 = reviewer 2 card (qa persona, opus class). Scores are estimates built from the debate record and two independent judge passes (`scores_estimated: true`): the quantitative metrics below were counted by the orchestrator from the cards and the debate outcome (`consensus-after-round2.md`), not by a script.

## Quantitative Scoring (50% weight)

Definitions adapted to review cards. RC: share of the 18 consensus findings graded Blocking or Medium after the debate (C-001 to C-013 except C-014, C-015 to C-017, X-001, X-002) that the card raised. IC: 1 minus the share of the card's finding rows that the debate retracted or re-graded. SR: concrete statements (line citations, quoted text, named files) over concrete plus vague statements. DC: citations that the two blind calibrators could resolve over all citations checked. SC: top-level sections over the maximum across variants.

| Metric | Weight | Variant 1 | Variant 2 | Computation |
|---|---|---|---|---|
| Requirement coverage (RC) | 0.30 | 0.5000 | 0.9444 | V1 raised 9 of 18 (C-001, C-002, C-003, C-004, C-007, C-008, C-009, X-001, X-002); V2 raised 17 of 18 (all but C-004) |
| Internal consistency (IC) | 0.25 | 0.6667 | 0.8000 | V1: 3 of 9 rows retracted or re-graded (rows 2, 5, 9); V2: 3 of 15 (rows 11, 13, 14) |
| Specificity ratio (SR) | 0.15 | 0.9400 | 0.9600 | estimated; both cards cite a line and quote text for almost every row |
| Dependency completeness (DC) | 0.15 | 1.0000 | 1.0000 | both calibrators: no citation failed to verify (two clipped quotes in V2, form only) |
| Section coverage (SC) | 0.15 | 1.0000 | 1.0000 | 5 top-level sections each (Findings, Coverage verdict, Confirmed T1 findings, Notes, Calibration) |
| **quant_score** | | **0.7577** | **0.9273** | (RC x 0.30) + (IC x 0.25) + (SR x 0.15) + (DC x 0.15) + (SC x 0.15) |

## Qualitative Scoring (50% weight) — Additive Binary Rubric

Two independent judge agents (sonnet class, a class that was neither advocate) scored the 30 criteria with Claim-Evidence-Verdict rows: `qual-pass1.md` (order Variant 1, Variant 2) and `qual-pass2.md` (order Variant 2, Variant 1). The 60 criterion-variant verdicts agree on 53; the 7 disagreements are resolved below.

### Dimension subtotals after resolution (out of 5)

| Dimension | Variant 1 | Variant 2 |
|---|---|---|
| Completeness | 3 | 4 |
| Correctness | 4 | 4 |
| Structure | 5 | 5 |
| Clarity | 4 | 4 |
| Risk Coverage | 4 | 4 |
| Invariant & Edge Case Coverage | 3 | 5 |
| **Total (out of 30)** | **23** | **26** |

Pass 1 totals: V1 23, V2 26. Pass 2 totals: V1 22, V2 26. Resolved totals: V1 23, V2 26. qual_score: V1 0.7667, V2 0.8667.

### Edge Case Floor Check

Invariant & Edge Case Coverage: V1 3 of 5, V2 5 of 5. Both are at or above the floor of 1 of 5, so both are eligible as base.

## Position-Bias Mitigation

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final | Reason |
|---|---|---|---|---|---|---|
| C4 (each finding has a fix and a way to verify) | V1 | NOT MET | MET | no | NOT MET | pass 1 names rows 2, 6 and 9 with a fix but no check; "Fix column exists" does not show a way to verify |
| C4 | V2 | NOT MET | MET | no | NOT MET | pass 1 names rows 7, 9, 11 and 14 with no check |
| R4 (no internal contradictions) | V1 | MET | NOT MET | no | MET | pass 2 counted debate re-grades, which belong to R1; R4 asks about contradictions inside the card, and the card's verdict matches its five Blocking rows |
| R4 | V2 | MET | NOT MET | no | MET | same reason; row 5 states its own re-grade |
| E1 (collection boundaries) | V1 | MET | NOT MET | no | MET | finding 4 covers an empty search result ("before treating zero hits as zero claims") and a cap-reached search |
| E1 | V2 | MET | NOT MET | no | MET | row 12 covers a raw page over 1000 KB (maximum size) |
| K5 (a validation mechanism for each risk) | V2 | NOT MET | MET | no | NOT MET | the criterion says each risk; rows 3, 7, 9 and 14 name no detection check |

Disagreements found: 7 of 60 criterion-variant verdicts. Verdicts changed from pass 1: 0. Verdicts changed from pass 2: 7 (the final equals pass 1 on every disagreement). This is the orchestrator's judgement, recorded so it can be challenged: pass 2 counted debate re-grades under R4 (which asks about contradictions inside the card; re-grades belong to R1, which both passes scored NOT MET for both cards), overlooked the empty-result and maximum-size cases that the two cards do contain (E1), and read "each" loosely for C4 and K5. Had pass 2 been followed on all 7, the totals would be V1 22 and V2 26 and the selected base would not change.

## Combined Scoring

| Variant | quant (50%) | qual (50%) | Final score |
|---|---|---|---|
| Variant 1 (reviewer 1, analyzer, haiku) | 0.7577 | 0.7667 | **0.7622** |
| Variant 2 (reviewer 2, qa, opus) | 0.9273 | 0.8667 | **0.8970** |

Margin: 13.5 percentage points. The tiebreaker (top two within 5 percent) does not apply. Tiebreaker applied: No.

## Selected Base: Variant 2 (opus:qa, reviewer 2 card)

**Selection rationale.** Variant 2 raised 17 of the 18 findings the debate kept; its debated mistakes (the edit-history finding, two under-graded rows) were small and conceded; its edge-case coverage is 5 of 5. Variant 1's one unique, load-bearing finding (C-004, the first-commit clock start) is not in Variant 2 and must be merged in.

**Strengths to preserve (from the base).** The 15-row findings table with an evidence column and a fix per row; the coverage verdict that walks the matrix rows; the notes on what was and was not verified (pytest collection, hook limits).

**Strengths to incorporate (from Variant 1 and from the debate).**
1. C-004: V1 finding 8, the clock-start inputs (first-commit acquisition, start recomputed after transcripts), Blocking (Missing).
2. S-002: V1's overall verdict line (FAIL) and the count of blocking findings.
3. C-001: V1's grade label Blocking (Decision) for the scope check (V2's baseline-list fix is kept).
4. X-003 and C-014: V1's position that resume support is not required, and the debate's withdrawal of the edit-history finding.
5. C-018: V1's note on the tracked `docs/` write, graded Note, with the invariant probe's refutation that a baseline list covers it (INV-001 b).
6. The grade changes the debate settled (C-016 and C-017 to Blocking; X-001 to Blocking (Missing); X-002 to Medium; C-003 narrowed) and the 15 unaddressed invariant findings of the probe, listed as a separate section because they were not debated.
