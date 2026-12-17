# Base Selection Report

Variant 1 = `reviewer-1-card.md` (sonnet analyzer, calibrated 0.80); Variant 2 = `reviewer-2-card.md` (haiku qa, calibrated 0.82); Variant 3 = `reviewer-3-card.md` (opus refactorer, calibrated 0.77).

## Quantitative Scoring (50% weight)

Requirement set: the eight inferred requirement groups INF-001..INF-008 of `.dev/reflect/pre-issueSummary-20261208160851/artifacts/coverage-matrix.md` (source has no FR ids). Concrete markers counted by regex (path:line, "line N", backticked tokens); vague markers by the rubric word list.

| Metric | Weight | Variant 1 | Variant 2 | Variant 3 |
|--------|--------|-----------|-----------|-----------|
| requirement_coverage | 0.30 | 0.500 (INF-001..004 given a verdict) | 0.625 (INF-001, 005..008) | 0.375 (INF-002, 004, 008) |
| internal_consistency | 0.25 | 1.000 (0 internal contradictions) | 1.000 (0) | 0.750 (2 of 8 findings carry two conflicting grade words: F3 "MAJOR, Medium", F5 "MINOR, Medium") |
| specificity_ratio | 0.15 | 1.000 (53 concrete, 0 vague) | 1.000 (14, 0) | 1.000 (46, 0) |
| dependency_completeness | 0.15 | 1.000 (every F-id reference resolves) | 1.000 | 1.000 |
| section_coverage | 0.15 | 1.000 (3 H2) | 0.667 (2 H2) | 0.667 (2 H2) |
| **quant_score** | | **0.850** | **0.838** | **0.700** |

## Qualitative Scoring (50% weight) — Additive Binary Rubric (CEV)

Evaluator: the orchestrator, both passes (no separate judge agent was dispatched; see Position-Bias Mitigation). MET requires a cited location in the card.

### Completeness (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| Covers all explicit requirements | NOT MET | verdicts for 4 of 8 INF groups | NOT MET | 5 of 8 | NOT MET | 3 of 8 |
| Edge cases/failures | MET | F2 legit C4 FAIL; F4 halted C4 | MET | F2 free-gate-stop branch | MET | F2, F4 |
| Dependencies/prerequisites | MET | F4/F3 trace Task 2→3/4 inputs | MET | F2 Task 2 reads Task 1 log | MET | Answers: dependency order |
| Success/completion criteria | NOT MET | no explicit verdict word | MET | "Verdict FAIL" | MET | "Verdict FAIL on two blocking findings" |
| Out-of-scope items | NOT MET | none stated | NOT MET | none stated | MET | "No forbidden scope is invited" |
| **Subtotal** | **3/5** | | **3/5** | | **4/5** | |

### Correctness (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| No factual errors | MET | all citations re-read and matched by three advocates and the fault-finder | MET | F1 `:1606`, F2 `:522`, F3 `:664,717` match | NOT MET | `test_confirmation_channels.py:240` holds `relay_count`, not `relay_counts`; `harness.py:325` is the ledger path, not the row read (self-conceded) |
| Feasible fixes | MET | each Fix is a plan-text change | MET | "Plan change" lines | MET | Fix lines |
| Consistent terminology | MET | one severity scale plus blocking class | NOT MET | UC-2 "Drift" label on a UC-1 plan (conceded) | NOT MET | mixed scales |
| No internal contradictions | MET | none found | MET | none found | NOT MET | "MAJOR, Medium (not blocking)" |
| Claims supported | MET | path:line per finding | MET | path:line per finding | MET | path:line per finding |
| **Subtotal** | **5/5** | | **4/5** | | **2/5** | |

### Structure (5 criteria)

| Criterion | V1 | V2 | V3 | Evidence |
|-----------|----|----|----|----------|
| Logical ordering | MET | MET | MET | findings then verdicts in all three |
| Consistent hierarchy | MET | MET | MET | H1 → H2 → bullets |
| Separation of concerns | MET | MET | MET | findings / sound / coverage; findings / coverage; findings / answers |
| Navigation aids | MET | MET | MET | F-ids cross-referenced in coverage text |
| Artifact-type conventions | MET | MET | MET | grade, confidence, coverage verdicts present |
| **Subtotal** | **5/5** | **5/5** | **5/5** | |

### Clarity (5 criteria)

| Criterion | V1 | V2 | V3 | Evidence |
|-----------|----|----|----|----------|
| Unambiguous language | MET | MET | NOT MET | V3 "MAJOR, Medium (conditional)" |
| Concrete | MET | MET | MET | path:line throughout |
| Clear section purpose | MET | MET | MET | headings say what follows |
| Terms defined on first use | NOT MET | NOT MET | NOT MET | V2/V3 (design items), INF ids, "Drift" used undefined |
| Actionable next steps | MET | MET | MET | "Fix:" / "Plan change:" per finding (V3 F6, F8 lack one but F1-F5, F7 have one) |
| **Subtotal** | **4/5** | **4/5** | **3/5** | |

### Risk Coverage (5 criteria)

