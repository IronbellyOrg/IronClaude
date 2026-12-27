# Grounding for part 03

## Run state

- index_state: fresh (codegraph_status, 2026-12-27T13:34Z; 110 references pending from an interrupted index run, so caller edges may be missing)
- worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1668
- access: mcp; the files below were read in full

## Resolved symbols

- `replay.load`, `replay.replay`, `replay.late_findings`, `replay.recorded_hashes`, `replay.ts` in `.dev/eval-workspaces/exp-readiness-verdict/replay.py`
- `events.commits` in `events.py`; `manifest.main` in `manifest.py`
- `draw.py`, `verdict.py`, `tests/test_draw.py`, `tests/test_verdict.py` do not exist yet

## Dependents

- No existing symbol is changed. `replay.recorded_hashes` checks every listed file, so the F1 entries also bind later `replay.py` runs.

## Pre-check

- Files and symbols named by the four tasks exist, apart from the four new files.
- Pull requests 1596, 1601 and 1607 are in `raw/census`.
- `plan.md` has one commit (F0).
