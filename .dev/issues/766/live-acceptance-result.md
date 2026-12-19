# Live acceptance run for issue 766

Run on 2026-11-29T14:08Z from /home/coder/workspaces/worktrees/IronClaude/issue-766 (branch ironbelly/issue-766-impl, holds PR 937). Command: `uv run superclaude sweep run --run run_3c5063203944 --window 6h`. Report: /home/coder/workspaces/worktrees/IronClaude/issue-766/.dev/sweeps/20261129-140804-sweep.md. JSON: /tmp/sweep766.json.

- Workers in the Run: 195 (page.total), page 1 of 100 had hasMore true. Orca accepted the cursor form: source rows `worker-list` and `worker-list page 2` are both `read`.
- Orca rows in the report: 195. Gap rows for the worker list: none.
- worker-show: 195 read, 0 unscanned.
- bound_reached: 0. total_is_lower_bound: true (the report total is 344 rows with sessions; the flag is still true, cause not checked).
- Wall time: 15 s (under the 90 s budget).
- Class counts: could not determine 344, every other class 0. finished: 0.
- Rows with note "transcript tail only": 0. Contract sources marked outside root: 0. Contract sources at all: 0.
- All 195 Orca rows carry the note "no contract read for this row; finished needs a parsed contract". 165 rows are outcome succeeded and status completed, 30 are failed.

Result: causes 2 and 3 are fixed live (no tail forcing, both pages followed, all shows read, fast). Cause 1 is only half fixed: relative paths are no longer misread, but no contract is read for any row, so no row can reach finished. Not known yet: whether the contract files exist at the briefed relative paths in the worker worktrees.
