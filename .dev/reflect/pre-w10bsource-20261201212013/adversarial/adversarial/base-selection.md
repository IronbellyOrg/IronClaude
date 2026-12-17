# Base Selection Report

Variants: Variant 1 = reviewer-1-card (analyzer, haiku-class alias); Variant 2 = reviewer-2-card (qa, opus-class alias).
"Requirements" for this comparison = the 12 deduplicated defect rows of the debate (C-001 to C-011 plus U-005), since the cards audit a plan rather than implement a spec.

## Quantitative Scoring (50% weight)

| Metric | Weight | Variant 1 | Variant 2 | Computation |
|---|---|---|---|---|
| Requirement coverage (RC) | 0.30 | 0.667 | 0.917 | rows addressed / 12. V1 addresses C-001..C-008 (8; C-007 by refutation). V2 addresses all but C-008 (11; C-005, C-006, C-007 through its T1 check) |
| Internal consistency (IC) | 0.25 | 0.96 | 1.00 | 1 - contradictions/claims. V1: R1-2 grades Blocking while stating "This is a conditional defect" (1 of ~25 claims). V2: none found |
| Specificity ratio (SR) | 0.15 | 0.90 | 0.92 | concrete file:line statements / substantive statements |
| Dependency completeness (DC) | 0.15 | 1.00 | 1.00 | every file:line spot-checked resolves (V2's open-decisions.md:342 checked by Grep; setup.md:634, 656, 657, 660, 679, 706, 739 and fu1.md:16-18, 150, 152 read) |
| Section coverage (SC) | 0.15 | 1.00 | 1.00 | both: verdict, findings, T1 check, what was checked, self-report |
| **quant_score** | | **0.875** | **0.963** | (RC×0.30)+(IC×0.25)+(SR×0.15)+(DC×0.15)+(SC×0.15) |

## Qualitative Scoring (50% weight), Additive Binary Rubric (CEV per criterion, summarized)

| Dimension | Variant 1 | Variant 2 | Decisive evidence |
|---|---|---|---|
| Completeness (5) | 3 | 5 | V1 misses the date-only timestamp, the unread `enabled` claim, the dropped no-commit constraint and the constraint-list paraphrase; V2 misses only the raw-argv print (C-008) |
| Correctness (5) | 3 | 4 | V1: R1-2 Blocking contradicts the conditional rule; R1-4 Missing is defeated by orchestrator fact (d). V2: Note grade on T1-F4 and Medium on R2-7 conflict with the definition's "wrong check used as an acceptance check blocks" sentence |
| Structure (5) | 4 | 5 | V2 separates grade, runbook basis and consequence per finding |
| Clarity (5) | 4 | 5 | V2 marks every inference [INFERRED] and lists what it did not check |
| Risk Coverage (5) | 4 | 3 | V1 alone sees the safety boundary breach (C-008); V2 grades both acceptance-check defects below the definition |
| Invariant & Edge Case Coverage (5) | 3 | 4 | V2 covers the zero/three-token edge case and the moving-ref edge case explicitly; V1 covers them too but grades them as unconditional |
| **Total / 30** | **21** | **26** | |
| **qual_score** | **0.700** | **0.867** | |

Edge-case floor (>= 1/5): both pass.

## Position-Bias Mitigation

| Pass | Order | Leader |
|---|---|---|
| 1 | V1, V2 | V2 |
| 2 | V2, V1 | V2 |

Both passes agree; no re-evaluation needed.

## Combined Scoring

| Variant | quant (×0.5) | qual (×0.5) | Combined |
|---|---|---|---|
| Variant 1 | 0.438 | 0.350 | **0.788** |
| Variant 2 | 0.482 | 0.433 | **0.915** |

Margin 0.127 (more than 5%); no tiebreaker needed. Calibrated confidence agrees in direction (V1 C 0.73, V2 C 0.78).

## Selected Base: Variant 2 (opus-class:qa)

### Selection Rationale
Variant 2 covers 11 of the 12 deduplicated defect rows, is internally consistent, and its grades already follow the conditional-defect rule. Its two grading errors (R2-7 and its Note on T1-F4) are single-cell corrections taken from Variant 1.

### Strengths to Preserve from Base
- R2-1 framing and runbook basis (setup.md:634, 656, 657, 660).
- R2-2, R2-4, R2-5, R2-8 as written.
- The [INFERRED] markers and the "not checked" list.

### Strengths to Incorporate from Non-Base Variant
- R1-3 (Safety): the raw argv read prints the `--settings` JSON the plan forbids printing (only Variant 1 found it).
- R1-6 and R1-5 grades (Blocking, Decision: wrong check used as an acceptance check).
- R1-7 grade (Note) for the false grep evidence at source.md:80.
