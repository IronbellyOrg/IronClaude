# Reflect report: pre-execution review of the plan for issue 1384

Run id: rt1384-pre1. Mode: pre (UC-1). Date: 2026-12-15 (US Central 2026-12-14 evening). Engine: panel (default). Tier reached: 2.
Spec: ./source.md. Plan: ./TASK-WF-review-20261215-045516.md (22 tasks, 5 phases).

**Status: partial.** Read this first.

- Run: Tier 1 card (inline fallback, calibrated 0.55 by `confidence-calibrator`), Tier 2 panel of two reviewers (the `@wonsol` resolution holds two reviewers in an anthropic-only run; third slot skipped), both cards collected.
- NOT run, for cost: blind calibration of the two reviewer cards, the clustering and citation pre-check commands, the `sc-adversarial-protocol` merge, and the evidence-validator gate. The findings below are the two cards read and merged by hand by the orchestrator, and every cited line was re-read by the orchestrator for the blocking findings (see Verification). Because the merge and the validator did not run, `merge_method` is not set and no promotion applies (planning package, UC-1).
- Identity: reviewer 2 was dispatched on the haiku class but its self-report names another model (`identity_mismatch_suspected: true`). Executor class unknown (`executor_class_resolved: false`): the anti-self-confirmation guarantee is weakened.

## Tier decision

Rule 4 of the rubric fired (S_domains of 3 or more: scripts, tests, docs and skill text). Calibrated confidence of the T1 card 0.55 (rule 6 would also fire).

## Coverage

Parsed requirements R-01 to R-27: 27 of 27 mapped to a task. Inferred rows INF-001 to INF-012 (the change list): 12 of 12 mapped. Unmapped: 0. `coverage_pct` 1.0, `coverage_pct_union` 1.0.

## Findings (merged from the two cards)

Blocking (5 after merging duplicates):

- B1 Cap tests versus text additions (reviewer 1 F1, reviewer 2 F1). Tasks 6 to 14 add text and require the protocol, template and command tests to pass, but the line-cap assertions stay until pull request 1381 merges; `parent-body.md` is already at its 20-line test budget. Only Task 22 waits for 1381. Verified: `tests/skills/test_release_testing_protocol.py:58-60,268-271`, `tests/skills/test_release_testing_templates.py:28-37`.
- B2 Task 15 runner (reviewer 1 F2, reviewer 2 F3). `SK/templates/catalogue.md:3` has no runner column and `SK/scripts/file-tests.sh:1056` sets `R_RUNNER=agent` for every cross-cutting row, so editing the step file's `Runner:` line changes nothing in the filed issue, and a catalogue to step-file runner comparison has nothing to read. Verified by reading both files.
- B3 Task 1 versus the dispatcher check (reviewer 2 F2; reviewer 1 F6 adds that the function list is incomplete). `tests/skills/test_release_testing_protocol.py:213-220` (`dispatcher_arms`) requires a `dispatch() {` in every file of `SCRIPTS`; adding `common.sh` to `SCRIPTS` breaks it. `expand_rows` also needs `human_rows`, `neutral`, `load_steps`, `step_entries`, `criteria_text`, `lookup_login`, `append_row` and the module state at `file-tests.sh:881-896`; the three `parse_flags` and `usage_error` copies differ.
- B4 Task 9 `E-FOREIGN-REPO` has no detection rule (reviewer 1 F3). Existing logic (`scripts/release_prep.py:112-118`) knows only not-GitHub and upstream.
- B5 Pull request split contradicts Task 4 (reviewer 2 F4, reviewer 1 F9). Task 22 lets the script pull request carry only the `common.sh` table row of `SK/SKILL.md`, but Task 4 rewrites a `SK/SKILL.md` reaction row and `SK/refs/promote.md`.

Medium (non-blocking, recorded, not repaired):

- M1 `tests/skills/test_worker_contract.py` classifies every git or gh verb line by path (lines 3170-3201, 4687-4691); Tasks 1 and 4 do not run it in their acceptance (reviewer 1 F4).
- M2 Task 10's wave table removes the `**Wave 0` and `**Wave 1` text that `tests/skills/test_release_testing_protocol.py:389-399` slices on (reviewer 1 F5).
- M3 Task 13 says the header-phrase pins at test lines 799-813 move to the ref, but they pin the script headers that Task 13 keeps (reviewer 1 F7).

Note:

- N1 Task 14 cites "the 100 per page limit named in file-tests.sh"; the file names 500 and 1000 (`file-tests.sh:334,770`) (reviewer 1 F8).
- N2 Task 4 does not say that under `--worktree` pr-submit skips graph context and the oversized-pull-request fallback review, which changes what row R1 covers (reviewer 1 F10).

`finding_counts: {blocking: 5, label_high: 0, medium: 3, note: 2}`.

## Verification of the blocking findings (orchestrator)

B2 and the catalogue facts read at `SK/templates/catalogue.md:3` and `SK/scripts/file-tests.sh:1040-1061`; B1 at the cited test lines (reviewer 1 read them; the plan text at Constraints and Task 22 read by the orchestrator); B3 at `tests/skills/test_release_testing_protocol.py:213-220`. B4 and B5 are read from the plan text.

## Recommended action

Route: `regenerate` (blocking count 5 is 4 or more). Fix B1 to B5 in a new package; fold M1 to M3 and N1 to N2 into the new plan only where the same sentence is rewritten for a blocker (Medium and Note findings are never repaired on their own).
