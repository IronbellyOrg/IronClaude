# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed), but 136360 references are pending from an interrupted index run, so caller and impact edges may be missing
- checked_at: 2026-12-03T08:10:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-772-2
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-772-2
- access: mcp
- token: graph:partial (pending resolution); callers and dependents below come from the design spec's own grounding and Grep, not from this index

## Resolved symbols

- `handoff_create_command`, `_run_record` in `src/superclaude/cli/issue_pipeline/cli.py` (from design-spec.md section 2 and 3.3; the file exists)
- Markdown files named by the plan are not indexed; existence was checked with `test -e` in this run

## Dependents

- Tests that pin current wording are listed in design-spec.md section 7 ("Moved") and are named in the matching tasks
- `cycle.py`, `record.py`, `launch.py`, `orca_worktree.py` are facts the texts must match and are not changed

## Pre-check

All 18 files named by tasks exist (checked with `test -e`); `stage_steps.py` is new by design. Symbols `handoff_create_command` and `_run_record` come from the design spec and were not re-resolved through the index because of the pending-resolution note. Dependents beyond those in design-spec.md section 7 are not established.
