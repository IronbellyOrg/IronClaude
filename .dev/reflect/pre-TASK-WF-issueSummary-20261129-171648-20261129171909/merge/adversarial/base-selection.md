# Base Selection Report

Variants:
- V1 = variant-1-original.md (reviewer-1, analyzer/sonnet, calibrated 0.83)
- V2 = variant-2-original.md (reviewer-2, qa/haiku, calibrated 0.88)
- V3 = variant-3-original.md (reviewer-3, refactorer/opus, calibrated 0.88)

Model classes are requested-pinned, not observed.

## Quantitative Scoring (50% weight)

**Requirement set (RC).** The cards were written against their briefs, so the requirements come from the brief's output contract plus its three-row coverage slice. There are 10 items, the same for every card:
- Q1: a HIGH/MEDIUM/LOW label
- Q2: a grade
- Q3: the consequence
- Q4: exact path:line
- Q5: lexical misses separated from real gaps (keyword "lexical")
- Q6: slice row 1, the companion note
- Q7: slice row 2, preserve policy and scope (the card states or audits its status)
- Q8: slice row 3, the Task 1 facts (the card states or audits its status)
- Q9: a read-only statement
- Q10: at most 350 words

Reviewer-2's extra full-matrix instruction is outside the common set.

| Metric | Weight | V1 | V2 | V3 |
|--------|--------|----|----|----|
| requirement_coverage | 0.30 | 0.70 (missing Q5, Q7, Q8; Task 1 placed outside its slice, V1:13) | 1.00 (all 10) | 0.90 (missing Q5) |
| internal_consistency | 0.25 | 1.00 (0 internal contradictions; diff-analysis X=0) | 1.00 | 1.00 |
| specificity_ratio | 0.15 | 1.00 (12 concrete markers, 0 vague terms) | 1.00 (10 / 0) | 1.00 (10 / 0) |
| dependency_completeness | 0.15 | 1.00 (internal refs such as "this blocker" resolve to F1) | 1.00 | 1.00 |
| section_coverage | 0.15 | 1.00 (2/2 H2) | 1.00 (2/2) | 1.00 (2/2) |
| **quant_score** | | **0.910** | **1.000** | **0.970** |

Word counts (body, without headings): V1 127, V2 129, V3 149.

## Qualitative Scoring (50% weight) — Additive Binary Rubric

These are the final verdicts after the dual pass (Pass 1 in order V1, V2, V3; Pass 2 in reverse order, V3, V2, V1) and re-evaluation of the 3 disagreements. Evidence is summarised from the passes' Claim-Evidence-Verdict citations.

### Completeness (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| Covers all explicit requirements | NOT MET | No lexical-vs-actual distinction; two Planned slice rows not accounted for | MET | "audited all 49 quote-pinned rows"; "Lexical misses are not substantive omissions" | NOT MET | No lexical distinction; the Note has no label |
| Edge cases and failures | MET | "permit only ... preserving parsed equality outside the note" | NOT MET | Only "breaks the pinned checks" | MET | "keeping the frozen fixture ... unchanged"; other-tests scope |
| Dependencies and prerequisites | MET | 490-502 loads, 579-582 hashes, test:75-89 pins | MET | "golden fixture needed by Task 2's note edit at plan:44" | MET | ":714 embeds its hash" |
| Success/completion criteria | MET | "include the pinned-profile test, preserving parsed equality" | MET (re-eval) | "delivering the companion clarification while preserving existing checks" | MET | "add the pinned-profile test, keeping the frozen fixture ... unchanged" |
| Out of scope | MET | "Task 1 runtime sources were outside this slice" | MET | "No commands, writes, tests or backend probes" | MET | "Live issue comments and Task 1 runtime-source facts were outside" |
| **Subtotal** | **4/5** | | **4/5** | | **4/5** | |

