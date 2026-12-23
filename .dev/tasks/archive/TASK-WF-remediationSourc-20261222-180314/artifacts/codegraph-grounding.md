# Codegraph grounding

## Run state

- index_state: stale (the index status reports an interrupted index run with 56960 unresolved references; no init or index process is running)
- checked_at: 2026-12-22T18:02:19Z (the impact run of this same troubleshoot invocation; not re-run here)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1612
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1612
- access: mcp; tokens: graph:stale

Codegraph is not used for plan content in this run (index not fresh): Grep, Glob and Read are the floor.

## Resolved symbols

- `cmd_append` — src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:554-592 (Read)
- `find_blocks` — same file:345-382; `_handed_off_lines` — 446-461; constants `_HANDED_HEADER` 77-81, `_HANDED_LINE` 82-85 (Read)
- tests — tests/skills/test_issue_criteria.py: carry test 349-379, two-block test 382, fenced-block test 392 (Read, line numbers from the troubleshoot validator)

## Dependents

- `build_parser` registers `cmd_append` through `append.set_defaults(func=cmd_append)` (issue_criteria.py:629); `main` runs `args.func(args)` (issue_criteria.py:665). Both are unchanged by the fix.
- Outside the script: `src/superclaude/cli/issue_pipeline/stage_steps.py` and `route_floor.py` only check the shape of the `append` command line in next-steps text; they do not call `cmd_append` (per the troubleshoot Branch A inventory).

## Pre-check

Checked with Read and Grep (index stale, no codegraph rows used):

- Files named by the tasks exist: `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` and `tests/skills/test_issue_criteria.py`.
- Symbols resolve: `cmd_append`, `find_blocks`, `_handed_off_lines`, `_HANDED_HEADER`, `_HANDED_LINE`, `_block`, `run`, `ic` (the loaded script module in the test file).
- Dependents of `cmd_append` that no task names: none beyond `build_parser` and `main`, which Task 3 names as unchanged.
- Dependents of the touched symbols outside the script: `stage_steps.py` and `route_floor.py` only check the `append` command-line form; unaffected.
