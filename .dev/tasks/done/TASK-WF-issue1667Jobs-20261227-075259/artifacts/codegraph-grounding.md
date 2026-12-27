# Codegraph grounding

## Run state

index_state: stale (changes since the index could not be measured; files are indexing and 23355 references await resolution). access: mcp. checked_at: 2026-12-27T07:45:30Z. worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1667. graph:stale, so this plan uses Grep and Read only.

## Resolved symbols

All under .dev/eval-workspaces/exp-autonomy-suite/.

- `hidden_check` run.py:419, `run_job` run.py:446, `main` run.py:519, `JobSession` run.py:140, `JOBS` run.py:44, `STANDIN` run.py:45
- `build` and `_make_repo` in sandbox.py, `collect` in sandbox.py
- `standin/claude`: `SCENARIOS`, `plan_step`, `review_step`, `build_step`, `main`
- `judge` and `_checks` in judge.py
- `repo/`: cli.py, dates.py, report.py, store.py; `jobs/J1/ISSUE.md`

## Dependents

- `_make_repo`: its one caller is `sandbox.build`; `build` is called by `run_job` and tests/test_sandbox.py.
- `hidden_check`: called by `run_job` only.
- `standin/claude` scenarios: used by run.py (`STANDIN_SCENARIO`), tests/test_standin.py, tests/test_steps.py.
- `JOBS`: the `--job` choices of `run.py job` list every folder under jobs/.

## Pre-check

The two plan reviewers read the named files and symbols. One dependent no task named was found (tests/test_limits.py:308) and is now in Task 1.
