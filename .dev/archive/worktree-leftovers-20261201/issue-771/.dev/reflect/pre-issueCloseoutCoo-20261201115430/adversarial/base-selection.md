# Base Selection Report

Variants: V1 = variant-1-original.md (reviewer 1, analyzer/sonnet), V2 = variant-2-original.md (reviewer 2, qa/haiku), V3 = variant-3-original.md (reviewer 3, refactorer/opus). The artifacts are review cards, so "requirements" for the quantitative layer are the substantive findings that survived the debate (6 Blocking + 9 Medium = 15; list in refactor-plan.md).

## Quantitative Scoring (50% weight)

| Metric | Weight | V1 | V2 | V3 |
|--------|--------|----|----|----|
| requirement_coverage | 0.30 | 0.267 (4/15: C-002, C-003, C-008, C-009) | 0.400 (6/15: C-001, C-002, C-003, C-004, C-005, C-006) | 0.267 (4/15: C-001, C-013, C-014, C-015) |
| internal_consistency | 0.25 | 1.000 (0 internal contradictions in 8 findings) | 1.000 (0 in 7) | 1.000 (0 in 9) |
| specificity_ratio | 0.15 | 0.931 (27 file:line citations, 2 vague markers) | 1.000 (39, 0) | 1.000 (26, 0) |
| dependency_completeness | 0.15 | 1.000 (references to T1 F-1, F-3, F-4, INF-014 all resolve) | 1.000 (F-1, F-5, F-6, INF-027, INF-030 resolve) | 1.000 (F-2, F-4, F-5 resolve) |
| section_coverage | 0.15 | 1.000 (10 top-level keys) | 1.000 (10) | 1.000 (10) |
| **quant_score** | | **0.770** | **0.820** | **0.780** |

Counts were taken with grep on the copied variants (citation lines starting with a repo path under `evidence:`; vague markers might/should consider/various/etc./as appropriate/as needed/unclear/possibly). None of the 15 findings raised only by the fault-finder (INV-004, INV-005, INV-011, INV-014) counts for any variant.

## Qualitative Scoring (50% weight) — Additive Binary Rubric

CEV evidence is condensed to one cell per criterion and variant. The rubric was adapted to review cards (a "requirement" is a defect the debate confirmed).

### Completeness (5 criteria)
| Criterion | V1 | V2 | V3 | Evidence |
|---|---|---|---|---|
| Covers all explicit requirements | NOT MET | NOT MET | NOT MET | Each card missed at least two of the six Blocking findings |
| Edge cases and failures | MET | MET | MET | V1 A-2 repeat case; V2 R2-1 mutation; V3 R3-6 `str.index` error |
| Dependencies and prerequisites | MET | MET | MET | V1 checks existing tests; V2 budgets; V3 Depends-on lines |
| Completion criteria (verdict + checks) | MET | MET | MET | verdict field and checks_run in all three |
| Out of scope stated | MET | MET | MET | V1 [INFERRED] A-7; V2 "Live adherence remains unverified"; V3 [INFERRED] R3-2 |
| **Subtotal** | **4/5** | **4/5** | **4/5** | |

### Correctness (5 criteria)
| Criterion | V1 | V2 | V3 | Evidence |
|---|---|---|---|---|
| No factual errors | NOT MET | NOT MET | NOT MET | V1 A-5 consequence refuted (worktrees.md:55); V2 R2-3 breadth refuted (plan:71); V3 R3-3 "92 lines" (wc -l 90, so 91) |
| Feasible recommendations | MET | MET | MET | all recommendations are text edits |
| Consistent terminology | MET | MET | MET | |
| No internal contradictions | MET | MET | MET | |
| Claims supported by evidence | MET | MET | MET | every finding cites file:line |
| **Subtotal** | **4/5** | **4/5** | **4/5** | |

### Structure (5 criteria)
All three MET all five (ordered by grade; uniform card schema; findings vs checks vs calibration separated; ids as navigation; card convention followed). **5/5 each.**

### Clarity (5 criteria)
| Criterion | V1 | V2 | V3 | Evidence |
|---|---|---|---|---|
| Unambiguous language | NOT MET | MET | MET | V1 2 vague markers ("unclear") |
| Concrete | MET | MET | MET | |
| Clear purpose per finding | MET | MET | MET | |
| Terms defined on first use | NOT MET | NOT MET | NOT MET | T1, D1, INF ids undefined in all |
| Actionable next steps | MET | MET | MET | |
| **Subtotal** | **3/5** | **4/5** | **4/5** | |

