# Codegraph grounding note

## Run state

- index_state: unavailable (the codegraph MCP server was disconnected in this run; token `graph:unlisted`)
- checked_at: 2026-12-03
- worktree_root: the issue-706 checkout
- access mode: Grep, Glob and Read only (the permanent floor)

## Resolved symbols

Resolved by Grep and Read in the earlier runs of this issue (the same code, unchanged since):
- `src/superclaude/cli/sweep/commands.py`: `_publish`, the `run` caller
- `src/superclaude/cli/sweep/report.py`: `to_json`, `SECTIONS`, `render`
- `src/superclaude/cli/sweep/probes.py`: `parse_status`, `_filter_drivers`, `_filter_blocks_status`, `_worktree_state`, `ALLOWED_GIT`
- `src/superclaude/cli/sweep/models.py`: `WorktreeState`, `StatusParse`
- `src/superclaude/cli/observe/`: `view.py`, `collector.py`, `export.py`, `adapter.py`, `commands.py`, `sanitize.py`; `sweepfile.py` is new

## Dependents

- readers of the sweep JSON: `src/superclaude/cli/asks/relay.py` (`run_sweep`); further readers are listed by Task 8
- callers of `CycleResult(`: `collector.py` and `tests/observe/`

## Pre-check

Not re-run as a separate step in this regenerate: the file and symbol checks were made for the second plan and the code on the branch has not changed since (the branch holds only plan and design files over the integration head). Lines cited from the review of the second plan that were not re-read in this run stay marked as such in the review report.
