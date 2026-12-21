# Remediation: Troubleshoot Report

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1465/.dev/troubleshoot/bug-repaired-ids-recursionerror-20261220220921/REPORT.md

Impact warning (sc:impact-protocol, depth 2, index fresh): `_repaired_ids` has 2 production callers (`_repaired_from`, `_install`), both using the result only as a set difference, and two more production symbols depend on it at hop 2 or more (`_mirror_path`, `copy_mirror`).

## Summary

A line nested 100000 levels deep that contains the text "repaired" makes `json.loads` raise `RecursionError` at `src/superclaude/cli/asks/decision_store.py:744` inside `_repaired_ids`, because the handler at line 745 lists only `ValueError`. This was reproduced in this worktree before any change. The supported fix is to catch `(ValueError, RecursionError)` there, as the neighbouring `_ask_ids` already does at line 764, plus a regression test. Calibrated confidence is 0.92, so the run stopped at Tier 1.

## Files

- `src/superclaude/cli/asks/decision_store.py`: widen the handler at line 745 to `except (ValueError, RecursionError):  # a damaged line may be anything`; no other line changes
- `tests/asks/test_decision_store.py`: add the regression tests; this is the issue's second allowed file, and no other file may be edited (in particular not `tests/asks/test_decision_rollup.py`, not `src/superclaude/cli/asks/module.py`, and nothing under `.claude/`)

## Acceptance

- REQ-1465001: unreadable, deeply nested lines are skipped during repair-event scanning, and mirror selection or comparison continues using the remaining readable lines
- REQ-1465002: a deeply nested damaged line containing the text "repaired" does not cause the repair-event scan or the mirror copy to raise `RecursionError`
- REQ-1465003: existing mirror selection and divergence behavior remains intact for readable lines
- Test to verify: a new test in `tests/asks/test_decision_store.py` builds a line of 100000 opening brackets, the text "repaired" in quotes and 100000 closing brackets, followed by a newline and one readable `{"event": "repaired", "event_id": "r1"}` line, and asserts that `_repaired_ids` returns only the readable id (the test needs `_repaired_ids` imported from `superclaude.cli.asks.decision_store`, which that test file does not import today)
- Test to verify: a second new test in the same file copies a mirror through `copy_mirror` from a source whose damaged line holds the deep nesting, with a diverged mirror in place, and asserts that no exception is raised and the existing selection result for the readable lines is unchanged; the mirror fixtures live in `tests/asks/test_decision_rollup.py` and must be imported or rebuilt in `tests/asks/test_decision_store.py` without editing the rollup file
- Both new tests fail before the source change (RecursionError) and pass after it
- Existing tests in `tests/asks/test_decision_store.py` and `tests/asks/test_decision_rollup.py` still pass
- The change is limited to the files listed under Files
- No new lint or type errors introduced; run the repository's lint and test commands named in its Makefile (`make lint`, `make test`, `make verify-sync`)

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1465/.dev/troubleshoot/bug-repaired-ids-recursionerror-20261220220921/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1465/.dev/troubleshoot/bug-repaired-ids-recursionerror-20261220220921/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-1465/.dev/troubleshoot/bug-repaired-ids-recursionerror-20261220220921/tier1-hypothesis.md
- Impact report: /home/coder/workspaces/worktrees/IronClaude/issue-1465/.dev/troubleshoot/bug-repaired-ids-recursionerror-20261220220921/impact/impact.md
- Repro (before the fix, fails with RecursionError): /home/coder/workspaces/worktrees/IronClaude/issue-1465/.dev/troubleshoot/bug-repaired-ids-recursionerror-20261220220921/repro_test.py
- Issue summary: /home/coder/workspaces/worktrees/IronClaude/issue-1465/.dev/issues/1465/issue-summary.md

## Out of scope (follow-ups, not part of this plan)

- `src/superclaude/cli/asks/module.py` lines 343 to 361: one try block covers the whole mirror copy loop, so one bad source stops the copies for later sources and the cause is not recorded
- `src/superclaude/cli/asks/decision_store.py` line 213: `_scan` catches only `ValueError` on `json.loads`, the same gap on the append path

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261220-222550 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261220-222550/)
- Review report: .dev/reflect/pre-remediationSourc-20261220222731/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-remediationSourc-20261220-231944 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261220-231944/)
- Review report: .dev/reflect/pre-remediationSourc-20261220222731/rereview-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