### Correctness (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| No factual errors | MET | Every citation verified (panel.py:490-502, 579-582; test:75-89; plan:22, :49; fixture path) | NOT MET | "Drift (plan omission)" in a pre-execution card (taxonomy:3, :58) | NOT MET | Same Drift label |
| Feasible approach | MET | Bounded regeneration matches the #915 precedent | MET | Test-data update plus the test | MET | Regenerate the named golden plus the test |
| Terminology accurate | MET | "golden", "pinned-profile test", "Blocking (Decision)" used consistently | NOT MET | Drift misapplied | NOT MET | Drift misapplied |
| No internal contradictions | MET | "breaks ... unless regenerated" fits "no test was run" | MET | Inferred status consistent | MET | No contradiction |
| Claims supported | MET | All cited or reasoned | NOT MET | "48 accounted" tally uncited | NOT MET | "Other review tests do not pin this note" uncited |
| **Subtotal** | **5/5** | | **2/5** | | **2/5** | |

Both passes counted the one Drift mislabel under both K1 and K3. With a single penalty, V2 and V3 would each score one more point; the base decision below does not change.

### Structure (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| Logical ordering | MET | Findings, then Scope | MET | Same | MET | Same |
| Consistent hierarchy | MET | 1 H1, 2 H2 | MET | Same | MET | Same |
| Separation of concerns | MET | Findings and limits split | MET | Same | MET | Same |
| Navigation aids | MET | F1 ID plus path:line cross-refs | MET | Same | MET | Same |
| Artifact conventions (brief:129 contract) | MET | Label, grade, consequence, path:line, ≤350 words | MET | Same | NOT MET | "Note:" has no HIGH/MEDIUM/LOW label or ID |
| **Subtotal** | **5/5** | | **5/5** | | **4/5** | |

### Clarity (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| Unambiguous | MET | Full fixture path plus "only" | NOT MET | "the golden fixture", no path; two goldens exist | MET (re-eval) | Full path plus "only regeneration of that golden" |
| Concrete | MET | Test function and fixture path | NOT MET (re-eval) | "coupled test-data update", "associated test" unnamed | MET | "three tiers_sha256 entries" |
| Clear section purpose | MET | | MET | | MET | |
| Terms defined | NOT MET | "golden", "Blocking (Decision)" undefined | NOT MET | "quote-pinned rows", "golden" undefined | NOT MET | "golden", "frozen fixture" undefined |
| Actionable next steps | MET | "Repair: permit only ..." | MET | "Permit the coupled ..." | MET | "Repair: permit only regeneration ..." |
| **Subtotal** | **4/5** | | **2/5** | | **4/5** | |

### Risk Coverage (5 criteria)

| Criterion | V1 | V2 | V3 | Shared evidence |
|-----------|----|----|----|-----------------|
| ≥3 risks with probability and impact | NOT MET | NOT MET | NOT MET | One risk (F1), no probability |
| Mitigation per risk | MET | MET | MET | F1 repair |
| Failure modes and recovery | MET | MET | MET | "breaks", then regenerate |
| External dependencies' failure | NOT MET | NOT MET | NOT MET | Backend probes only excluded; #926 not mentioned |
| Detection mechanism | MET | MET | MET | Pinned-profile test added |
| **Subtotal** | **3/5** | **3/5** | **3/5** | |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | V1 | V2 | V3 | Shared evidence |
|-----------|----|----|----|-----------------|
| Collection boundaries | NOT MET | NOT MET | NOT MET | None |
| State interactions across components | MET | MET | MET | Load, hash and embedded-resolution chain |
| Guard-condition gaps | MET | MET | MET | "plan:49 omits its test" |
| Count divergence | NOT MET | NOT MET | NOT MET | Counts without a mismatch analysis |
| Interaction effects | MET | MET | MET | Note edit combined with the whole-object hash |
| **Subtotal** | **3/5** | **3/5** | **3/5** | |

### Qualitative Summary

| Dimension | V1 | V2 | V3 |
|-----------|----|----|----|
| Completeness | 4/5 | 4/5 | 4/5 |
| Correctness | 5/5 | 2/5 | 2/5 |
| Structure | 5/5 | 5/5 | 4/5 |
| Clarity | 4/5 | 2/5 | 4/5 |
| Risk Coverage | 3/5 | 3/5 | 3/5 |
| Invariant & Edge Case | 3/5 | 3/5 | 3/5 |
| **qual_score** | **24/30 = 0.800** | **19/30 = 0.633** | **20/30 = 0.667** |

### Edge Case Floor Check

Every variant scores 3/5, above the 1/5 floor, so all three are eligible as base.

