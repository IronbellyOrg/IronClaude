# Remediation: Troubleshoot Report (issue_criteria.py append deletes handed-off lines)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1612/.dev/troubleshoot/bug-issue-criteria-append-deletes-handed-20261222175204/REPORT.md

## Summary

`cmd_append` in `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` filters the whole target for the handed-off header line and every handed-off record line (lines 577-583), so a fenced example and an unrelated record disappear even when the target has no criteria block. The fix removes only the header and the records directly after each replaced block. A captured repro shows both lines deleted with `replaced: 0`. The record format, the `_handed_off_lines` reader and the repository-splitting rule do not change. Impact warning: `cmd_append` has 1 production dependent in the index (`build_parser`, the subcommand callback registration), index stale, so treat the count as a floor.

## Files

- `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` — delete the whole-file filter at 578-583 and, in the block-replacement branch of `cmd_append`, drop each replaced block plus the contiguous run of lines directly after it that equal `_HANDED_HEADER` or match `_HANDED_LINE`; optional docstring clause at lines 17-20.
- `tests/skills/test_issue_criteria.py` — add regression tests: a fenced handed-off example and an unrelated record in a target with no block survive an append whose source has no records (this test fails on today's code); the same with a block present, where only the run directly after the block goes; two blocks each followed by a record run, where both runs go and one block remains.

## Acceptance

- The new fenced-example test fails on the unfixed code and passes after the fix, shown by `uv run pytest tests/skills/test_issue_criteria.py -v`.
- The existing tests in `tests/skills/test_issue_criteria.py` keep passing, including the handed-off carry test, the two-block test and the fenced-block test.
- `make lint` and `make verify-sync` pass.
- The change is limited to the files listed under Files, plus the development copy refreshed by `make sync-dev`, which is never staged.
- The handed-off record format, `_handed_off_lines`, `_HANDED_HEADER`, `_HANDED_LINE` and the repository-splitting rule stay unchanged.
- No new lint or type errors introduced.

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1612/.dev/troubleshoot/bug-issue-criteria-append-deletes-handed-20261222175204/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1612/.dev/troubleshoot/bug-issue-criteria-append-deletes-handed-20261222175204/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-1612/.dev/troubleshoot/bug-issue-criteria-append-deletes-handed-20261222175204/tier1-hypothesis.md
- Impact report: /home/coder/workspaces/worktrees/IronClaude/issue-1612/.dev/troubleshoot/bug-issue-criteria-append-deletes-handed-20261222175204/impact/impact.md
- Issue summary with the acceptance criteria REQ-1612001, REQ-1612002 and REQ-1612003: /home/coder/workspaces/worktrees/IronClaude/issue-1612/.dev/issues/1612/issue-summary.md

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261222-180314 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261222-180314/)
- Review report: .dev/reflect/pre-remediationSourc-20261222180455/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 2

- Replaces package: TASK-WF-remediationSourc-20261222-184734 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261222-184734/)
- Review report: .dev/reflect/pre-remediationSourc-20261222180455/final-review-report.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
