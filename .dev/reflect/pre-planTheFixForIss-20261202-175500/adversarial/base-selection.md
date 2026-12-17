# Base Selection Report

Variants: Variant 1 = reviewer-1-card (analyzer, sonnet class), Variant 2 = reviewer-2-card (qa, haiku class).
Source requirements: the spec has no formal requirement IDs, so requirement coverage uses section-level topic matching (edge case rule of the quantitative layer). Eight spec topics: decision 1 (both channels, one id; source.md:17), decision 2 (marker; :18), decision 3 (claimed sessions; :19), decision 4 (safety net; :20), the brainstorm step (:28), the paid suite (:34), the regression gate (:34), the expected behaviour "never treated as already answered" (:9-13).

## Quantitative Scoring (50% weight)

| Metric | Weight | Variant 1 | Variant 2 | Computation |
|---|---|---|---|---|
| Requirement Coverage (RC) | 0.30 | 0.875 | 0.625 | V1 touches 7/8 topics (all but the expected-behaviour topic); V2 touches 5/8 (decision 4, brainstorm, paid suite, expected behaviour, regression gate via its Notes on plan:189-193) |
| Internal Consistency (IC) | 0.25 | 0.94 | 1.00 | V1: 1 contradiction (X-002) in about 16 scorable claims; V2: 0 in about 10 |
| Specificity Ratio (SR) | 0.15 | 0.91 | 0.97 | V1 vague terms: "largely", "may not", "likely"; V2 nearly all concrete line-cited claims |
| Dependency Completeness (DC) | 0.15 | 1.00 | 1.00 | V1's R1/R2/R4/R7 refer to an external card (t1-card), excluded; V2's D1/D2/D6 cross-references all resolve |
| Section Coverage (SC) | 0.15 | 1.00 | 1.00 | Both have the same three H2 sections |
| **Quantitative Score** | | **0.934** | **0.883** | |

Counts are by orchestrator tally of two 20-line files; rerunning the same tally on the same files gives the same numbers.

## Qualitative Scoring (50% weight) — Additive Binary Rubric

CEV is given in short form: criterion, verdict per variant, evidence.

### Completeness (5 criteria)
| # | Criterion | V1 | V2 | Evidence |
|---|---|---|---|---|
| 1 | Covers all explicit requirements | NOT MET | NOT MET | V1 misses the settle-by-answer requirement (source.md:9-13); V2 does not address decisions 1 to 3 |
| 2 | Edge cases and failure scenarios | MET | MET | V1 D2 "lapse line prints only when a later sweep runs"; V2 D3 "an unrelated follow-up can remove an unanswered ask" |
| 3 | Dependencies and prerequisites | MET | NOT MET | V1 D1 dependency ancestors; V2 none |
| 4 | Success/completion criteria | MET | MET | Both give a verdict line |
| 5 | Out of scope stated | MET | MET | V1 D8 and plan:24 non-goal; V2 Notes on findings not retained |

### Correctness (5 criteria)
| # | Criterion | V1 | V2 | Evidence |
|---|---|---|---|---|
| 1 | No factual errors | NOT MET | MET | V1 D6 class wrong and verdict "four decisions carried through" false; V2 facts verified, only grades high |
| 2 | Feasible approaches | MET | MET | Fixes implied are small plan edits in both |
| 3 | Terminology consistent | NOT MET | MET | V1 uses "Authorized expansion" for an absence |
| 4 | No internal contradictions | NOT MET | MET | X-002 |
| 5 | Claims supported | MET | MET | Both cite plan and spec lines |

### Structure (5 criteria)
| # | Criterion | V1 | V2 | Evidence |
|---|---|---|---|---|
| 1 | Logical ordering | MET | MET | Verdict, table, confidence in both |
| 2 | Consistent hierarchy | MET | MET | Flat H2 in both |
| 3 | Separation of concerns | MET | NOT MET | V2 merges grade and evidence in one cell (S-001) |
| 4 | Navigation aids | MET | MET | Finding IDs and location columns in both |
| 5 | Conventions of artifact type | MET | MET | Both follow the reviewer-card shape |

### Clarity (5 criteria)
| # | Criterion | V1 | V2 | Evidence |
|---|---|---|---|---|
| 1 | Unambiguous language | NOT MET | MET | V1 "may not", "largely" |
| 2 | Concrete | MET | MET | Line-cited in both |
| 3 | Clear section purpose | MET | MET | |
| 4 | Terms defined | NOT MET | NOT MET | V1 R1/R7 undefined; V2 "S13 row" undefined |
| 5 | Actionable next steps | MET | MET | V1 names affected actions; V2 D2 "needs an explicit coordinator handoff" |

