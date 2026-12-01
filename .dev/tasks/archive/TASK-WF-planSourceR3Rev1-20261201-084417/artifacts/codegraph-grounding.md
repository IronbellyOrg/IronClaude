# Codegraph grounding (TASK-WF-planSourceR3Rev1-20261201-084417)

## Run state

Same run as the superseded package TASK-WF-planSourceR3-20261201-082015 (one readiness check per run, not repeated): index_state fresh (checked 2026-12-01T08:20Z), access mcp, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-923, tokens none. The branch was fast-forwarded to origin/integration (6cc2e829) before this package was written; the plan names no code symbol except `band` and `FACTORS` of `scripts/complexity_facts.py`, which no task changes.

## Resolved symbols

Files resolved with Glob, Grep and Read: `docs/reference/complexity-framework.md`, `docs/reference/complexity-evaluator-evaluation.md`, `docs/reference/README.md`, `.dev/issues/923/{blind-rescore,holdout-rescore,breadth-fix}.md`, the scratch inputs in `/tmp/impl923/{blind,holdout}/`, and `Makefile` (the verify-sync agent-mirror loop at lines 203 to 208 and its exit at 348 to 352).

## Dependents

No symbol is changed. `band` and `FACTORS` keep their callers (`tests/complexity_facts/test_complexity_facts.py` and the two copied comparison scripts).

## Pre-check

Each file a task names exists. The two quoted sentences Task 6 and Task 7 replace are present in the evaluation document (gate 3, gate 5, the Clay row, line 87, entry 4); `make sync-dev` then `make verify-sync` exits 0 in this worktree (checked 2026-12-01); `git diff --name-only HEAD` lists only the four staged `.dev/issues/923/` files before the plan runs.
