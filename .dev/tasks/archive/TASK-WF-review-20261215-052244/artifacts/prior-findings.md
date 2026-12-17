# Re-review report of the regenerated plan TASK-WF-review-20261215-051142 (one reflect-reviewer, read-only)

Status: partial (single reviewer, no calibration, no merge, no evidence validator; the card is saved by the orchestrator, findings verbatim in meaning, long citation lists condensed).

Prior blockers: B1 resolved, B2 resolved, B3 open (third part), B4 resolved, B5 resolved.

finding_counts: {blocking: 1, label_high: 0, medium: 1, note: 2}

## Findings

- N1 Blocking (Decision). Task 1's acceptance says no function name is defined in more than one file of `SK/scripts/`, with a new test `test_no_helper_is_defined_in_two_scripts`, and the Task 1 text says no function name appears in two files. But `dispatch()` is defined in all three scripts (`promote.sh:673`, `file-tests.sh:1266`, `record.sh:1131`; the existing `dispatcher_arms` test at `tests/skills/test_release_testing_protocol.py:213-220` requires a `dispatch() {` in each) and `cmd_check` is defined in both `promote.sh:315` and `record.sh:1074`. The check fails on the unchanged scripts and cannot pass after the move, so Task 1 and the first pull request cannot meet their acceptance as written. Correction: limit the check to the helpers moved into `common.sh`, or exempt `dispatch` and the `cmd_*` functions.
- N2 Medium. After Task 1 moves `origin_repo`, the only `refuse no_origin` and `refuse upstream_origin` calls live in `common.sh`, but `refusal_tokens()` (test lines 187-199) reads only `SCRIPTS`; the test at lines 536-548 and Task 9's new rows then fail. Make `refusal_tokens` read `LIBRARIES` too.
- N3 Medium (minor label). Task 22 does not say how the prepared second branch is built or checked while the first pull request is unmerged.
- N4 Note. Task 4 says both text edits add no line, then asks for one new sentence next to the `NEXT open_pr` row; the sentence can go inside the same table cell.

Lines the reviewer read: candidate plan lines 36 to 40, 72, 138 to 142, 310 to 315; the three scripts at the lines above; `tests/skills/test_release_testing_protocol.py` lines 187 to 220, 536 to 548, 631.
