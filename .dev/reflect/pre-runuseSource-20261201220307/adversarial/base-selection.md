# Base Selection

Judge: the orchestrator (sonnet class), which differs from the debaters (opus and haiku classes). Evaluator is one model, so the scores below are judgments, not independent measurements.

## Quantitative Scoring (50% weight)

"Requirements" for a review card are the elements the brief required: persona and model header, findings table with grade and tag columns, a verdict on each assigned T1 claim, a Checked section, a Risks section, and a self-confidence value (6 elements).

| Metric | Weight | Variant 1 | Variant 2 | Computation |
|---|---|---|---|---|
| Requirement coverage (RC) | 0.30 | 1.000 | 1.000 | 6 of 6 elements in each card (variant 1 answers C-01 to C-04, variant 2 answers C-05 to C-10) |
| Internal consistency (IC) | 0.25 | 0.857 | 0.875 | 1 - unsupported claims / claims. Variant 1: 2 of 14 (F1's "Observation contains serve" is false: the word is "observe", not "Observation"; F5's contradiction was withdrawn by both advocates). Variant 2: 1 of 8 (F2 is placed in the review's own matrix, not in the plan) |
| Specificity ratio (SR) | 0.15 | 0.950 | 0.930 | Concrete statements (file:line, exact strings) over concrete plus vague; variant 2's F2 lists clauses without ids |
| Dependency completeness (DC) | 0.15 | 0.950 | 0.980 | Resolved references over references; the blind calibrator confirmed variant 1's citations except that it cites "plan/source.md" loosely, and confirmed all of variant 2's |
| Section coverage (SC) | 0.15 | 1.000 | 1.000 | 5 H2 sections each |

quant_score variant 1 = 0.30×1.000 + 0.25×0.857 + 0.15×0.950 + 0.15×0.950 + 0.15×1.000 = 0.9493.
quant_score variant 2 = 0.30×1.000 + 0.25×0.875 + 0.15×0.930 + 0.15×0.980 + 0.15×1.000 = 0.9553.

## Qualitative Scoring (50% weight): additive binary rubric

Verdict MET = 1, NOT MET = 0, with a short evidence note per criterion (CEV). Dimension subtotals first, evidence below.

| Dimension | Variant 1 | Variant 2 |
|---|---|---|
| Completeness | 4/5 | 4/5 |
| Correctness | 4/5 | 5/5 |
| Structure | 5/5 | 5/5 |
| Clarity | 5/5 | 4/5 |
| Risk coverage | 4/5 | 2/5 |
| Invariant and edge case coverage | 3/5 | 1/5 |
| **Total** | **25/30** | **21/30** |

### Evidence per criterion (V1 / V2)
- Completeness: (1) covers all explicit requirements MET/MET (all 6 tasks read; all assigned claims answered); (2) edge cases and failure scenarios MET/NOT MET (V1 F2, F3, F9; V2 none); (3) dependencies MET/MET (V1 guard order; V2 Task dependency order); (4) completion criteria defined NOT MET/MET (V1 has no PASS or FAIL line; V2 has "Verdict: FAIL"); (5) out of scope stated MET/MET (both "Risks not covered").
- Correctness: (1) no factual errors NOT MET/MET (V1 F1 substring claim false for "Observation"); (2) feasible MET/MET; (3) terminology consistent MET/MET; (4) no internal contradictions MET/MET; (5) claims supported MET/MET (V1 tags F6, F8, F9 [INFERRED]).
- Structure: all five MET/MET (table plus claims plus checked plus risks; one hierarchy level).
- Clarity: (1) unambiguous MET/MET; (2) concrete MET/MET; (3) sections have one purpose MET/MET; (4) terms defined on first use MET/MET; (5) actionable next steps MET/NOT MET (V1 F1 names `_fenced_lines`; V2 names no repair, per the blind calibrator).
- Risk coverage: (1) at least 3 risks with impact MET/NOT MET; (2) mitigation for each NOT MET/NOT MET (most V1 rows state the defect, not the repair); (3) failure modes and recovery MET/NOT MET (V1 F2, F3); (4) external dependencies MET/MET (both name the unverified Orca CLI behaviour); (5) validation mechanism MET/MET.
- Invariant and edge cases: (1) collection boundaries NOT MET/NOT MET; (2) state interactions across components MET/NOT MET (V1 F3 live-versus-second-runtime state); (3) guard condition gaps MET/MET (V1 F2, F3, F4; V2 F1); (4) count divergence MET/NOT MET (V1 F7); (5) interaction effects NOT MET/NOT MET.

### Edge Case Floor Check
Both variants score at least 1/5 (V1 3/5, V2 1/5): both eligible as base.

## Position-Bias Mitigation
Dual-pass evaluation was not run as two independent passes (see the skipped-steps list in the report): the two variants are complementary persona slices, and a reverse-order pass by the same evaluator would not be independent. Single pass only; disagreements_found: not measured.

## Combined Scoring
variant_score = 0.50×quant + 0.50×qual.
- Variant 1: 0.50×0.9493 + 0.50×(25/30 = 0.8333) = 0.8913.
- Variant 2: 0.50×0.9553 + 0.50×(21/30 = 0.7000) = 0.8277.
- Margin 6.4 percent, above the 5 percent tiebreaker threshold: no tiebreaker applied.

## Selected Base: Variant 1 (reviewer 1, analyzer, opus class)

**Rationale.** Wider plan coverage (10 findings against 2), more edge-case and failure-mode analysis, and a repair named for its main finding. Its weaknesses (one false substring claim, two withdrawn contradiction claims, no verdict line) are corrected by the debate.

**Strengths to preserve.** F2 (guard ordering), F3 (verb list), F1's repair via `_fenced_lines`, the check of the contract sentence at WORKER-CONTRACT.md:94, Notes F7 to F10.

**Strengths to incorporate from variant 2.** F1 (guard commands not tested: Blocking (Missing)); the explicit verdict line; the Task 6 dependency observation; the reclassification of its own F2 as a review-quality warning.