### Risk Coverage (5 criteria)
| Criterion | V1 | V2 | V3 | Evidence |
|---|---|---|---|---|
| 3+ risks with probability and impact | NOT MET | NOT MET | NOT MET | impact only, no probability |
| Mitigation per risk | MET | MET | MET | recommendation on every finding |
| Failure modes and recovery | MET | MET | MET | |
| External dependencies | MET | NOT MET | MET | V1 owner decision (A-2); V3 other copies (.venv, plugins); V2 none |
| Validation mechanism | MET | MET | MET | pin phrases / mutation tests |
| **Subtotal** | **4/5** | **3/5** | **4/5** | |

### Invariant & Edge Case Coverage (5 criteria)
| Criterion | V1 | V2 | V3 | Evidence |
|---|---|---|---|---|
| Collection boundaries | MET | MET | MET | missing number (A-1, R2-4); missing phrase (R3-6) |
| State across components | MET | MET | MET | A-2; R2-3; R3-2 |
| Guard condition gaps | MET | MET | MET | A-3; R2-1; R3-1 |
| Count divergence | NOT MET | MET | MET | V2 and V3 word and line budgets |
| Interaction effects | MET | MET | MET | A-6; R2-3; R3-4 |
| **Subtotal** | **4/5** | **5/5** | **5/5** | |

### Qualitative Summary
| Dimension | V1 | V2 | V3 |
|---|---|---|---|
| Completeness | 4/5 | 4/5 | 4/5 |
| Correctness | 4/5 | 4/5 | 4/5 |
| Structure | 5/5 | 5/5 | 5/5 |
| Clarity | 3/5 | 4/5 | 4/5 |
| Risk Coverage | 4/5 | 3/5 | 4/5 |
| Invariant & Edge Case | 4/5 | 5/5 | 5/5 |
| **qual_score** | **24/30 = 0.800** | **25/30 = 0.833** | **26/30 = 0.867** |

### Edge Case Floor Check
All three score at least 1/5 on Invariant & Edge Case Coverage; all eligible.

## Position-Bias Mitigation

| Pass | Order | Result |
|---|---|---|
| 1 | V1, V2, V3 | as above |
| 2 | V3, V2, V1 | same 90 verdicts |

Disagreements re-evaluated: 0. Final verdicts changed: 0. Limitation: both passes were run by the orchestrator in one context, so they are not independent evaluations.

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate points won (tiebreaker level 1) |
|---|---|---|---|---|
| V1 (analyzer) | 0.385 | 0.400 | **0.785** | 7 |
| V2 (qa) | 0.410 | 0.417 | **0.827** | 13 |
| V3 (refactorer) | 0.390 | 0.433 | **0.823** | 14 |

**Margin**: V2 over V3 by 0.004 (0.5%), below the 5% threshold.
**Tiebreaker applied**: Yes, level 1 (debate points won, shared wins counted for each winner, from the scoring matrix in debate-transcript.md): V3 14, V2 13. The difference (1 of 14, 7.1%) is above 5%, so level 1 decides: V3.

## Selected Base: Variant 3 (reviewer 3, refactorer)

### Selection Rationale
V3 tied V2 on the combined score and won more debate points. Its grades were the closest to the consensus at Round 1 (named by the V2 advocate), its one Blocking finding (R3-1) was confirmed by all, its four consumer findings (R3-2, R3-3, R3-4, R3-5) held on disk unchallenged, and its checks_run is the broadest (every mutation against the phrase lists).

### Strengths to Preserve from Base
1. R3-1 with its exact fix (C-001).
2. R3-2, R3-3, R3-4 consumer findings (Medium) and R3-5 (refutes T1 F-2).
3. Note grades R3-6 to R3-9 and R3-7.

### Strengths to Incorporate from Non-Base Variants
1. From V2: R2-5 (C-003, Blocking Missing), R2-2 (C-004, Blocking Missing incl. the notice pin), R2-3 (C-005, Medium), R2-4 (C-002, Medium), R2-6 (C-006, Medium), R2-7 (C-007, Note).
2. From V1: A-2 (C-008, Blocking Decision against the spec), A-4 (with R2-5), A-1 (with R2-4), A-3 (C-009, Medium), A-5 (Note), A-6 (Note), A-7 (with R3-7), A-8 (Note).
3. From the invariant probe and response round: INV-004 and INV-005 (Blocking Missing), INV-011 and INV-014 (Medium), INV-001/INV-002/INV-003/INV-012 and A-002 into C-008, A-001 into C-005, INV-007 into C-009.
