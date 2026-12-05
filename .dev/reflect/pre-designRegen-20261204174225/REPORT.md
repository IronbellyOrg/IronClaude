# Reflect report (UC-1, pre-execution), second review: plan TASK-WF-designRegen-20261204-174057

**Mode**: pre. **Tier reached**: 2 (forced by `coverage_degraded: parsed-sparse`; calibrated Tier 1 confidence 0.73). **Verdict**: FAIL. **Status**: partial.
**Plan**: .dev/tasks/to-do/TASK-WF-designRegen-20261204-174057/TASK-WF-designRegen-20261204-174057.md
**Spec**: .dev/tasks/to-do/TASK-WF-designRegen-20261204-174057/source.md
**Merged review**: .dev/reflect/pre-designRegen-20261204174225/adversarial/adversarial/merged-output.md (adversarial merge, convergence 0.93, status partial, not a fallback)
**Earlier review**: the first plan failed with 4 blocking findings (.dev/reflect/pre-design-20261204171036/REPORT.md); this plan replaced it.
**Finding counts**: blocking 2, label_high 0, medium 5, note 0 (the notes and dismissed items are listed in the merged review).

## Summary

The replacement plan fixes all four blocking findings and the medium findings of the first review. Two blocking gaps remain, both about a missing test pin on the words that tie the new standing order to contract line 446. Five medium findings do not block.

## Blocking findings (with the plan change each needs)

- B1 (Missing). Revision 1 item F1 requires the ninth standing-orders test row's limits to include the words that name the line 446 clause. Task 4 has only a placeholder for the limit clauses and no acceptance criterion requires that limit. Evidence: .dev/tasks/to-do/TASK-WF-designRegen-20261204-174057/source.md:442, source.md:19; plan line 75, line 68. Change: Task 4's row names one limit that is the O9 bullet's own paraphrase of the line 446 clause (not a substring of the key phrase, occurring only in the O9 bullet), and Tasks 3 and 4 gain acceptance criteria for it.
- B2 (Missing; graded by an orchestrator ruling at 70 percent confidence, the debate had agreed Medium). Section 0 requires a test that the line 446 clause names the standing order, but the planned `test_line_446_clause_names_the_standing_order` checks only the half of the clause that names the sub-bullet. Deleting "under the owner's standing order of 2026-12-04" from line 446 alone fails no check. Evidence: source.md:26, source.md:19; plan line 120, line 67; tests/skills/test_worker_contract.py:5346-5349. Change: the test asserts the full text "except the terminal release of the Terminal settlement sub-bullet, under the owner's standing order of 2026-12-04" ending before ": every step below", and Task 3's acceptance says the same.

## Medium findings

- M1. The new Never entry does not admit the release on the person's own order and has no scope (plan lines 39 and 64; src/superclaude/core/WORKER-CONTRACT.md:48 and src/superclaude/core/WORKER-CONTRACT.md:116). It fails safe.
- M2. Task 1 dropped the rule that a row Orca shows `retained` gets `not-releasable` (source.md:195).
- M3. Task 9 copies only the paper-run totals into the pull request description, not the rows (source.md:452).
- M4. Paper-run row B has no walkthrough case that pins `person-kept` (plan line 110 and line 135).
- M5. The sentence that a "no" to cleanup never stops a release is not pinned by a test (plan line 55).

## Not checked

No test was run. Whether the installed Orca worker list has the fields the plan relies on is unverified. Reviewer 2 self-reported an unconfirmable runtime model, and the calibrator class equals the executor class (`calibrator_diversity: degraded`).