| Criterion | V1 | V2 | V3 | Evidence |
|-----------|----|----|----|----------|
| ≥3 risks with probability and impact | NOT MET | NOT MET | NOT MET | severities given, no probability |
| Mitigation per risk | MET | MET | NOT MET | V3 F6 and F8 give no fix |
| Failure modes and recovery | MET | MET | MET | V1 F2/F4; V2 "record missing captures as deferred"; V3 F2 |
| External dependency failures | MET | NOT MET | MET | V1 F3 and V3 F5: ledger in a pytest temp folder |
| Validation mechanism | MET | NOT MET | NOT MET | V1 "Checked and found sound"; V2 "No commands were run" |
| **Subtotal** | **4/5** | **2/5** | **2/5** | |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | V1 | V2 | V3 | Evidence |
|-----------|----|----|----|----------|
| Collection boundaries | MET | MET | MET | missing capture files (all); V1 "V3 cannot be filled on a passing case" |
| State across components | MET | MET | MET | V1 F4 new Run id, F5 carried spend; V2 F3 attempt folder; V3 F4 |
| Guard gaps | MET | MET | MET | free-gate grep (all F1) |
| Count divergence | MET | NOT MET | MET | V1 F5 per-attempt vs cumulative; V3 F7 seven vs all tests |
| Interaction effects | MET | MET | MET | V1 F1 grep vs Task 3's key; V2 F2 Task 1 branch vs Task 2; V3 F3 design 8.5 vs 1142 ownership |
| **Subtotal** | **5/5** | **4/5** | **5/5** | |

### Qualitative Summary

| Dimension | Variant 1 | Variant 2 | Variant 3 |
|-----------|-----------|-----------|-----------|
| Completeness | 3/5 | 3/5 | 4/5 |
| Correctness | 5/5 | 4/5 | 2/5 |
| Structure | 5/5 | 5/5 | 5/5 |
| Clarity | 4/5 | 4/5 | 3/5 |
| Risk Coverage | 4/5 | 2/5 | 2/5 |
| Invariant & Edge Case | 5/5 | 4/5 | 5/5 |
| **qual_score** | **26/30 = 0.867** | **22/30 = 0.733** | **21/30 = 0.700** |

### Edge Case Floor Check
All three variants score ≥1/5 on Invariant & Edge Case Coverage; all eligible.

## Position-Bias Mitigation

Pass 1 in input order (V1, V2, V3), pass 2 in reverse order (V3, V2, V1), both by the orchestrator. Limitation: the two passes share one evaluator, so this mitigates order effects only, not evaluator bias.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| Completeness-4 (completion criteria) | V1 | NOT MET | MET | DISAGREE | NOT MET (no explicit verdict word; three blocking flags imply but do not state it) |
| Risk-1 (probability and impact) | V3 | NOT MET | MET | DISAGREE | NOT MET ("conditional" is a trigger, not a probability) |
| Risk-5 (validation mechanism) | V3 | NOT MET | MET | DISAGREE | NOT MET (F7 critiques the plan's check; the card states no check of its own claims) |

Disagreements re-evaluated: 3. Final verdicts changed from pass 1: 0.

## Combined Scoring

| Variant | Quant (×0.50) | Qual (×0.50) | **Final Score** | Debate points won (Step 2) |
|---------|---------------|--------------|-----------------|---------------------------|
| V1 (reviewer-1, sonnet analyzer) | 0.425 | 0.433 | **0.858** | 3 (S-001, S-002, X-004 shared) |
| V2 (reviewer-2, haiku qa) | 0.419 | 0.367 | **0.786** | 4 (C-002, C-003, C-005, X-001) |
| V3 (reviewer-3, opus refactorer) | 0.350 | 0.350 | **0.700** | 7 (S-003, C-001, C-004 grade, C-007, C-008, X-002, X-003) |

**Margin**: 7.2 percentage points between V1 and V2 (above the 5% threshold)
**Tiebreaker applied**: No

Calibrated-confidence cross-check (V1 0.80, V2 0.82, V3 0.77): the ranking V1 > V2 > V3 is not reversed by weighting the scores by these confidences (0.686, 0.644, 0.539).

## Selected Base: Variant 1 (reviewer-1, sonnet analyzer)

### Selection Rationale
Variant 1 has the highest combined score. Its factual record is the cleanest: every citation it gives matched when re-read by three advocates and the fault-finder. It has the most complete risk and edge-case coverage. It is the only card with a self-verification section. Its two grading errors were both corrected in the debate, and Variant 1's own advocate conceded both: F3 goes down to medium and F4 goes up to blocking. Fixing them changes grades, not structure. Variant 3 won the most debate points, but it scores lower on correctness: one wrong citation, one weak citation and mixed grade scales.

### Strengths to Preserve from Base
1. F1, F2, F5 and F6 with their verified citations.
2. The "Checked and found sound" list.
3. The finding format: a severity with a blocking class, then a Fix line.

### Strengths to Incorporate from Non-Base Variants
1. From Variant 3 F1: the `tests/skills/test_confirmation_channels.py:125,240` hits and `test_harness.py:2097`, plus the "list the expected hits" fix. Correct the substring wording: `:240` holds `relay_count`.
2. From Variant 2 F2: the free-gate-stop branch, merged into F2 (Variant 3 Round 2).
3. From Variant 3 F2: the forbidden-rerun reason (plan:23, design:464).
4. From Variant 2 F3 and the Round 2 consensus: F4 becomes blocking, with the new Run id and the C0-C3 halt path.
5. From Variant 3 F5 and Variant 2's Round 1: F3 becomes medium; transcripts are copied; `asks.json` loss.
6. From Variant 3 F3: the design 8.5 approver and landing route (medium).
7. From Variant 3 F7 and F8: the collect-only count and the helper callers (notes).
8. From Variant 3 F6: `.gitignore:256`.
9. From Variant 2's coverage: INF-005..008 verdicts and INF-007 partial (note).
