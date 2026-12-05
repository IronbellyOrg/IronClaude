# Base Selection Report

The variants are review cards (findings lists), not designs, so a few metrics are adapted, as noted. For requirement coverage, the "source requirements" are the 13 distinct findings the debate confirmed across both cards: B1, B2=QA-4, B3=QA-2, M1, M2, M3, N1, N2, N3, N4, QA-1, QA-3, QA-5. The section-level topic-matching edge case of the scoring protocol applies, because a card carries no FR-IDs. Calibrated confidences (0.85 and 0.82) are context only and enter no formula.

## Quantitative Scoring (50% weight)

| Metric | Weight | Variant 1 (analyzer) | Variant 2 (qa) |
|--------|--------|----------------------|----------------|
| requirement_coverage | 0.30 | 0.769 (10/13: misses QA-1, QA-3, QA-5) | 0.385 (5/13: B2/QA-4, B3/QA-2, QA-1, QA-3, QA-5; misses B1, M1-M3, N1-N4) |
| internal_consistency | 0.25 | 1.000 (0 intra-card contradictions in about 20 scorable claims; X-001 is cross-card) | 0.917 (1 intra-card contradiction, X-002: table MEDIUM against text Blocking, in about 12 claims) |
| specificity_ratio | 0.15 | 0.95 (about 40 file:line citations against 2 vague qualifiers: "Harmless", "partly") | 0.91 (about 20 citations against 2 vague qualifiers: "in substance", "can stand in") |
| dependency_completeness | 0.15 | 1.00 (internal refs B1/B2/B3 in N1 and Coverage resolve; "T1 card F2/F4" is external and excluded) | 1.00 (QA-1..QA-4 refs in Coverage resolve) |
| section_coverage | 0.15 | 1.00 (4 H2: Verdict, Findings, Coverage assessment, What I checked) | 1.00 (same 4 H2) |
| **quant_score** | | **0.924** | **0.781** |

Computation: V1 = 0.769×0.30 + 1.000×0.25 + 0.95×0.15 + 1.00×0.15 + 1.00×0.15 = 0.231 + 0.250 + 0.143 + 0.150 + 0.150 = 0.924. V2 = 0.385×0.30 + 0.917×0.25 + 0.91×0.15 + 0.15 + 0.15 = 0.116 + 0.229 + 0.137 + 0.300 = 0.781 (rounded).

## Qualitative Scoring (50% weight) — Additive Binary Rubric (CEV)

### Completeness (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence |
|-----------|----|----------|----|----------|
| Covers all explicit requirements | NOT MET | Misses SPEC:366 regression group and SPEC:17 paper run | NOT MET | Misses B1 (TESTS:4583-4588) |
| Edge cases and failures | MET | B1 names the parametrized tests that raise the wrong message (TESTS:4601-4618); M3 string edge | MET | QA-4 predicts the failing test on a required token |
| Dependencies and prerequisites | MET | "task order is sound"; N2 block boundary | MET | Coverage names the conditional 1209 hand-over (PLAN:120) |
| Success / completion criteria | MET | An "If corrected" line per Blocking finding | MET | A "Consequence if corrected" line per finding |
| Out-of-scope stated | MET | "Not run: any test (B1 and B2 come from reading code)" | MET | "live Orca behaviour and issue 1209's landing status unverified" |
| **Subtotal** | **4/5** | | **4/5** | |

### Correctness (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence |
|-----------|----|----------|----|----------|
| No factual errors | NOT MET | "Every section 0 rule is covered" is false (SPEC:17 paper run) | NOT MET | Coverage counts O9 as covered; B1 shows it breaks a pin |
| Feasible fixes | MET | Fixes for B1, B2 and B3 are concrete edits | MET | Fixes for QA-1..QA-4 are concrete |
| Consistent terminology | MET | Blocking/Medium/Note used consistently | NOT MET | MEDIUM in the table, Blocking in the text (header note) |
| No internal contradictions | MET | None found | NOT MET | X-002 |
| Claims supported | MET | file:line on every finding | MET | file:line on every finding |
| **Subtotal** | **4/5** | | **2/5** | |

### Structure (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence |
|-----------|----|----------|----|----------|
| Logical ordering | MET | Verdict, Findings, Coverage, Checks | MET | Same order |
| Consistent hierarchy | MET | H2 only | MET | H2 only |
| Separation of concerns | MET | Findings kept apart from coverage | MET | Same |
| Navigation aids | MET | IDs cross-referenced (N1 to B1; Coverage to B2/B3) | MET | Coverage to QA-1..QA-4 |
| Artifact conventions | MET | reflect card format (persona, model_class, Verdict) | MET | Same |
| **Subtotal** | **5/5** | | **5/5** | |

