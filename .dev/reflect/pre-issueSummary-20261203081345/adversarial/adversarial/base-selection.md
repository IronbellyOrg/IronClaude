# Base Selection Report

Variants: A = variant 1 (reviewer-1-card, claimed model claude-gw-tier1a, opus class, persona analyzer); B = variant 2 (reviewer-2-card, claimed claude-gw-tier2, haiku class, persona qa; its self-report names OpenAI ChatGPT, identity unverified).

Source requirements used for RC: the eight disputed points (a) to (h) set in the orchestration brief. A variant "references" a point when it makes a finding or a judgement on it.

## Quantitative Scoring (50% weight)

| Metric | Weight | Variant A (v1) | Variant B (v2) |
|--------|--------|----------------|----------------|
| requirement_coverage | 0.30 | 0.750 (6 of 8: a, c, e, f, g, h; silent on b, d) | 0.625 (5 of 8: b, c, d, e, f; silent on a, g, h) |
| internal_consistency | 0.25 | 0.800 (2 of 10 claims fail repo verification or end overgraded: F1 "confirmed Medium", F3 "confirmed Medium") | 0.850 (R2-1 claim that the check is "required" fails against the issue's Done-when; 1 of 10, plus R2-4 grade disputed counted as half) |
| specificity_ratio | 0.15 | 0.950 | 0.900 |
| dependency_completeness | 0.15 | 1.000 (all file:line references resolve on re-read) | 1.000 (all file:line references resolve on re-read) |
| section_coverage | 0.15 | 1.000 (4 H2 sections, max 4) | 1.000 (4 H2 sections, max 4) |
| **quant_score** | | **0.8675** | **0.8350** |

Computation: A = 0.225 + 0.200 + 0.1425 + 0.150 + 0.150 = 0.8675. B = 0.1875 + 0.2125 + 0.135 + 0.150 + 0.150 = 0.8350.

## Qualitative Scoring (50% weight), Additive Binary Rubric (CEV per criterion, condensed)

| Dimension | Criterion | A | Evidence | B | Evidence |
|-----------|-----------|---|----------|---|----------|
| Completeness | Covers all explicit requirements | NOT MET | silent on (b) and (d) | NOT MET | silent on (a), (g), (h) |
| Completeness | Edge cases / failure modes | MET | R1-1 names the failing assertion (`members == _OTHER_COMMANDS`); F2 names the parity test | MET | R2-3 names the passing-versus-failing direction of a negative test |
| Completeness | Dependencies / prerequisites | MET | "Checked" lists files and line ranges | MET | "Checked" lists files and Greps |
| Completeness | Success / completion criteria | MET | each finding carries a Fix line | MET | each finding carries a Fix line |
| Completeness | Out of scope stated | MET | "Not checked: a full test run" | MET | "No shell or tests run" |
| Correctness | No factual errors | MET | R1-1, R1-2, R1-3, R1-4 verified on re-read | NOT MET | R2-1 treats a section-04 analyst row as a requirement the Done-when does not carry |
| Correctness | Feasible approaches | MET | fixes are one-line edits | MET | same |
| Correctness | Terminology consistent | MET | | MET | |
| Correctness | No internal contradiction | MET | | MET | |
| Correctness | Claims supported | MET | file:line on every finding | MET | file:line on every finding |
| Structure | Logical ordering | MET | | MET | |
| Structure | Consistent hierarchy | MET | | MET | |
| Structure | Separation of concerns | MET | findings, judgement of candidates, checked list | MET | same |
| Structure | Navigation aids | MET | R1-n ids | MET | R2-n ids |
| Structure | Card conventions | MET | header, verdict, findings, self-report | MET | same, plus `model_observed` note |
| Clarity | Unambiguous language | MET | | MET | |
| Clarity | Concrete | MET | | MET | |
| Clarity | Section purpose | MET | | MET | |
| Clarity | Terms defined on first use | NOT MET | "F1 to F5", "T1 candidates" undefined | NOT MET | same |
| Clarity | Actionable next steps | MET | | MET | |
| Risk | At least 3 risks with impact | MET | 5 findings graded | MET | 5 findings graded |
| Risk | Mitigation for each | MET | | MET | |
| Risk | Failure modes | MET | | MET | |
| Risk | External dependencies | MET | plugin copy, developer guide, user docs | MET | docs and changelog test considered |
| Risk | Validation mechanism | MET | notes Task 8 byte check catches a skipped copy | NOT MET | no note of which acceptance catches R2-4 |
| Invariant | Collection boundaries | NOT MET | no empty or single-element case | MET | R2-2 asks for a negative case (a writing step with no template) |
| Invariant | State interactions across boundaries | MET | R1-1 (two sets, two name forms) | MET | R2-3 |
| Invariant | Guard-condition gaps | MET | R1-2 | MET | R2-2 |
| Invariant | Count divergence | NOT MET | | NOT MET | |
| Invariant | Interaction effects | MET | F2 parity test; R1-3 pinned test | MET | R2-3 |

| Dimension | Variant A | Variant B |
|-----------|-----------|-----------|
| Completeness | 4/5 | 4/5 |
| Correctness | 5/5 | 4/5 |
| Structure | 5/5 | 5/5 |
| Clarity | 4/5 | 4/5 |
| Risk Coverage | 5/5 | 4/5 |
| Invariant & Edge Case Coverage | 3/5 | 4/5 |
| **qual_score** | **26/30 = 0.867** | **25/30 = 0.833** |

Edge case floor (needs at least 1/5): A 3/5 eligible; B 4/5 eligible.

## Position-Bias Mitigation

Pass 1 evaluated A then B; pass 2 evaluated B then A. One criterion differed between passes (A, Risk "Validation mechanism": pass 2 first read it as NOT MET because the note sits in the F2 judgement line, not a finding). Re-evaluation with both passes cited: MET, because the card states "Task 8's byte check catches it".

Disagreements re-evaluated: 1. Final verdicts changed: 0 (final equals pass 1).

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | Final Score | Debate Tiebreaker |
|---------|---------------|--------------|-------------|-------------------|
| A (v1, opus:analyzer) | 0.4338 | 0.4333 | 0.8671 | 6 of 9 points = 67% |
| B (v2, haiku:qa) | 0.4175 | 0.4167 | 0.8342 | 3 of 9 points = 33% |

**Margin**: 3.3 points (below the 5% threshold).
**Tiebreaker applied**: Yes. Level 1, debate performance. Points won in Step 2: A won (a), (d), (e), (f), (g), (h); B won (b), (c), F1. Hence A at 67%.

## Selected Base: Variant 1 (reviewer-1-card, opus:analyzer)

### Selection Rationale
Variant 1 leads on both layers (0.867 against 0.834) and, because the margin is inside 5%, wins the debate tiebreaker 6 points to 3. It had more verified findings (a, g, h, R1-3) and no finding that failed against the issue's Done-when. Its two misses (b, c-grade) are repaired from variant 2.

### Strengths to Preserve from Base
1. R1-1, the `sc:` prefix defect, verified at tests/core/test_how_we_work_routing_table.py:27-37 and 287-288.
2. R1-2, R1-3, R1-4 as Medium with named evidence.
3. The F2 evidence that names the parity test (tests/commands/test_routing_plugin_parity.py:38).

### Strengths to Incorporate from Non-Base Variants
1. From variant 2: R2-3 (wrong test named at plan line 105), Blocking (Decision).
2. From variant 2: R2-2 (writing step names a template, not enforced), Blocking (Missing), merged with R1-5.
3. From variant 2: R2-5 (garbled sentence at plan line 52), Note.
4. From the Round 2.5 probe: findings listed in invariant-probe.md.
