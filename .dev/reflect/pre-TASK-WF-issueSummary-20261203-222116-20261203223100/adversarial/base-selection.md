# Base Selection

Scoring done by two independent `general-purpose` agents (class opus), pass 1 in input order (1, 2, 3), pass 2 in reverse order (3, 2, 1). Source requirements INF-001 to INF-004 come from the Coverage slice of `reviewer-briefs/reviewer-2.md:14-17`, because source.md itself has no requirement ids.

## Quantitative Scoring (50% weight)

| Variant | Pass | RC | IC | SR | DC | SC | quant |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 0.50 | 1.00 | 0.96 | 1.00 | 1.00 | 0.84 |
| 1 | 2 | 0.50 | 0.94 | 0.89 | 0.97 | 1.00 | 0.814 |
| 2 | 1 | 0.75 | 1.00 | 0.83 | 1.00 | 1.00 | 0.90 |
| 2 | 2 | 0.75 | 1.00 | 0.85 | 1.00 | 1.00 | 0.903 |
| 3 | 1 | 0.25 | 0.94 | 0.96 | 1.00 | 1.00 | 0.75 |
| 3 | 2 | 0.25 | 1.00 | 0.90 | 1.00 | 1.00 | 0.760 |

RC is strict (a verdict counts only when its own line cites plan lines). The two passes counted contradictions and vague statements slightly differently; the quant layer used for the combined score is the mean of the two passes: variant 1 = 0.827, variant 2 = 0.9015, variant 3 = 0.755. (Quant is meant to be deterministic; the spread is the counting noise of two readers, so the mean is recorded and the spread is disclosed.)

## Qualitative Scoring (50% weight): additive binary rubric, 30 criteria

Subtotals per dimension (Completeness, Correctness, Structure, Clarity, Risk, Invariant and edge case):

| Variant | Pass 1 | Pass 2 | Resolved |
|---|---|---|---|
| 1 | 5,5,5,4,4,5 = 28 | 5,4,5,4,3,4 = 25 | 5,5,5,4,3,4 = 26 |
| 2 | 5,4,5,3,4,3 = 24 | 5,4,5,4,4,3 = 25 | 5,4,5,3,4,2 = 23 |
| 3 | 5,3,4,3,4,5 = 24 | 4,4,5,3,4,5 = 25 | 5,4,4,3,4,5 = 25 |

## Position-Bias Mitigation: disagreement log (criterion-level, re-evaluated with both passes' evidence; verdict is final)

| Variant | Criterion | Pass 1 | Pass 2 | Final | Reason |
|---|---|---|---|---|---|
| 1 | Correctness c4 no internal contradictions | MET | NOT MET | MET | Pass 2's contradiction (F1 says the gate defeats "after the live test is finished" while INF-001 is "covered in substance") compares two different requirements; no opposing claims about one subject |
| 1 | Risk c2 mitigation for each risk | MET | NOT MET | NOT MET | F5 and F8 give no mitigation action ("whether it still binds is unverified", "Cosmetic") |
| 1 | Invariant c1 collection boundaries | MET | NOT MET | NOT MET | F3 (record has no run-all capture) is a missing-source issue, not an empty or single-element collection case |
| 2 | Clarity c1 unambiguous language | NOT MET | MET | NOT MET | "Require evidence that the pending tests actually ran" does not say what counts as evidence |
| 2 | Invariant c4 count divergence | MET | NOT MET | NOT MET | QA-3 is a coverage omission in the brief's matrix, not an off-by-one or five-versus-seven count |
| 2 | Invariant c5 combined-change effects | NOT MET | MET | NOT MET | "Tasks 2 to 5 run before the gate" is an ordering claim that the advocate withdrew in Round 2, not a demonstrated interaction |
| 3 | Completeness c4 success criteria | MET | NOT MET | MET | F6 names the condition at runbook line 838 as the rule to enforce, as V1's F1 names the gate condition (scored MET in both passes for V1) |
| 3 | Correctness c4 no internal contradictions | NOT MET | MET | MET | "nothing merges before Tasks 8 and 9" is a weak reason (withdrawn in Round 2), not a contradiction of a stated claim |
| 3 | Structure c3 separation of concerns | NOT MET | MET | NOT MET | The coverage section also carries the orchestrator's suspicion answers and the restored-sentence note |

disagreements_found: 9. verdicts_changed by re-evaluation: 9 of 9 were decided afresh (each is a final verdict above).

## Edge-case floor (Invariant and edge-case dimension, minimum 1 of 5)

| Variant | Subtotal | Eligible as base |
|---|---|---|
| 1 | 4 | yes |
| 2 | 2 | yes |
| 3 | 5 | yes |

## Combined Scoring

| Variant | quant (mean) | qual (resolved) | combined |
|---|---|---|---|
| 1 | 0.827 | 26/30 = 0.867 | 0.847 |
| 2 | 0.9015 | 23/30 = 0.767 | 0.834 |
| 3 | 0.755 | 25/30 = 0.833 | 0.794 |

The two passes ranked differently (pass 1: 1, 2, 3; pass 2: 2, 1, 3). Variants 1 and 2 are within 5% (margin 0.013), so the tiebreaker applies.

Tiebreaker level 1, debate performance (diff points where the variant's position won, Round 2 final): variant 1 wins C-003 (the fact), C-007 (shared), C-008, C-009 and shares C-001; variant 2 shares C-001 and holds a withdrawn-to-Medium C-006. Variant 1 wins level 1. Tiebreaker applied: yes, level 1.

## Selected Base: Variant 1 (card 1, analyzer; model class sonnet requested, claude-gw-tier1b observed)

Selection rationale: highest combined score after resolution (0.847), the tiebreaker at level 1, and the only card whose two Blocking findings (gate vacuous, false "path only" premise) were both confirmed by independent reading in the debate. Scoring pass 1 also chose it as base.

Strengths to preserve: F1 (gate), F2 (Task 7 premise, with the corrected grade rationale), F5 (SPEC:569 gate), F3 (unsourced Task 6 bullet), the citation discipline.

Strengths to incorporate from non-base variants: variant 3's C-004 (Task 2's whole-file check cannot pass in plan order, Blocking), C-010 (runbook section 1.4 command count), C-011 (Task 5 dependencies), C-012 (Task 1 stop rule for issue 774), C-007 parts (option (b) rule and scope); variant 2's C-006 reduced to the identity and wording defect of Task 8; the fault-finder's INV-001 to INV-007.
