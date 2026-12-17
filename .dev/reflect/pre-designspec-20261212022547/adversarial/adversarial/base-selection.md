# Base Selection Report

Variants: A = `variant-1-original.md` (reviewer 1, analyzer lens, haiku class); B = `variant-2-original.md` (reviewer 2, qa lens, opus class). Scorers: two independent opus-class passes in opposite order; reconciliation and quantitative metrics by the orchestrating judge (sonnet class; the advocates were also sonnet class, so the scoring passes ran on a different class than the debaters, the judge only reconciles disagreements).

## Quantitative Scoring (50% weight)

"Source requirements" for the requirement-coverage metric are the 7 defects the debate established as real in `diff-analysis.md` (C-001 to C-007, as confirmed in the transcript), since a card review has no formal requirement ids.

| Metric | Weight | Variant A (reviewer 1) | Variant B (reviewer 2) |
|--------|--------|------------------------|------------------------|
| requirement_coverage | 0.30 | 0.4286 (3 of 7: C-001, C-002, C-003) | 0.8571 (6 of 7: C-001, C-002, C-004, C-005, C-006, C-007) |
| internal_consistency | 0.25 | 1.0000 (0 contradictions in 12 scorable claims; both scoring passes marked correctness 4 MET) | 0.8333 (2 contradictions in 12 claims: F4 says the Constraints "mention only the scope limit" while its own citation of plan line 24 also quotes "No live run was observed"; `checked` says the criterion is "met in substance" while F5 says the "test pins the new rule" clause is unmet; both scoring passes marked correctness 4 NOT MET) |
| specificity_ratio | 0.15 | 1.0000 (40 concrete lines, 0 vague, counted by script) | 1.0000 (42 concrete lines, 0 vague, counted by script) |
| dependency_completeness | 0.15 | 1.0000 (finding ids cited in `calibration.per_finding` all resolve) | 1.0000 (F1 to F6 and the "brief finding F1" cross-reference resolve) |
| section_coverage | 0.15 | 1.0000 (2 top-level keys: `card`, `calibration`) | 1.0000 (same) |
| **quant_score** | | **0.8286** | **0.9155** |

## Qualitative Scoring (50% weight) — Additive Binary Rubric

Both independent passes agreed on 55 of 60 criterion-variant verdicts. The 5 disagreements are reconciled in the position-bias section. Final verdicts below (evidence: the cards, the transcript, the invariant probe).

### Completeness (5 criteria)

| Criterion | A | Evidence (A) | B | Evidence (B) |
|-----------|---|--------------|---|--------------|
| 1 Covers all explicit requirements | NOT MET | only C-001 to C-003 of C-001 to C-007 | NOT MET | misses C-003; `checked` names only architecture lines 719, 720, 725, 888 |
| 2 Edge cases and failure scenarios | MET | F2: "cannot satisfy the task's own acceptance check" | MET | F2: "If the executor takes that allowed option, the check fails" |
| 3 Dependencies and prerequisites | MET | F1: test constant "not updated until Task 7" | MET | F1: Tasks 3 and 4 depend on a pin Task 7 updates |
| 4 Completion criteria | MET | F2 consequence: fixing the placement "removes the conflicting instructions" | MET | `checked`: criterion "met in substance once F1 and F2 are fixed" |
| 5 Out of scope | MET | `checked`: "No files were changed, no tests were run, and no live relay behaviour was verified" | NOT MET | `checked` lists only what was verified |
| **Subtotal** | **4/5** | | **3/5** | |

### Correctness (5 criteria)

| Criterion | A | Evidence (A) | B | Evidence (B) |
|-----------|---|--------------|---|--------------|
| 1 No factual errors | MET | debate: every F1 to F3 citation resolves | NOT MET | F4 "Constraints mention only the scope limit" conceded wrong (plan lines 19, 24) |
| 2 Feasible approaches | MET | F1 remedy confirmed safe (INV-001) | MET | F1 fix "move the CHANNELS[2] change into Task 1" confirmed safe (INV-001) |
| 3 Terminology consistent | MET | `unpassable-check`, `contradiction`, `blocking` used alike | MET | grades blocking, medium, note used consistently |
| 4 No internal contradictions | MET | no finding conflicts with another | NOT MET | F4 vs its own citation of plan line 24; `checked` vs F5 |
| 5 Claims supported | MET | every claim cites path, lines, quote | MET | every finding cites file:line with quotes |
| **Subtotal** | **5/5** | | **3/5** | |

