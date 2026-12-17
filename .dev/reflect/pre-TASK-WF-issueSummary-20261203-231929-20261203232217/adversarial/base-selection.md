# Base Selection (second review)

Scoring by two independent `general-purpose` agents (class opus): pass 1 in input order (1, 2, 3), pass 2 in reverse order (3, 2, 1). Source requirements INF-001 to INF-008 are listed in `t1-card.md`.

## Quantitative Scoring (50% weight)

| Variant | Pass | RC | IC | SR | DC | SC | quant |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 0.88 | 0.93 | 0.95 | 1.00 | 1.00 | 0.94 |
| 1 | 2 | 0.375 | 0.92 | 0.95 | 1.00 | 1.00 | 0.79 |
| 2 | 1 | 1.00 | 0.91 | 0.77 | 0.67 | 1.00 | 0.89 |
| 2 | 2 | 1.00 | 0.89 | 0.88 | 1.00 | 1.00 | 0.95 |
| 3 | 1 | 0.75 | 1.00 | 0.95 | 1.00 | 1.00 | 0.92 |
| 3 | 2 | 0.50 | 0.96 | 0.95 | 0.90 | 1.00 | 0.82 |

The two passes counted RC differently (pass 1 credited a verdict that names a finding whose location cites plan lines; pass 2 required plan lines in the verdict itself; pass 2 notes that this one choice decides the ranking). The quant layer used is the mean of the two passes: variant 1 = 0.865, variant 2 = 0.92, variant 3 = 0.87. The spread is disclosed, not hidden.

## Qualitative Scoring (50% weight): 30 criteria, subtotals per dimension (Completeness, Correctness, Structure, Clarity, Risk, Invariant and edge case)

| Variant | Pass 1 | Pass 2 | Resolved |
|---|---|---|---|
| 1 | 4,3,4,2,4,5 = 22 | 4,3,4,3,3,4 = 21 | 4,3,4,2,3,5 = 21 |
| 2 | 4,1,5,2,4,3 = 19 | 3,2,4,3,4,4 = 20 | 3,2,4,3,4,4 = 20 |
| 3 | 4,4,4,3,4,5 = 24 | 4,4,4,3,3,4 = 22 | 4,4,4,3,3,5 = 23 |

## Position-Bias Mitigation: disagreement log (criterion level; final verdicts decided afresh with both passes' evidence)

| Variant | Criterion | P1 | P2 | Final | Reason |
|---|---|---|---|---|---|
| 1 | Correctness c1 no factual errors | MET | NOT MET | MET | The "pushes nothing" fix text is in the first merged verdict (line 26); no error |
| 1 | Correctness c3 terminology consistent | NOT MET | MET | NOT MET | R1-4 grade "Medium (consumer-unknown)" with label LOW; the same mismatch is NOT MET for V2 in both passes |
| 1 | Clarity c1 unambiguous | NOT MET | MET | NOT MET | R1-1 is graded Medium while its text says INF-003 is "not delivered as written" |
| 1 | Risk c2 mitigation for each risk | MET | NOT MET | NOT MET | R1-5, R1-6, R1-7 give no fix text ("Wording only") |
| 1 | Invariant c4 count divergence | MET | NOT MET | MET | The INF-007 verdict checks "six edited documents plus a seventh" against a grep |
| 2 | Completeness c3 dependencies | MET | NOT MET | NOT MET | misses the Task 9 push-order dependency |
| 2 | Correctness c5 supported by evidence | NOT MET | MET | MET | all cited lines verified by the calibrator; the adherence tally is a side claim |
| 2 | Structure c3 separation of concerns | MET | NOT MET | NOT MET | QA-3 reviews the T1 card, not the plan |
| 2 | Clarity c2 concrete | NOT MET | MET | MET | QA-1 names record line 93 |
| 2 | Invariant c1 collection boundaries | MET | NOT MET | NOT MET | no empty, single or two-item case checked |
| 2 | Invariant c2 state interactions | NOT MET | MET | MET | QA-2: gate test versus record state |
| 2 | Invariant c5 combined changes | NOT MET | MET | MET | QA-1: the required line plus the existing line combine to two |
| 3 | Risk c2 mitigation for each risk | MET | NOT MET | NOT MET | R3-7 "Wording only" gives no fix |
| 3 | Invariant c4 count divergence | MET | NOT MET | MET | T1 suspicion (b) "six documents and a seventh" checked against plan:114 |

disagreements_found: 14; each decided afresh.

## Edge-case floor (dimension 6 minimum 1 of 5)
Variant 1: 5; variant 2: 4; variant 3: 5; all eligible.

## Combined Scoring
| Variant | quant (mean) | qual (resolved) | combined |
|---|---|---|---|
| 3 | 0.87 | 23/30 = 0.767 | 0.8185 |
| 2 | 0.92 | 20/30 = 0.667 | 0.7935 |
| 1 | 0.865 | 21/30 = 0.70 | 0.7825 |

Pass 1 ranked 3, 1, 2; pass 2 ranked 2, 3, 1. After resolution variants 3 and 2 are within 5% (margin 0.025), so the tiebreaker applies. Level 1, debate performance (points where the variant's position won, Round 2 final): variant 3 wins C-001 (with V1 and V2 conceding), C-004, C-008 and the fix text; variant 2 wins C-002; variant 1 wins C-005 and C-006 as unique findings. Variant 3 has the most. Tiebreaker applied: yes, level 1.

## Selected Base: Variant 3 (card 3, refactorer; class opus requested, claude-gw-tier1a observed)

Rationale: highest combined score after resolution and the tiebreaker; it found the defect the debate graded Blocking (Task 9 cannot finish) and the dry-run ordering defect. Strengths to incorporate: variant 2's C-002 (the count that cannot pass, Blocking, the one defect the other cards missed); variant 1's C-005 (record line cites at 52, 94, 95), C-006 (failed report overrides `"enabled": false`), C-003 (test rationale, Medium).
