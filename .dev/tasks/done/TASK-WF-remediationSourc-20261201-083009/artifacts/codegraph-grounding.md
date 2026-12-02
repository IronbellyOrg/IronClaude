# Codegraph grounding

## Run state
- index_state: fresh (codegraph_status: 4550 files, 0 added/modified/removed since index)
- checked_at: 2026-12-01T08:30:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-890
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-890
- note: the targets are standalone scripts under `.dev/eval-workspaces/`; symbol lookups used Read and Grep (floor), graph rows were not needed.

## Resolved symbols
- `analyze_s.py`: module-level script; `n_items`/`n_blk` built at line 22-27; `runs.append(dict(... blk=len(s["gt_covered_blocking"]) ...))` at line 45; `agg()` at line 59 divides `r["blk"]` by `n_blk[r["doc"]]` at line 64.
- `joint_report.py`: `n_items`/`n_blk` at lines 38-43; `collect()` at line 67 sets `blk=len(s["gt_covered_blocking"])` at line 97; `agg()` at line 139 divides at line 147.

## Dependents
- `tests/test_joint_report.py` runs `joint_report.py` by subprocess; its `make()` writes `gt_covered_blocking: []`, so the three existing tests do not exercise the numerator and keep passing.
- `run-joint.sh` calls `joint_report.py`; `READING.md` and `REPORT.md` describe its output. No Python import of either script exists in the repo (Grep over non-.dev-task paths).
- `analyze_s.py` has no importer; `PREREG.md` of its folder names it.

## Pre-check
Files named by the tasks exist (analyze_s.py, joint_report.py, test_joint_report.py, run-joint.sh, READING.md). `20261116-severity-test/tests/` does not exist yet (Task 4 creates it). No unnamed dependents found.