### Structure (5 criteria)

| Criterion | A | Evidence (A) | B | Evidence (B) |
|-----------|---|--------------|---|--------------|
| 1 Logical ordering | MET | header, F1 to F3, checked, confidence, calibration | MET | blocking, medium, note, checked, calibration |
| 2 Consistent depth | MET | same fields in every finding | MET | same fields in every finding |
| 3 Separation of concerns | MET | findings, checked, calibration are separate blocks | MET | same |
| 4 Navigation aids | MET | finding ids reused in `calibration.per_finding` | MET | F1 to F6 reused; F6 cross-references brief F1 |
| 5 Artifact conventions | MET | reviewer-card schema followed (id, grade, category, claim, citations, consequence, consumer) | MET | same, and names the grading rule condition |
| **Subtotal** | **5/5** | | **5/5** | |

### Clarity (5 criteria)

| Criterion | A | Evidence (A) | B | Evidence (B) |
|-----------|---|--------------|---|--------------|
| 1 Unambiguous language | NOT MET | F1 remedy "or changing the task boundaries and checks" does not say which | MET | "an executor stops on a failing criterion at Task 3" |
| 2 Concrete | MET | quotes exact lines | MET | names exact assertions and commands |
| 3 Clear purpose per section | MET | one defect per finding | MET | one subject per finding |
| 4 Terms defined | NOT MET | "Table E", "clause (c)", "settlement paragraph" undefined | NOT MET | INF-024, WC-17, E2, E6, RELAY_LIMIT undefined |
| 5 Actionable next steps | MET | F3 consequence names the Task 6 change | MET | F3 consequence: add `uv run pytest tests/skills/ -q` |
| **Subtotal** | **3/5** | | **4/5** | |

### Risk Coverage (5 criteria)

