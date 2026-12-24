model: claude-opus-5-6 family: claude rung: top launch: opus

outcome: ready

The finding holds. The first `worker-list` result is recorded in the same list that the condition checks (`attempt-2.diff:357`, `attempt-2.diff:369`). So the condition is also true when that first call is refused because the budget is spent.

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | The criterion was met (`review-2.md:13`). The blocker is a scope finding (`review-2.md:17`): the comment names only the skipped-later-page case (`attempt-2.diff:369`). The docstring of `held_row` has the same fault: it blames only the reserve, although the whole budget can be the cause (`attempt-2.diff:325`). | Reword that comment and that docstring. Keep all code and tests from attempt 2. |
| T2.AC2 | Not missed: marked met (`review-2.md:14`). `reserved()` is false when the reserve is 0 (`attempt-2.diff:268-270`). | None. Reapply as is. |
| T2.AC3 | Not missed: marked met (`review-2.md:15`). `_build_context` is still the entry point (`attempt-2.diff:102`). | None. Reapply as is. |

differs-by: The two texts name the general cause (the time budget stopped a call of this Run). Attempt 2 named one case of it (a later page, or the reserve). No executable line changes from attempt 2.

steps:
1. Apply `/home/coder/workspaces/worktrees/IronClaude/issue-1699/.dev/tasks/to-do/TASK-WF-issueSummaryR1-20261224-202257/artifacts/retries/T2/attempt-2.diff` unchanged to the reverted tree.
2. In `_orca_reads` in `/home/coder/workspaces/worktrees/IronClaude/issue-1699/src/superclaude/cli/sweep/probes.py`, replace the line at `attempt-2.diff:369` with the two lines below. The comment gets its own line to keep the code line short.
   ```python
            # a call of this Run was stopped by the time budget
            if any(s.unscanned == over for s in buf):
   ```
3. In the same function, change the `held_row` docstring (`attempt-2.diff:325`) to:
   ```python
        """One unnamed row for ledger Runs the time budget left unread or read in part."""
   ```
4. Change nothing else. Do not add a `listed` check to the condition: that would alter behaviour the review accepted.
5. Run `make lint`, then `uv run pytest tests/sweep/ tests/run_ledger/ tests/engine/ -q`. The full suite waits until right before the commit, as the plan's constraints say.

Not checked: I ran no tests, because I only have read tools.

Remaining risk: in the rare case the reviewer describes, the report still shows two rows with the same name, one saying "orca unavailable" and one giving the time budget. The reviewer's fix asks only for the rewording, so I left that behaviour alone.
