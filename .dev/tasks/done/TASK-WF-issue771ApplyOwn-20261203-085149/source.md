Issue 771: apply owner-approved amendment A5 (SUBMIT_AUTHORIZED True) with tests and doc updates

Brief (from the issue-771 worktree instruction, 2026-12-03):

Issue 771 (IronbellyOrg/IronClaude): the owner approved amendment A5 on 2026-12-03 in chat (recorded on the issue: https://github.com/IronbellyOrg/IronClaude/issues/771#issuecomment-7372570791). A5 lets a launched agent record its own pull request number. Make that change: switch SUBMIT_AUTHORIZED to True in src/superclaude/cli/issue_pipeline/handoff.py (line 527 on integration), update tests/issue_pipeline/test_handoff.py (line 816 pins the old value), and update every doc that says A5 is waiting, starting with docs/designs/issue-closeout-coordinator-route.md (F12 and the "Waiting for amendment A5" line) and any statement in src/superclaude/core/WORKER-CONTRACT.md or the sc-issue-protocol skill that full-submit is refused. Check with git grep for SUBMIT_AUTHORIZED, "amendment A5" and "A5" before editing, and trace every caller so the merge notice and merge check that this wakes still behave as the design says. R38 wording fixes belong to issue 774, not here. Never merge. Never touch SuperClaude-Org. Never stage .claude/ paths. UV only.

## Revision 1

- Replaces package: TASK-WF-issue771ApplyOwn-20261203-084224 (archived under .dev/tasks/archive/TASK-WF-issue771ApplyOwn-20261203-084224/)
- Review report: .dev/reflect/pre-issue771ApplyOwn-20261203084430/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