### Risk Coverage (5 criteria)
| # | Criterion | V1 | V2 | Evidence |
|---|---|---|---|---|
| 1 | ≥3 risks with probability and impact | MET | NOT MET | V1 D3 gives likelihood ("the likely pick") and grades; V2 gives impact only |
| 2 | Mitigation for each risk | NOT MET | NOT MET | Neither gives a fix for every finding |
| 3 | Failure modes | MET | MET | Lapsed monitor (V1); hidden ask (V2) |
| 4 | External dependencies | MET | NOT MET | V1 D2 names open issues 409 and 716 |
| 5 | Monitoring/validation mechanism | MET | MET | V1 lapse-line critique; V2 "verifies recovery after expiry" |

### Invariant & Edge Case Coverage (5 criteria)
| # | Criterion | V1 | V2 | Evidence |
|---|---|---|---|---|
| 1 | Collection boundaries | NOT MET | NOT MET | Neither addresses empty or single-element cases |
| 2 | State interactions across components | MET | MET | V1 D4 id across channels; V2 D3 settlement state |
| 3 | Guard condition gaps | MET | MET | V1 D1 paid run without prerequisites; V2 D3 settle guard |
| 4 | Count divergence | NOT MET | MET | V2 D5 six versus more collected tests |
| 5 | Interaction effects | MET | MET | V1 D1 task interaction; V2 D3 follow-up interacting with ask |

### Qualitative Summary
| Dimension | V1 | V2 |
|---|---|---|
| Completeness | 4 | 3 |
| Correctness | 2 | 5 |
| Structure | 5 | 4 |
| Clarity | 3 | 4 |
| Risk Coverage | 4 | 2 |
| Invariant & Edge Case | 3 | 4 |
| **Total** | **21/30 = 0.700** | **22/30 = 0.733** |

### Edge Case Floor Check
Both variants score ≥1/5 on Invariant & Edge Case Coverage (V1 3/5, V2 4/5); both eligible.

## Position-Bias Mitigation
Pass 1 scored V1 then V2; pass 2 re-checked each criterion in reverse order (V2 then V1). Both passes were done by the orchestrator in one context, so they are not independent. No criterion changed between passes; disagreements found: 0; verdicts changed: 0.

## Combined Scoring
| Variant | Quant (×0.50) | Qual (×0.50) | Final |
|---|---|---|---|
| Variant 1 | 0.467 | 0.350 | 0.817 |
| Variant 2 | 0.442 | 0.367 | 0.808 |

Margin 0.009 (0.9 percentage points), under the 5% tiebreaker threshold. Tiebreaker applied: Level 1, debate performance. Points won in the Step 2 scoring matrix: Variant 2 = 9, Variant 1 = 7. Variant 2 wins at Level 1. This also matches the blind calibrator, which rated card 2 higher (C=0.79 against 0.64).

## Selected Base: Variant 2 (reviewer-2-card, qa)

### Selection Rationale
Variant 2 has no internal contradiction, no misclassified finding, and the highest-severity behaviour flaw in the plan (C-010, the settle rule), and it won more debate points. Its grades for C-008, C-009, C-011 and C-012 are too high and are corrected in the merge.

### Strengths to Preserve from Base
- D3 settle-rule finding (C-010), Blocking (Decision).
- D4 safety-net finding (C-001), merged with Variant 1's evidence.
- D1, D2, D5, D6 findings (C-008, C-009, C-011, C-012), kept and regraded to Medium.
- The cleared checks in its Notes (Task 11 approval path; dev copies versus staging).

### Strengths to Incorporate from Non-Base Variants
- Variant 1 D1 (C-002), Blocking (Missing), with the delivery gap the debate added (scratch worktree at plan:166 never gets the edits).
- Variant 1 D2 evidence for C-001 (lapse line only prints on a later sweep; dashboard non-goal at plan:24).
- Variant 1 D3 (C-003) and D4 (C-004), Medium.
- Variant 1 D5 (C-005), D6 (C-006, class corrected), D7 (C-007), Note.
- Variant 1 S-001/S-002 format: separate grade and evidence, and task names with line numbers.
