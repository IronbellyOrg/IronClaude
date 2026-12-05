# Base Selection Report

Variants: Variant 1 = reviewer-1-card (analyzer, opus class); Variant 2 = reviewer-2-card (qa, haiku class). The variants are findings lists, so the rubric reads "requirements" as the spec items a review must assess (section 0 plus Revision 1 F1 to F12) and "claims" as finding, verdict and coverage statements.

## Quantitative Scoring (50% weight)

| Metric | Weight | Variant 1 | Variant 2 |
|--------|--------|-----------|-----------|
| requirement_coverage | 0.30 | 1.000 (section 0 + F1..F12 = 13/13 assessed; grep finds F1..F12 in the coverage line) | 1.000 (13/13) |
| internal_consistency | 0.25 | 1.000 (0 contradictions / 16 scorable claims) | 0.800 (2 / 10: findings labelled both "Blocking" and "severity label MEDIUM"; header "haiku" vs self-report "OpenAI assistant") |
| specificity_ratio | 0.15 | 0.939 (31 concrete / 33; 21 file:line citations) | 0.882 (15 / 17; 8 file:line citations) |
| dependency_completeness | 0.15 | 1.000 (PLAN, SPEC, CONTRACT, TESTS, FIRST defined on line 5; all A-cross-refs resolve) | 0.800 (8 / 10; CONTRACT and TESTS used in "What I checked" with no path) |
| section_coverage | 0.15 | 1.000 (4 / 4 H2) | 1.000 (4 / 4 H2) |
| **quant_score** | | **0.991** | **0.902** |

## Qualitative Scoring (50% weight) — Additive Binary Rubric (CEV)

### Completeness
| Criterion | V1 | Evidence | V2 | Evidence |
|---|---|---|---|---|
| Covers all explicit requirements | MET | variant-1:34 assesses section 0 and F1..F12 | MET | variant-2:21 assesses section 0 and F1..F12 |
| Edge cases / failures | MET | A3 (retained row waits forever), A6 (substring breaks deletion test) | MET | QA-1 deletion scenario passes all checks |
| Dependencies / prerequisites | MET | variant-1:34 "Task order matches the Revision 1 note" | MET | variant-2:21 "F3 covered (Task 8 depends on Task 5)" |
| Success criteria | MET | "If corrected" on A1..A4 and corrections in A5..A10 | MET | "If corrected" on QA-1..QA-3 |
| Out of scope | MET | variant-1:34 no task edits closeout files; A9 "consumer-unknown" | MET | variant-2:18 QA-4 "concerns the review evidence, not ... the plan" |
| **Subtotal** | **5/5** | | **5/5** | |

### Correctness
| Criterion | V1 | Evidence | V2 | Evidence |
|---|---|---|---|---|
| No factual errors | MET | calibrations.md:9 "All findings confirmed by reading" | NOT MET | calibrations.md:19 QA-3 "not confirmed as a plan defect"; variant-2:21 "F1 covered in substance" contradicted by SPEC:442 vs PLAN:75 |
| Feasible approaches | MET | A1 correction states the paraphrase constraint (variant-1:13) | NOT MET | QA-3 correction asks the plan executor (a worker) to confirm with another issue's owner, a step SPEC:24 gives the coordinator |
| Consistent terminology | MET | one grade per finding | NOT MET | "Blocking (Decision), severity label MEDIUM" (variant-2:12, :14, :16) |
| No internal contradictions | MET | none found | NOT MET | same dual label; header model vs self-report (variant-2:3, :26) |
| Claims supported by evidence | MET | 21 citations, calibrations.md:9 grounding 0.95 | MET | calibrations.md:16 "All four cited ranges resolve" |
| **Subtotal** | **5/5** | | **2/5** | |

### Structure
| Criterion | V1 | Evidence | V2 | Evidence |
|---|---|---|---|---|
| Logical ordering | MET | Verdict, Findings, Coverage, What I checked | MET | same order |
| Consistent hierarchy | MET | H2 only | MET | H2 only |
| Separation of concerns | MET | findings vs coverage vs method | MET | same |
| Navigation aids | MET | A-ids cross-referenced in coverage (variant-1:34) | MET | QA-ids cross-referenced (variant-2:21) |
| Artifact-type conventions (card header, grade, citations, "If corrected", self-report) | MET | all present | NOT MET | QA-4 has no "If corrected"; self-report contradicts header |
| **Subtotal** | **5/5** | | **4/5** | |

### Clarity
| Criterion | V1 | Evidence | V2 | Evidence |
|---|---|---|---|---|
| Unambiguous language | MET | single grades | NOT MET | dual grade labels |
| Concrete | MET | line-level claims | MET | line-level claims |
| Each section has a purpose | MET | | MET | |
| Terms defined on first use | MET | variant-1:5 defines PLAN, SPEC, CONTRACT, TESTS, FIRST | NOT MET | CONTRACT, TESTS, "T1 card" undefined (variant-2:24) |
| Actionable next steps | MET | "If corrected" lines | MET | "If corrected" lines |
| **Subtotal** | **5/5** | | **3/5** | |

