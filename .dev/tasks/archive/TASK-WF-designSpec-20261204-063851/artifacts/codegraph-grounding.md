# Codegraph grounding: TASK-WF-designSpec-20261204-063851

This package is the surgical repair of `TASK-WF-designSpec-20261204-055333` (see `./revision-log.md` and `./plan.diff`). The grounding of the plan, the resolved symbols and the dependents are those of the original run; its note is kept with the archived original at `.dev/tasks/archive/TASK-WF-designSpec-20261204-055333/artifacts/codegraph-grounding.md`.

## Run state

- index_state: fresh (reflect's own readiness check, 2026-12-04T06:00:58Z; workflow's check, 2026-12-04T05:54:16Z)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-770
- No new codegraph lookup was run for the repair: it edits four sentences of Tasks 4, 5 and 8, and every symbol and file it names was already resolved in the original run (`_read_prompts`, `adopt_show`, `ApprovalError` reason `bad-stage` at `src/superclaude/cli/issue_pipeline/approval_record.py`, `stage_steps.py`, the sweep command file).

## Pre-check of the repair

- B1 text names `bad-stage`: confirmed raised by `_need` in `approval_record.py` (the reviewer and the advocates re-Read `approval_record.py:39,61-64,126-129`).
- B2 text names `Path.write_text`, `Path.write_bytes`, `os.mkdir`, `os.makedirs`, `builtins.open`, `os.open`: standard-library calls; the reads the command needs (`Path.read_bytes`, `read_text`, `os.lstat`) are those of `record.py:431`, `approval_record.py:211-217` and `cycle.py:1996`.
- B3 text names `docs/designs/issue-closeout-coordinator-route.md:22` only as the statement that must not match; the file exists.
