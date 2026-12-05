# Reflect report (UC-1, pre-execution): plan TASK-WF-design-20261204-170620

**Mode**: pre. **Tier reached**: 2 (forced by `coverage_degraded: parsed-sparse`; calibrated Tier 1 confidence 0.64, below 0.85). **Verdict**: FAIL. **Status**: partial.
**Plan**: .dev/tasks/to-do/TASK-WF-design-20261204-170620/TASK-WF-design-20261204-170620.md
**Spec**: .dev/tasks/to-do/TASK-WF-design-20261204-170620/source.md
**Merged review**: .dev/reflect/pre-design-20261204171036/adversarial/adversarial/merged-output.md (adversarial merge, convergence 1.0, not a fallback)
**Finding counts**: blocking 4, label_high 0, medium 8, note 9.

## Summary

Two reviewers (opus analyzer, haiku qa) and an adversarial merge found four blocking defects in the plan, all about tests and checks that would fail or are missing. The plan's content for the owner's standing order matches section 0 of the spec.

## Coverage

- Pass 1 (labeled IDs): 0 parsed. Pass 2: 13 inferred rows, 11 matched by word containment (union 0.8462). Unmatched: INF-007 (source.md:26) and INF-012 (source.md:39), both word-overlap misses carried by Tasks 4 to 6 and the Constraints.
- Section 0 of the spec is covered except the paper accounting run (F8) and the 15-file regression run (F4).
- Best-practice grade: 3 of 5 (both reviewers).

## Blocking findings (each with the change the plan needs)

- F1 (Decision). Task 3 adds a ninth standing-orders bullet `2026-12-04 (O9): ...` but `_check_standing_orders` asserts the bullet count equals `len(STANDING_ORDERS)` (8, message "eight order bullets"), so Task 3's own pytest run fails and no task adds an O9 row. Evidence: tests/skills/test_worker_contract.py:4485-4568, tests/skills/test_worker_contract.py:4583-4588, tests/skills/test_worker_contract.py:4601-4618; plan line 63 and line 68. Change: Task 3 also edits the test file, appends an O9 row whose key phrase and limits occur in no O1 to O8 bullet (not "without asking", which O1 uses), changes "eight order bullets" to "nine order bullets", and places the O9 bullet after O8 (src/superclaude/core/WORKER-CONTRACT.md:316) and before the closing sentence at src/superclaude/core/WORKER-CONTRACT.md:318.
- F2 (Decision). Task 6's `test_settlement_vocabulary_is_closed` allows exactly the marks, codes and `by-dispatch`, but Task 1 requires the backticked state `waiting-on-person`. Evidence: plan line 35 and line 96; source.md:195, source.md:325. Change: add `waiting-on-person` to the allowed set, or state the exact token pattern.
- F3 (Missing). The spec's `test_closeout_design_records_terminal_settlement` is dropped without a reason. Evidence: source.md:328; plan line 96 and line 111; tests/skills/test_worker_contract.py:4666-4679 checks only line 3 and the F12 row. Change: Task 6 adds it as a sixth test and depends on Task 7, or states why it is dropped.
- F4 (Missing). source.md:366 says to run the 15-file regression group before committing; no task does, and the plan's widest run is four files (plan line 68). Change: a final acceptance step runs the 15 files named at source.md:352 and requires them to pass against the recorded baseline.

## Medium findings

- F5. Task 1 says `terminal-retained` carries "one of the eight codes" but lists six (plan line 35; source.md:83-94). Fix: "one of the six codes".
- F6. Line 446 has two consent clauses; Task 3's exception covers only the first (src/superclaude/core/WORKER-CONTRACT.md:446; plan line 63).
- F7. `test_closure_clause_text_is_unchanged` must search for the full command `orca terminal close` (src/superclaude/core/WORKER-CONTRACT.md:439), not the words "terminal close" that Task 1 requires in the block (plan line 33).
- F8. The paper accounting run kept by source.md:17 has no task step; Task 5 lacks row B and the revised totals (source.md:330-342; plan line 86).
- F9 to F12 (found by the invariant probe): no hand-back clearing rule for "no hand-back pending"; a reopened `not-releasable` mark has no named return state; "every retry is a new Task" rests on the "every retry is a new Task (WC-6)" clause of the dependent-Task bullet at src/superclaude/core/WORKER-CONTRACT.md:328 while adoption rows allow one Dispatch per issue and stage (src/superclaude/core/WORKER-CONTRACT.md:431, src/superclaude/core/WORKER-CONTRACT.md:434); the releasable-row test never checks for an open S14 ask (src/superclaude/core/WORKER-CONTRACT.md:139).

## Notes

Nine notes (F13 to F21) are listed in the merged review; none changes a decision or check.

## Not checked

No test, lint or sync check was run; F1 and F2 come from reading the test code. Live Orca behaviour and whether issue 1209 has landed are unverified. Reviewer 2 self-reported an unconfirmable runtime model; the calibrator class equals the executor class (`calibrator_diversity: degraded`).
