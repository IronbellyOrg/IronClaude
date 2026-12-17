# Base Selection Report

Variants: V1 = reviewer-1 (analyzer, sonnet class, C 0.78); V2 = reviewer-2 (qa, haiku class, C 0.81); V3 = reviewer-3 (refactorer, opus class, C 0.83).

"Requirements" for coverage are the 22 items the orchestrator verified against the code and plan: the 5 first-review blocker checks plus the 17 confirmed findings (B1, QA-01, N-04, M1, M2, M3, M4, N-02/N4, N-03, N-05, N-06, N-07/N3, N1, N2, N5, N6, N7). Rejected items (N-01, N8, QA-02 as a plan finding) do not count toward coverage.

## Quantitative Scoring (50% weight)

| Metric | Weight | V1 | V2 | V3 |
|---|---|---|---|---|
| requirement_coverage | 0.30 | 0.50 (11/22) | 0.27 (6/22) | 0.77 (17/22) |
| internal_consistency | 0.25 | 0.90 (N-01 hedges between Medium and escalation; "no defect" on M2 contradicted by the code) | 0.88 (QA-01 MEDIUM in table, Blocking in text) | 1.00 |
| specificity_ratio | 0.15 | 0.90 | 0.85 | 0.95 |
| dependency_completeness | 0.15 | 0.85 (calibrator: 3 github.py citations and predicates.py:403 off) | 0.90 | 0.91 (21/23 citations exact) |
| section_coverage | 0.15 | 1.00 | 1.00 | 1.00 |
| **quant_score** | | **0.785** | **0.713** | **0.910** |

## Qualitative Scoring (50% weight), additive binary rubric (30 criteria, CEV)

| Dimension | V1 | V2 | V3 | Key evidence |
|---|---|---|---|---|
| Completeness | 4/5 | 2/5 | 5/5 | V2 raises one plan finding; V3 covers dependencies, file ownership and executor rules (variant-3:62). |
| Correctness | 2/5 | 4/5 | 5/5 | V1: verdict PASS wrong (B1 and QA-01 hold); N-01 contradicts FR-005 (merged-requirements.md:182); M2 "no defect" contradicted by cycle.py:1402-1405. V2: grade inconsistency. V3: two citation offsets only. |
| Structure | 4/5 | 4/5 | 4/5 | All separate verification from new findings. |
| Clarity | 4/5 | 3/5 | 4/5 | V2 grade conflict (variant-2:34). |
| Risk Coverage | 4/5 | 2/5 | 5/5 | V3 M1 (floor), M2 (race), M3 (status gap). |
| Invariant & Edge Case Coverage | 3/5 | 2/5 | 4/5 | All >= 1/5: edge-case floor met by every variant. |
| **qual_score** | **21/30 = 0.700** | **17/30 = 0.567** | **27/30 = 0.900** | |

## Position-Bias Mitigation

Pass 1 in order V1, V2, V3 and pass 2 in order V3, V2, V1 gave the same MET/NOT MET answers except V1 Correctness criterion "verdict follows from findings" (pass 1 MET, pass 2 NOT MET). Re-evaluated with the explicit comparison: NOT MET, because V1 missed two acceptance collisions that decide the verdict. Disagreements re-evaluated: 1. Final verdicts changed: 1.

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | Combined | Calibration C | Weighted (Combined x C) |
|---|---|---|---|---|---|
| V1 | 0.393 | 0.350 | 0.743 | 0.78 | 0.579 |
| V2 | 0.357 | 0.283 | 0.640 | 0.81 | 0.518 |
| V3 | 0.455 | 0.450 | **0.905** | 0.83 | **0.751** |

Margin V3 over V1: 0.162 combined (well above the 5% tiebreak threshold). Tiebreaker applied: No.

## Selected Base: Variant 3 (reviewer-3, refactorer)

### Selection Rationale

V3 has the highest coverage, the highest calibration, and its blocking finding B1 survived verification: plan:23 forbids role data on disk "ever", plan:246 requires role-holder ids in the first-run report, and first_run.py:224-225 with :240 writes that report to `config.state_dir`; `/sc:implement` blocks on a quoted constraint breach (sc-implement-protocol/SKILL.md:106, refs/qa.md:52, :61). Its M1 and M2 were confirmed in the code (conftest.py:1137-1143, cycle.py:1402-1405).

### Strengths to Preserve from Base

1. B1 with its executor-rule grounding.
2. M1 to M4 and the N1 to N7 notes, with grades adjusted by the debate.

### Strengths to Incorporate from Non-Base Variants

1. From V2: QA-01 (Task 11's grep at plan:234 cannot pass before Task 12 edits first_run.py:242-245), graded BLOCKING (Decision).
2. From V1: N-04 (`now` clash), N-03, N-05, N-06; N-02 merged with V3 N4.
3. From V2: QA-02 kept as a coverage-matrix Note (not a plan defect).