### Risk Coverage
| Criterion | V1 | Evidence | V2 | Evidence |
|---|---|---|---|---|
| ≥3 risks with probability and impact | NOT MET | impact stated, probability only in A9 ("probably fine") | NOT MET | no probability |
| Mitigation per risk | MET | correction per finding | MET | correction per Blocking finding |
| Failure modes / recovery | MET | A2 refused release; A3 indefinite waiting; A6 test failure | MET | QA-1 deletion passes |
| External dependencies | MET | issue 1209 boundary, closeout.md:76, Orca `retained` (A3) | MET | issue 1209 (QA-3) |
| Validation mechanism | MET | A6 "Task 4's pytest acceptance would catch it"; A7 anchor | MET | QA-1 test fix |
| **Subtotal** | **4/5** | | **4/5** | |

### Invariant & Edge Case Coverage
| Criterion | V1 | Evidence | V2 | Evidence |
|---|---|---|---|---|
| Collection boundaries | MET | A3 "8 pages for 769 rows" | NOT MET | none |
| State interactions across components | MET | A3 mark stays `terminal-pending`/`waiting`; A2 Never vs F10 | NOT MET | none |
| Guard condition gaps | MET | A2, A7 | MET | QA-1 |
| Count divergence | MET | A10 zip range 4585-4587; A6 "exactly once" | NOT MET | none |
| Interaction effects | MET | A5/A6 phrase-deletion interactions | NOT MET | none |
| **Subtotal** | **5/5** | | **1/5** | |

### Qualitative Summary
| Dimension | V1 | V2 |
|---|---|---|
| Completeness | 5/5 | 5/5 |
| Correctness | 5/5 | 2/5 |
| Structure | 5/5 | 4/5 |
| Clarity | 5/5 | 3/5 |
| Risk Coverage | 4/5 | 4/5 |
| Invariant & Edge Case | 5/5 | 1/5 |
| **qual_score** | **29/30 = 0.967** | **19/30 = 0.633** |

### Edge Case Floor Check
- Variant 1: 5/5, eligible. Variant 2: 1/5, eligible (meets the 1/5 floor).

## Position-Bias Mitigation
Pass 1 (order V1, V2) and Pass 2 (order V2, V1) were both run by the orchestrator against the same CEV evidence.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|---|---|---|---|---|---|
| Risk: probability and impact | V1 | NOT MET | NOT MET | AGREE | NOT MET |
| Completeness: out of scope | V2 | MET | NOT MET | DISAGREE | MET (re-evaluated: variant-2:18 explicitly scopes QA-4 to review evidence) |
| Invariant: guard gaps | V2 | MET | MET | AGREE | MET |

Disagreements re-evaluated: 1. Final verdicts changed: 0. Limitation: both passes were run by one evaluator (the orchestrator), not by two independent agents.

## Combined Scoring

| Variant | Quant (×0.50) | Qual (×0.50) | **Final Score** | Debate tiebreaker |
|---|---|---|---|---|
| V1 (reviewer-1-card, analyzer:opus) | 0.496 | 0.483 | **0.979** | not needed |
| V2 (reviewer-2-card, qa:haiku) | 0.451 | 0.317 | **0.768** | not needed |

**Margin**: 21.1 points (above the 5% threshold). **Tiebreaker applied**: No. Debate outcome agrees: Variant 1 won 6 of 14 points outright (S-001, S-002, C-004, C-005, X-001, X-002 on the fact), Variant 2 won none outright but supplied the mechanism of C-002 (QA-1 direction), 5 points were merged positions (C-001, C-002, C-003, X-003, X-004) and the 3 shared assumptions were settled jointly (A-001, A-003, A-004).

## Selected Base: Variant 1 (reviewer-1-card, analyzer:opus)

### Selection Rationale
Variant 1 holds the only finding that survived the debate as Blocking (A1), the two unique Medium findings neither the other card nor the T1 card raised (A3, A4), and every citation in it resolves. Variant 2's three Blocking grades all moved to Medium or to "not a plan defect" in the debate, with its own advocate's concession.

### Strengths to Preserve from Base
1. A1 with its executor constraint (paraphrase, because each limit occurs once in the contract).
2. A3 and A4 as unique Medium findings; A6, A7, A9, A10 as Notes.
3. Grounded CONTRACT/TESTS citations.

### Strengths to Incorporate from Non-Base Variant
1. From Variant 2 QA-1: the correct direction of the line 446 pin gap (deletion from line 446 alone is caught by nothing) and its tie to SPEC:26; merge A5 into it at Medium.
2. From Variant 2 QA-2: raise A8 to Medium (F8 is a required step only partly placed).
3. From Variant 2 QA-4: keep as a Note on review evidence.
4. From Variant 2 QA-3: record as considered and dismissed (not a plan defect).
