# Codegraph grounding

## Run state

- index_state: stale (indexing in progress after the branch switch; 110 references pending)
- access: mcp
- checked_at: 2026-12-27T14:18:41Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1670
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1670
- token: graph:stale. No codegraph lookup was used; Grep and Read only.

## Resolved symbols

Paths under `.dev/eval-workspaces/exp-subtract-first/` (read with Grep and Read on 2026-12-27):

- `run.py`: `run_cases`, `verdict`, `write_report`, `scored`, `records`, `prepare`, `main`, `SEED`
- `score.py`: `plan_values`, `planned_cases`, `report`, `reachable`, `KINDS`
- `sides.py`: imports `ClaudeProcess` (`superclaude.cli.pipeline.process`) and `runner_env`
- `PLAN.md`: sections "Limits", "Rerun rule", "Values", "What later parts add to this file"
- `frozen/`: `cases.json`, `snapshots.json`, `snapshot-list.tsv`, `passages/`
- `prompts/`: adviser, brief, executor, fixer, helper, judge, review
- `Makefile`: `.PHONY` line and the `test` target

## Dependents

- `run_cases` is called by `main` (command `run`) and by the tests of `tests/test_sides.py`.
- `verdict` and `write_report` are called by `main` (commands `score`, `report`) and by `tests/test_score.py` (not re-read).
- `score.report` is called by `write_report`.

## Pre-check

6 tasks; named files checked by ls, grep and sed: all present (freeze.py and results.freeze are new). No unnamed dependent found by grep.