## Position-Bias Mitigation

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| C4 Success criteria | V2 | NOT MET | MET | DISAGREE | MET (re-eval: "delivering ... while preserving existing checks" is a checkable done condition at V1's level) |
| L2 Concrete | V2 | MET | NOT MET | DISAGREE | NOT MET (re-eval: repair target unnamed and two goldens exist) |
| L1 Unambiguous | V3 | MET | NOT MET | DISAGREE | MET (re-eval: full path plus "only" fixes the action; the "two frozen files" premise is weaker than stated) |

Pass totals:
- Pass 1: V1 24, V2 19, V3 20
- Pass 2: V1 24, V2 19, V3 19

Disagreements re-evaluated: 3 of 90 criterion-variant pairs. Final verdicts changed relative to Pass 1: 1 (V2 C4). Relative to Pass 2: 2 (V2 L2, V3 L1). The evaluators, the re-evaluator and the advocates all ran on the same current default model.

## Combined Scoring

| Variant | Quant (×0.50) | Qual (×0.50) | **Final Score** | Debate points won (Step 2) |
|---------|---------------|--------------|-----------------|----------------------------|
| V1 (reviewer-1) | 0.455 | 0.400 | **0.855** | 3.0 |
| V3 (reviewer-3) | 0.485 | 0.333 | **0.818** | 6.5 |
| V2 (reviewer-2) | 0.500 | 0.317 | **0.817** | 0.5 |

- **Margin**: V1 minus V3 = 0.037 (3.7%), below the 5% threshold.
- **Tiebreaker applied**: Yes, Level 1 (debate performance). V3 won 6.5 points and V1 3.0 (ties counted as 0.5; counting ties as 1 gives 8 and 4). The point counts are not within 5% of each other, so Level 1 decides and Level 2 (correctness count, where V1 has 5 and V3 has 2) is not reached.

The blind calibration (V2 0.88 = V3 0.88 > V1 0.83) is recorded but is not an input to the protocol's base formula. It would not change the result between V1 and V3 at Level 1.

## Selected Base: Variant 3 (reviewer-3, refactorer)

### Selection Rationale

V1 has the highest combined score. V3 is within 5% of it, and the protocol's first tiebreaker is debate performance. V3 won the most diff points:
- C-004 and C-006: mechanism via panel.py:714
- C-008: the three hash entries
- S-002 and C-014: its independent byte/parsed Note
- shared wins on C-003, C-007 and C-009

This is a deterministic rule outcome, not a judgment that V3 is more correct. V3's correctness score is 2/5 against V1's 5/5, because of the Drift label and an uncited claim. The refactor plan therefore has to replace V3's label and add the citations V3 lacks, mostly from V1.

### Strengths to Preserve from Base

1. The causal chain from panel.py:490-495 load to :714 embedding to three `tiers_sha256` entries (fixture:2-4)
2. The repair bound "permit only regeneration of that golden ... keeping the frozen fixture ... unchanged" with the full path
3. Citations of plan:22, :44 and :49
4. The separate plan:22 byte/parsed Note (to be labelled)
5. An honest slice statement and an honest inferred-not-observed statement

### Strengths to Incorporate from Non-Base Variants

1. From V1, Findings F1:
   - the label without a taxonomy class (S-001, C-002)
   - the test function name (C-005)
   - panel.py:490-502 and 579-582 (C-004)
   - parsed equality outside `environments.gateway.note` (C-010)
2. From V2:
   - the "affected action" phrasing naming the conflict between delivering the clarification and preserving the checks (C-015)
   - a whole-matrix statement, rebuilt from coverage-card:115 with V3's M-001/M-002 correction rather than V2's numbers (C-012)
   - the lexical-miss distinction (Q5)
3. Debate syntheses (no single variant):
   - source.md:51 (A-005)
   - baseline log plus coverage-card:203 (A-003)
   - plan:22 and :49 amendment as Authorized expansion plus #915 precedent (A-006)
   - policy_sha256 disclosure (A-007)
   - #926 follow-on (A-008)
   - anchoring disclosure (A-010)
   - Decision rationale (A-009)
4. From the invariant probe:
   - INV-004: reconcile the plan:20, :22 and :49 documentation-only wording
   - INV-001: regenerate after the final note text and re-run after any later edit
   - INV-006: compute with `pnl.sha256_json` and keep the file layout
