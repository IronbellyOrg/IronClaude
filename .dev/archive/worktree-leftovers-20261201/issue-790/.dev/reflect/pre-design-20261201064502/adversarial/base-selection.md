# Base Selection (Step 3): reflect pre-execution review of the issue 790 plan

Inputs: `step3-quant.md`, `step3-qual-pass1.md`, `step3-qual-pass2.md`, `scoring-matrix.md`, `step3-rubric.md`. Variants: Variant 1 = reviewer card 1 (analyzer lens, haiku class, `variant-1-original.md`); Variant 2 = reviewer card 2 (qa lens, opus class, `variant-2-original.md`).

## Quantitative Scoring (50% weight)

| Metric (weight) | V1 | V2 |
|---|---|---|
| Requirement coverage RC (0.30), against R1-R9 | 8.5 / 9 = 0.944 | 9 / 9 = 1.000 |
| Internal consistency IC (0.25) | 1 - 4/16 = 0.750 | 1 - 4/20 = 0.800 |
| Specificity ratio SR (0.15) | 10 / 16 = 0.625 | 19 / 20 = 0.950 |
| Dependency completeness DC (0.15) | 30 / 30 = 1.000 | 74 / 74 = 1.000 |
| Section coverage SC (0.15) | 5 / 5 = 1.000 | 4 / 5 = 0.800 |
| **quant_score** | **0.865** | **0.9125** |

## Qualitative Scoring (50% weight): 30-criterion additive binary rubric

| Dimension | V1 pass 1 | V1 pass 2 | V1 final | V2 pass 1 | V2 pass 2 | V2 final |
|---|---|---|---|---|---|---|
| Completeness (5) | 3 | 3 | 3 | 5 | 5 | 5 |
| Correctness (5) | 3 | 3 | 3 | 5 | 5 | 5 |
| Structure (5) | 4 | 5 | 5 | 4 | 5 | 5 |
| Clarity (5) | 2 | 2 | 2 | 5 | 5 | 5 |
| Risk coverage (5) | 2 | 3 | 2 | 3 | 3 | 3 |
| Invariant and edge case coverage (5) | 3 | 3 | 3 | 5 | 5 | 5 |
| **Total (30)** | 17 | 19 | **18** | 27 | 28 | **28** |

Full 30-row tables with evidence are in the two pass files.

### Edge Case Floor Check

V1 meets E2, E4 and E5 (3 of 5); V2 meets 5 of 5. The floor (at least 1 of 5) is met by both, so both are eligible as base.

## Position-Bias Mitigation

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|---|---|---|---|---|---|
| Q5 monitoring or validation mechanism for risk detection | V1 | NOT MET | MET | disagree | NOT MET |
| T4 navigation aids (ids, cross-references) | V1 | NOT MET | MET | disagree | MET |
| T5 follows the conventions of the artifact type | V2 | NOT MET | MET | disagree | MET |

Disagreements found: 3 of 60 criterion-variant pairs. Verdicts changed by re-evaluation: 3 relative to one of the passes (Q5 took pass 1's side, T4 and T5 took pass 2's side).

- V1 Q5: NOT MET. The cited text "The check must compare template text with template text" is a fix wording for F4, not a mechanism that detects the risk after the fix.
- V1 T4: MET. The criterion accepts cross-references; card 1 numbers its findings (F1, F2, F4, F5), cross-references the Tier 1 card's F3 in its own section, and cites plan lines per finding.
- V2 T5: MET. Card 2 follows the card format the reviewer prompt defined (id, grade, claim, evidence, consequence). Pass 1 judged it against a Category column that the prompt never asked for.

Net effect on totals: V1 17 and 19 resolve to 18; V2 27 and 28 resolve to 28.

## Combined Scoring

| Variant | quant (x 0.50) | qual (x 0.50) | variant_score |
|---|---|---|---|
| V1 reviewer 1 (analyzer, haiku) | 0.865 x 0.50 = 0.4325 | 18/30 = 0.600 x 0.50 = 0.3000 | 0.7325 |
| V2 reviewer 2 (qa, opus) | 0.9125 x 0.50 = 0.4563 | 28/30 = 0.933 x 0.50 = 0.4667 | **0.9229** |

Margin V2 over V1: 0.1904 (19.0 points), well outside the 5 point tiebreaker band. Tiebreaker applied: no. Debate performance for reference (`scoring-matrix.md`): V2 27 points, V1 9, BOTH 16, 2 unresolved.

## Selected Base: Variant 2 (reviewer 2, qa lens, opus class)

Selection rationale: highest quantitative score (0.9125 against 0.865), highest qualitative total (28 against 18 of 30), most debate points won (27 against 9). Its findings carry file:line evidence, a verdict per card finding, an order walk task by task and an explicit list of what was checked.

### Strengths to preserve from the base

- The task-by-task order walk (which new tests pass or fail after each task) and the pinned-test review.
- Findings F1, F2, N1 (with its overstated conclusion corrected, see below), N2 and the refutation of F3 with evidence.
- N3, N4, N5 (acceptance checks missing for the docstring sentence, the header comment, and the coverage matrix rows) and the Notes N6, N7.
- The "what would make it PASS" list.

### Strengths to incorporate from the other card and the debate

- From V1: finding F4 (Task 3 compares a rendered step 1, with `<R>` replaced, against the raw template line, so the byte-equality check cannot pass). Card 2 missed it; both advocates and the diff analysis verify it TRUE.
- From the Round 2 debate: the exact one-line replacement wordings for F1, F2, F4 and F5, as corrected by advocate 2 (the F5 wording must not leave an unbalanced backtick; F2 holds only if the plan says tasks run in numeric order).
- From the Round 2 debate: the new defect that Task 3's "lines 39-42" and similar line references go stale after Task 2 inserts a line into the same template (advocate 2).
- Correction to the base: N1's conclusion is overstated ("Task 6 cannot pass"); only the command-line cases of T10 pass early, the test as a whole still fails at Task 6 until Task 8 (diff analysis C-010).
- Grading: both cards graded F1, F2, F4 and F5 as Blocking in the debate; N1, N3 as Medium; N4 as Note (Round 1 positions of both advocates).