### Clarity (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence |
|-----------|----|----------|----|----------|
| Unambiguous language | MET | Grades explicit in IDs | NOT MET | Grade ambiguity (X-002) |
| Concrete | MET | Exact test names and lines | MET | Exact spec lines |
| Each section has a purpose | MET | | MET | |
| Terms defined | MET | PLAN/SPEC/CONTRACT/TESTS defined in the header | MET | PLAN/SPEC/TESTS defined |
| Actionable next steps | MET | "If corrected" | MET | "Consequence if corrected" |
| **Subtotal** | **5/5** | | **4/5** | |

### Risk Coverage (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence |
|-----------|----|----------|----|----------|
| At least 3 risks with probability and impact | NOT MET | No probability given | NOT MET | No probability given |
| Mitigation per risk | NOT MET | M3 and the N items have no explicit fix | NOT MET | QA-5 has no fix |
| Failure modes and recovery | MET | B1 failure mode and fix | MET | QA-4 failure mode and fix |
| External dependencies | NOT MET | Orca behaviour not mentioned | MET | Live Orca behaviour and 1209 landing named as unverified |
| Validation mechanism | MET | Names the tests that would catch each defect | MET | Regression group (QA-3) |
| **Subtotal** | **2/5** | | **3/5** | |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence |
|-----------|----|----------|----|----------|
| Collection boundaries | MET | Bullet count vs tuple length, `strict=True` zip (B1) | NOT MET | No collection-size reasoning |
| State interactions | MET | M1: retained vs pending codes across states | NOT MET | None |
| Guard condition gaps | MET | M2 consent guard of line 446 | MET | QA-4 closed-vocabulary guard |
| Count divergence | MET | "eight order bullets", "eight codes" listing six | NOT MET | None |
| Interaction effects | MET | O9 bullet against the standing-orders pin | MET | QA-3: final wording against the 15 consumer files |
| **Subtotal** | **5/5** | | **2/5** | |

### Qualitative Summary

| Dimension | Variant 1 | Variant 2 |
|-----------|-----------|-----------|
| Completeness | 4/5 | 4/5 |
| Correctness | 4/5 | 2/5 |
| Structure | 5/5 | 5/5 |
| Clarity | 5/5 | 4/5 |
| Risk Coverage | 2/5 | 3/5 |
| Invariant & Edge Case | 5/5 | 2/5 |
| **qual_score** | **25/30 = 0.833** | **20/30 = 0.667** |

### Edge Case Floor Check

Variant 1: 5/5, eligible. Variant 2: 2/5, eligible (floor 1/5).

## Position-Bias Mitigation

The orchestrator ran the rubric twice: pass 1 in input order (V1, V2) and pass 2 in reverse order (V2, V1). The passes disagreed on two criterion-variant pairs:
- Completeness 3 for V2: pass 2 first marked it NOT MET. On re-evaluation with both pieces of evidence, the 1209 hand-over at PLAN:120 is a stated dependency, so the final verdict is MET.
- Risk 4 for V1: pass 1 first marked it MET on the "T1 card" remarks. Those concern a review artifact, not an external dependency of the plan, so the final verdict is NOT MET.

Disagreements re-evaluated: 2. Final verdicts changed from either pass: 0 (each final verdict matches one of the two passes).

## Combined Scoring

| Variant | Quant (×0.50) | Qual (×0.50) | **Final Score** | Debate points won |
|---------|---------------|--------------|-----------------|-------------------|
| 1 (analyzer) | 0.462 | 0.417 | **0.878** | 8 (S-001, S-002, C-005, C-006, C-007, C-008, C-010, X-002) plus ties |
| 2 (qa) | 0.390 | 0.333 | **0.724** | 3 (C-003, C-004, X-001) plus ties |

**Margin**: 15.4 points (above the 5% threshold)
**Tiebreaker applied**: No

## Selected Base: Variant 1 (reviewer 1 card, analyzer)

### Selection Rationale
Variant 1 holds 10 of the 13 confirmed findings, including the only one the other card lacks that breaks the plan's own acceptance run (B1). It has no internal contradiction, and the debate awarded it every L3 point. Variant 2's strengths are two missing verification steps (QA-3 and QA-1), which add cleanly to the base.

### Strengths to Preserve from Base
1. B1 with its test citations (TESTS:4485-4618) and its fix.
2. B2 and B3, with the "If corrected" fixes.
3. M1, M2 and M3 and the Notes N1 to N4.
4. "Checks that held" and the tiered ID scheme.

### Strengths to Incorporate from Non-Base Variant
1. From Variant 2, QA-3: the 15-file regression group (SPEC:352, :366), Blocking (Missing).
2. From Variant 2, QA-1: the paper acceptance run (SPEC:17, :330-342), regraded to Medium.
3. From Variant 2, QA-4 and QA-2 detail: the defect is inherited from SPEC:325, and Task 7's hand check is not a pin (PLAN:111).
4. From Variant 2, QA-5: regraded to Note (it concerns a pipeline artifact).
5. From Variant 2, X-001: correct the base's coverage overstatement.
