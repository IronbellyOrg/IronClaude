# Base Selection (Step 3): reflect pre-execution re-review of the regenerated issue 790 plan

Variants: V1 = reviewer card 1 (analyzer lens, haiku class, `variant-1-original.md`); V2 = reviewer card 2 (qa lens, opus class, `variant-2-original.md`). Qualitative inputs: `step3-qual-pass1.md` (V1 then V2) and `step3-qual-pass2.md` (V2 then V1), each by an independent agent.

## Quantitative scoring (50% weight)

Orchestrator estimate by reading the two cards; there is no script for these metrics in this run, so treat the values as approximate (they differ by less than 0.01 and do not decide the base).

| Metric (weight) | V1 | V2 |
|---|---|---|
| Requirement coverage RC (0.30): 24 asks of the brief (5 earlier Blocking decisions, 11 earlier Medium and Note decisions, fresh walk, grading, card format parts, verdict, confidence, counts) | 23/24 = 0.96 (empty findings table cannot show the format) | 24/24 = 1.00 |
| Internal consistency IC (0.25) | 0.95 (claims "Task 9 completes the command-line tests" and "no defect" together; one claim contradicted by confirmed M1) | 0.97 (M1 "never specified" versus "never assigned to a task" wording) |
| Specificity ratio SR (0.15) | 0.80 (several generic statements: "Fully adherent", "no defect") | 0.95 |
| Dependency completeness DC (0.15) | 0.95 (cites `plan :NN` without a path key) | 1.00 (path key defined) |
| Section coverage SC (0.15): sections of the card | 6/6 = 1.00 | 4/6 = 0.67 |
| **quant_score** | **0.938** | **0.935** |

## Qualitative scoring (50% weight): 30-criterion additive binary rubric

| Dimension | V1 pass 1 | V1 pass 2 | V1 final | V2 pass 1 | V2 pass 2 | V2 final |
|---|---|---|---|---|---|---|
| Totals (30) | 21 | 16 | **20** | 29 | 29 | **29** |

Full 60-row tables with evidence are in the two pass files. Floor check (edge-case dimension at least 1 of 5): both eligible (V1 3/5 in pass 1 and 1/5 in pass 2, at the floor; V2 5/5 in pass 1 and 4/5 in pass 2).

## Position-bias mitigation

9 of 60 criterion-variant pairs disagreed between the passes (V1 seven, V2 two). Each was re-evaluated with both pieces of evidence in view; the re-evaluation is final.

| Criterion | Variant | Pass 1 | Pass 2 | Final | Reason |
|---|---|---|---|---|---|
| completeness.2 edge cases and failure scenarios | V1 | MET | NOT MET | MET | The task-by-task failing-test walk and the round-50 and space cases are edge and failure scenarios of the plan (weak) |
| correctness.2 technical claims true | V1 | NOT MET | MET | NOT MET | "Task 9 completes the command-line tests" and "no new defect" are contradicted by confirmed M1 (T10 refusal case assigned to no task, round-2 advocate 2, `orca_worktree.py:209-212`) |
| correctness.5 claims supported | V1 | MET | NOT MET | NOT MET | "Fully adherent: 48" and the zero-defect conclusion carry no per-unit evidence |
| invariant.1 collection boundaries | V1 | MET | NOT MET | MET | Names round-50 and the numeric string with a space as plan-owned boundary cases (weak) |
| invariant.5 interaction effects | V1 | MET | NOT MET | MET | The walk covers the Task 7, 8, 9 interplay (the unselected block), though it misses the M1 gap |
| risk.3 failure modes of running the plan | V1 | MET | NOT MET | MET | The per-task walk is a failure-mode analysis (its conclusion is wrong, its method is not) |
| risk.4 external dependencies | V1 | MET | NOT MET | MET | Checks the keys, brief and closeout tests that the plan lists (does not find the files outside the six) |
| invariant.1 collection boundaries | V2 | MET | NOT MET | MET | M1 names the empty prior list (round 2 with no prior), the repeated prior and the block count 13 to 14 |
| risk.1 three risks with probability and impact | V2 | NOT MET | MET | NOT MET | Impact is stated for each Medium, probability only implied; both cards left probability out, so one standard is used |

Net effect: V1 21 and 16 resolve to 20; V2 29 and 29 stay 29.

## Combined scoring

| Variant | quant (x 0.50) | qual (x 0.50) | variant_score |
|---|---|---|---|
| V1 reviewer 1 (analyzer, haiku) | 0.938 x 0.50 = 0.469 | 20/30 = 0.667 x 0.50 = 0.333 | 0.802 |
| V2 reviewer 2 (qa, opus) | 0.935 x 0.50 = 0.4675 | 29/30 = 0.967 x 0.50 = 0.483 | **0.951** |

Margin V2 over V1: 0.149, outside the 5 point tiebreaker band. Tiebreaker applied: no. Debate points won (scoring matrix): V2 9, V1 0, BOTH 7, unresolved 1.

## Selected base: Variant 2 (reviewer 2, qa lens, opus class)

Rationale: highest combined score, highest qualitative total (29 against 20 of 30), and its four Medium findings were checked by both advocates against the plan: three stand at Medium (M1, M2, M3) and one drops to Note (M4, round-2 advocate 2).

### Strengths to preserve from the base
- The findings table with evidence and fix wording for M1 to M3 and the Notes N1 to N5.
- The earlier-findings decisions with plan line evidence, and the "checked and found no defect" list.

### Strengths to incorporate from the other card
- From V1: the task-by-task static result table (Tasks 1 to 11) and its confirmation that the unselected `round` block leaves round-1 renders unchanged (`orca_worktree.py:877-889`).
- From the debate (advocate 2, Round 2): M4 regraded from Medium to Note; M3 narrowed (only the gap between the Goal and what Task 10 proves, since no actual break was found in the other test files); M1 wording "never assigned to a task"; N3, N4, N5 recorded as agreed by both (BOTH).
- From the invariant probe: any finding it adds (see `invariant-probe.md`).
