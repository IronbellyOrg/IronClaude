# Codegraph grounding for TASK-WF-issueBodyRev1-20261211-190711

## Run state

Carried over from the same run (one readiness check per run, not repeated): see `.dev/tasks/archive/TASK-WF-issueBody-20261211-182839/artifacts/codegraph-grounding.md` after the archive step, `.dev/tasks/to-do/TASK-WF-issueBody-20261211-182839/artifacts/codegraph-grounding.md` before it.

- index_state: stale (token `graph:stale`), checked_at 2026-12-11T18:29:00Z, worktree_root and projectPath `/home/coder/workspaces/worktrees/IronClaude/issue-950-wp`, access mcp but no lookup used; the floor (Grep, Glob, Read) is normal evidence.
- degraded: graph:stale

## Resolved symbols

Same files and symbols as the first plan, re-read by the reviewers of the first plan (cards under `.dev/reflect/pre-issue1305-20261211183411/reviewer-cards/`). Added by the review: `src/superclaude/cli/pipeline/process.py` lines 178 to 180 (environment copy that keeps `ORCA_TERMINAL_HANDLE`), `tests/hooks/test_worker_stop_guard_identity.py` lines 88 to 93 (`bindir.mkdir(exist_ok=True)` then `symlink_to`), `src/superclaude/hooks/scripts/worker-stop-guard.sh` lines 72 to 98 (mode resolver: file `off`, then variable, then file value), line 19 (`exec 2>/dev/null`) and lines 290 to 291 (`mkdir -p "$dir"` inside `wsg_append`).

## Dependents

As in the first plan, plus: `tests/hooks/test_worker_stop_guard.py::test_enforce_mode_never_blocks` (no `orca` on its PATH, passes unchanged), `tests/hooks/test_worker_stop_guard_identity.py::test_enforce_mode_still_prints_nothing_and_allows` (the one test that breaks and is replaced), `docs/user-guide/freshness-hooks.md` lines 66 to 80.

## Pre-check

Read-only check on 2026-12-11 with Grep, Glob and Read (floor; index_state stale). Result: 6 tasks, 0 failures; the two reviews of this run (reports under `.dev/reflect/pre-issue1305-20261211183411/` and `.dev/reflect/pre-issue1305-r2-20261211191556/`) re-read every file, symbol and line the tasks name.

- Every file named by a task exists (the script, the three hook test files, the fixture, the three documents, `src/superclaude/cli/pipeline/process.py`, `src/superclaude/cli/install_hooks.py`); new files are created by their tasks.
- Dependents the tasks do not name yet, found by the second review: `src/superclaude/cli/install_hooks.py` line 103 (comment "log-only, silent") and the docstring of `tests/hooks/test_worker_stop_guard.py` line 1; both are implementer notes in the second report (N1), not plan edits.
- Limits recorded in Constraints: no stat rule for S6 (owner ruling A), a headless child can inherit the terminal handle (inferred in part), pending `ask` and `worker_done` versus acknowledgement are not visible to the hook.
