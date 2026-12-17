# Base Selection (Step 3)

Inputs: `step3-quant.md` (quantitative layer), `step3-qual-pass1.md` and `step3-qual-pass2.md` (qualitative layer, two independent passes in opposite order), `scoring-matrix.md` (debate points won), `step3-rubric.md` (requirements R1-R10 and the 30 criteria).

## Quantitative Scoring (50% weight)

| Metric (weight) | V1 opus:architect | V2 sonnet:refactorer | V3 haiku:qa |
|---|---|---|---|
| Requirement coverage RC (0.30) | 8.5/10 = 0.850 | 7.0/10 = 0.700 | 8.0/10 = 0.800 |
| Internal consistency IC (0.25) | 1 - 5/104 = 0.952 | 1 - 8/76 = 0.895 | 1 - 6/117 = 0.949 |
| Specificity ratio SR (0.15) | 96/104 = 0.923 | 64/76 = 0.842 | 92/117 = 0.786 |
| Dependency completeness DC (0.15) | 24/24 = 1.000 | 20/20 = 1.000 | 5/6 = 0.833 |
| Section coverage SC (0.15) | 10/10 = 1.000 | 10/10 = 1.000 | 9/10 = 0.900 |
| **quant_score** | **0.931** | **0.860** | **0.855** |

The claim counts behind IC and SR are by-hand tallies (`step3-quant.md` line 16 says so); they do not change the ranking unless V1's vague count rose above 30.

## Qualitative Scoring (50% weight): 30-criterion additive binary rubric

Dimension subtotals after the position-bias resolution below (full 30-row tables with evidence are in the two pass files).

| Dimension | V1 | V2 | V3 |
|---|---|---|---|
| Completeness (5) | 4 | 4 | 4 |
| Correctness (5) | 5 | 5 | 3 |
| Structure (5) | 5 | 5 | 4 |
| Clarity (5) | 4 | 4 | 3 |
| Risk coverage (5) | 4 | 4 | 4 |
| Invariant and edge case coverage (5) | 5 | 5 | 5 |
| **Total (30)** | **27** | **27** | **23** |

Pass 1 totals were V1 28, V2 27, V3 24; pass 2 totals were V1 27, V2 27, V3 24. The three disagreements (table below) all resolve to NOT MET. That lowers V1 from 28 to 27 (C1, Completeness 5 to 4) and V3 from 24 to 23 (K2, Correctness 4 to 3; L1 was already NOT MET in pass 1, so Clarity stays 3). V2 had no disagreement. Subtotal arithmetic: V1 4+5+5+4+4+5 = 27; V2 4+5+5+4+4+5 = 27; V3 4+3+4+3+4+5 = 23.

### Edge Case Floor Check

All three variants meet 5 of 5 on criteria E1-E5 in both passes, so the floor (at least 1 of 5) is met and all three are eligible as base.

## Position-Bias Mitigation

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|---|---|---|---|---|---|
| C1 covers all R1-R10 | V1 | MET | NOT MET | disagree | NOT MET |
| K2 approaches feasible with the stated constraints | V3 | MET | NOT MET | disagree | NOT MET |
| L1 unambiguous language | V3 | NOT MET | MET | disagree | NOT MET |

The other 87 criterion-variant pairs agreed. Disagreements found: 3 of 90. Verdicts changed by re-evaluation: 3 (each took the NOT MET side, and each had evidence on that side the other pass did not weigh):

- V1 C1: V1's own scope table defers R7, adds no `worker_done` field for R5 and cuts R2 (the nine headings), so "covers all explicit requirements" is not met in substance. Pass 2 cited those deferrals; pass 1 counted them as coverage.
- V3 K2: V3 adds the secrets and gate sentences to the brief head but says existing tests pass unchanged; `tests/issue_pipeline/test_brief.py:21-30` is an exact golden of that head (`:60` compares it), so that plan cannot work as written (diff point X-005).
- V3 L1: the quoted Fixes sentence uses "fully delivers" with no definition, and the gate sentence is conditional ("If this task changes implementation and authorizes test execution"). Both are ambiguity the rubric names.

Net effect on totals: V1 27 (pass 1 minus one), V2 27, V3 23 (K2 and L1 resolved against it, pass 1's other V3 results kept).

## Combined Scoring

| Variant | quant (x 0.50) | qual (x 0.50) | variant_score |
|---|---|---|---|
| V1 opus:architect | 0.931 x 0.50 = 0.4655 | 27/30 = 0.900 x 0.50 = 0.4500 | **0.9155** |
| V2 sonnet:refactorer | 0.860 x 0.50 = 0.4300 | 27/30 = 0.900 x 0.50 = 0.4500 | 0.8800 |
| V3 haiku:qa | 0.855 x 0.50 = 0.4275 | 23/30 = 0.767 x 0.50 = 0.3833 | 0.8108 |

Ranking: V1, V2, V3. Margin V1 over V2: 0.0355 (3.55 points), inside the 5 point tiebreaker band.

### Tiebreaker

- Triggered: yes, |0.9155 - 0.8800| = 0.0355 < 0.05.
- Level 1, debate performance (points won in the Round 2 scoring matrix): V1 33, V2 8, V3 24. V1 wins by a wide margin, so Level 2 and Level 3 are not needed.
- Tiebreaker applied: yes (level 1). Evidence: `scoring-matrix.md` summary line "points won per variant".

## Selected Base: Variant 1 (opus:architect)

Score 0.9155, runner-up V2 at 0.8800. Selection rests on three things: highest quantitative score (0.931), equal-best qualitative total (27/30), and the most debate points won (33 of 65).

### Strengths to preserve from the base

- The decision table keyed to the seed brief's open questions, and the numbered ground-truth facts with file:line.
- The 655 nine-section mapping table (each of the nine sections mapped onto an existing block, with a gap column), so adopting the nine headings later is additive.
- Complete designs for the round block (validated renderer, closed `<K>` and prior-PR slots, `remaining.md` by fixed path, `blocked` when missing), the Fixes/Refs blocks and the closeout `closed_by_fixes` audit design.
- The 18-test list and the on-purpose edits to the existing pins (T16, T17).

### Strengths to incorporate from other variants

- From V2: the smaller round-block design M1 (one flag, not two), stated in `round-2-advocate-2.md`; V2's exact ordered `submit` step list with the gate before the commit; V2's brevity of sentences.
- From V3: "not run is never a pass" (a gate that cannot run or is not named gives outcome `blocked`); golden tests that go through the real `prompt` entry point rather than a copy of the template; V3's three-word closing set is NOT adopted, the nine GitHub keywords are used (INV-009).
- From the forced round on surface wording: the final wording of the three sentences (Fixes/Refs, Secrets, gate) proposed by all three advocates starting from V1's text, with plain punctuation and one text fence per sentence, so a test can pin the exact bytes.
- From the invariant probe: the four HIGH items (INV-001, INV-002, INV-007, INV-016) become required changes in the refactor plan; the MEDIUM items (INV-004, INV-008, INV-009, INV-012, INV-015) become planned changes or named risks.