| Criterion | A | Evidence (A) | B | Evidence (B) |
|-----------|---|--------------|---|--------------|
| 1 At least 3 risks with probability and impact | NOT MET | impact grade only; no probability of the harm (the calibrator's per-finding number is confidence that the finding is real) | NOT MET | same |
| 2 Mitigation for each | MET | each consequence names a remedy | MET | each consequence names a remedy |
| 3 Failure modes and recovery | MET | F1: checks fail under the task order, with a remedy | MET | F1: executor stops at Task 3, two fixes |
| 4 External dependencies | MET | F3 consumer: coordinators following Table E | MET | F4 consumer: the later `/sc:pr-submit` step |
| 5 Monitoring or validation mechanism | NOT MET | proposes no added test, pin or check | MET | F5 proposes non-vacuous pins; F3 adds the wider run |
| **Subtotal** | **3/5** | | **4/5** | |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | A | Evidence (A) | B | Evidence (B) |
|-----------|---|--------------|---|--------------|
| 1 Collection boundaries | NOT MET | vacuous or repeated pin pieces missed | MET | F5: `never counts` already present, so the pin is vacuous |
| 2 State across component boundaries | MET | F1: test constant vs contract | MET | F1: same |
| 3 Guard condition gaps | NOT MET | unpinned exclusions (C-006) not raised | MET | F5: "could be removed with every test still green" |
| 4 Count divergence | NOT MET | none raised | NOT MET | Task 6's "three lines" counts (INV-006) not noticed |
| 5 Interaction effects | MET | F3: Task 2 behaviour change vs Task 6 freeze | MET | `checked`: no new line trips the negator scan |
| **Subtotal** | **2/5** | | **4/5** | |

### Qualitative Summary

| Dimension | Variant A | Variant B |
|-----------|-----------|-----------|
| Completeness | 4/5 | 3/5 |
| Correctness | 5/5 | 3/5 |
| Structure | 5/5 | 5/5 |
| Clarity | 3/5 | 4/5 |
| Risk Coverage | 3/5 | 4/5 |
| Invariant & Edge Case | 2/5 | 4/5 |
| **qual_score** | **22/30 = 0.7333** | **23/30 = 0.7667** |

### Edge Case Floor Check

A scores 2/5 and B scores 4/5 on Invariant & Edge Case Coverage; both meet the 1/5 floor and are eligible as base.

## Position-Bias Mitigation

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| Completeness 4 (completion criteria) | A | NOT MET | MET | DISAGREE | MET (F2 and F1 consequences state the resolved state; B was marked MET by both passes on the same kind of evidence) |
| Structure 5 (artifact conventions) | A | NOT MET | MET | DISAGREE | MET (the reviewer-card schema fields are all present; naming the grading-rule basis is not a schema field) |
| Clarity 1 (unambiguous language) | A | MET | NOT MET | DISAGREE | NOT MET (the remedy phrase is ambiguous; A's own advocate conceded it) |
| Risk coverage 1 (risks with probability and impact) | A | MET | NOT MET | DISAGREE | NOT MET (a per-finding confidence in the calibration block is not a probability of harm) |
| Risk coverage 1 (risks with probability and impact) | B | MET | NOT MET | DISAGREE | NOT MET (same rule applied to both variants) |

Disagreements re-evaluated: 5 of 60 (8.3%). Final verdicts changed from Pass 1: 5 (A completeness 4, A structure 5, A clarity 1, A risk coverage 1, B risk coverage 1). Final verdicts changed from Pass 2: 0 (the explicit re-evaluation agreed with Pass 2 on all five, so the two passes' totals of 22 and 24 (Pass 1) and 22 and 23 (Pass 2) reduce to 22 for A and 23 for B).

## Combined Scoring

| Variant | Quant (×0.50) | Qual (×0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| A (reviewer 1, haiku:analyzer) | 0.4143 | 0.3667 | **0.7810** | not needed |
| B (reviewer 2, opus:qa) | 0.4577 | 0.3833 | **0.8411** | not needed |

**Margin**: 6.0% (above the 5% threshold)
**Tiebreaker applied**: No

For the record, the debate tally (points won) is B on S-001, C-004, C-005, C-006, C-007 (5), A on C-003 and X-001 (2), both or neither on S-002, C-001, C-002 and the two shared assumptions (5).

## Selected Base: Variant B (reviewer 2, opus:qa)

### Selection Rationale

B covers 6 of the 7 established defects against A's 3, has the wider verification and risk coverage, and its grading names the rule it applied. A scores higher on correctness (no factual errors; B's F4 claim about the Constraints was wrong and its "met in substance" statement was an overclaim). The 6.0% margin comes from requirement coverage (0.857 against 0.429); the qualitative layer is within one criterion (23 against 22). The sensitivity is low: B stays ahead unless its requirement coverage were below 0.57.

### Strengths to Preserve from Base

1. F1 and F2 as blocking findings with the named failing assertions (`tests/skills/test_confirmation_channels.py:95-96`, `:162`) and the stated grading basis ("broken plan check").
2. F3 (wider `tests/skills` run), F4 (PR notes), F5 (Task 7 pins), F6 (coverage-matrix note), with their evidence.
3. The `checked` field's list of spec parts verified.

### Strengths to Incorporate from Non-Base Variants

1. From Variant A: F3 (architecture reference lines 892 and 899 stale after Task 2; Task 6 forbids touching them), graded Medium by the debate, with the in-line fix and the Task 6 count statements (plan lines 146, 148, 157, 158).
2. From the debate and invariant probe: the concrete fixes for F1 (move the `CHANNELS[2]` edit into Task 1 and out of Task 7, with Task 1's file count and criterion changed) and F2 (delete the fallback at plan line 77); the INV-003, INV-005, INV-008 and INV-014 findings.
3. Corrections to B: F4's wrong claim about the Constraints; the "met in substance" statement.
