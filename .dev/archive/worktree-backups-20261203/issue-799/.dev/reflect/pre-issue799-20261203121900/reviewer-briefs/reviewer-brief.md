# Reviewer brief: UC-1 pre-execution audit (issue 799)

You are a read-only reviewer. Audit ONLY: is the plan a complete and correct way to deliver the spec? Do not run commands. Report findings as a list; each finding: id, severity (Blocking / Medium / Note), plan or spec quote with file:line, why it matters (what changes if corrected). A finding is Blocking only if correcting it changes a requirement, acceptance check, or would make the executor produce a wrong outcome, or breaks existing tests. Wording-only defects are Notes. Say plainly if you find no defect and list what you checked.

Files (all in /home/coder/workspaces/worktrees/IronClaude/issue-799):
- Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-121502/source.md (and the issue text reproduced in .dev/issues/799/issue-summary.md; the full issue body is quoted below)
- Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-121502/TASK-WF-issueSummary-20261203-121502.md
- Code the plan edits: src/superclaude/core/WORKER-CONTRACT.md (the `**Not-done result.**` bullet, one long line near line 423) and tests/skills/test_worker_contract.py (see `_duties()` near line 4344, `_PM_PHRASES` near line 4900, `_post_merge_block()` near line 4876).

## Coverage matrix (orchestrator, Pass 2 inferred rows; the spec has no labeled IDs)

- INF-001 Extend existing Not-done duty; same idle agent, same worktree, no new worker or Task: Constraints, Task 2, Task 3
- INF-002 Round n starts on fresh branch `issue-<N>-r<n>` from the current base, merged branch untouched: Task 2
- INF-003 Reject tracked changes, untracked alone allowed (`git status --porcelain --untracked-files=no`): Task 1
- INF-004 Name failed worktree check `worktree_unusable`: Task 1
- INF-005 Name agent's failed or blocked re-plan `replan_failed`: Task 3
- INF-006 Record each exact `HANDBACK STOPPED` line in run note and tell person in chat, no entry, no GitHub write: Task 1, Task 3
- INF-007 One contract test pins both stop lines and the branch clause: Task 4
- INF-008 Live second-round fixture explicitly dropped: Constraints, Task 4 (single test)
- INF-009 (cheatsheet note) coordinate with terminal settlement so the same agent stays available: not a task, judged a note

## Exact lines the issue requires

- `HANDBACK STOPPED issue=<N> pr=<PR> round=<n> why=replan_failed: /sc:workflow --plan --remaining failed; no worker started`
- `HANDBACK STOPPED issue=<N> pr=<PR> round=<n> why=worktree_unusable: the issue's worktree is missing or not clean; no worker started`
- Done when: the Not-done duty names both stops with the exact lines and the fresh-branch clause `issue-<N>-r<n>`, and one contract test in tests/skills/test_worker_contract.py pins both stop lines and the branch clause.

## Things worth checking

- Do the plan's pinned-phrase promises match the real phrases in `_PM_PHRASES["not_done"]` and `["exception_limits"]`? Would an edit as described make any existing test fail?
- Is the test lookup the plan describes (the `_duties()` line containing `**Not-done result.**`) correct for this file, given `_post_merge_block()` and `_bullet()` helpers?
- Does the plan invent requirements, paths or APIs not in the spec or repo?
- Is any requirement silently dropped?

## Codegraph run state

index_state: not fresh (pending references); use Grep and Read only.
