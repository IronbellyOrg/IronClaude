model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path on this install

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | The behaviour was not missed: the reviewer marked it met (/home/coder/workspaces/worktrees/IronClaude/issue-1699/.dev/tasks/to-do/TASK-WF-issueSummaryR1-20261224-202257/artifacts/retries/T2/review-2.md:13). Attempt 2 failed only on a comment (review-2.md:17, same folder). The check looks for any row with the time budget reason, but its comment names only a skipped later page (/home/coder/workspaces/worktrees/IronClaude/issue-1699/.dev/tasks/to-do/TASK-WF-issueSummaryR1-20261224-202257/artifacts/retries/T2/attempt-2.diff:369). The `held_row` docstring has the same fault: it blames only the reserve (attempt-2.diff:325, same folder). | Reword that comment and that docstring in `_orca_reads`. No logic or test change. |
| T2.AC2 | Not missed: marked met (/home/coder/workspaces/worktrees/IronClaude/issue-1699/.dev/tasks/to-do/TASK-WF-issueSummaryR1-20261224-202257/artifacts/retries/T2/review-2.md:14). | None. |
| T2.AC3 | Not missed: marked met (/home/coder/workspaces/worktrees/IronClaude/issue-1699/.dev/tasks/to-do/TASK-WF-issueSummaryR1-20261224-202257/artifacts/retries/T2/review-2.md:15). | None. |

differs-by: The comment and docstring describe every case the check matches (any call of the Run stopped by the time budget), not only the later-page case that attempt 2 was written for.

steps:
1. After the revert, apply `/home/coder/workspaces/worktrees/IronClaude/issue-1699/.dev/tasks/to-do/TASK-WF-issueSummaryR1-20261224-202257/artifacts/retries/T2/attempt-2.diff` unchanged. It includes the new file `tests/sweep/test_read_order.py`.
2. In `/home/coder/workspaces/worktrees/IronClaude/issue-1699/src/superclaude/cli/sweep/probes.py`, in `_orca_reads`, remove the trailing comment `# a later page was skipped` and put the new one on its own line above, because it is too long to sit inline:
   ```python
            # a call of this Run was stopped by the time budget
            if any(s.unscanned == over for s in buf):
                held_row()
   ```
3. In the same function, change the `held_row` docstring to:
   ```python
        """One unnamed row for the ledger Runs the budget left unread or read in part."""
   ```
4. Change nothing else. Keep the condition as it is: narrowing it would also drop the "cut off" mark (`state.truncated`) that `held_row` sets.
5. Run ruff check and format on `probes.py`, then `uv run pytest tests/sweep tests/run_ledger tests/engine/test_allowlist_sweep.py tests/engine/test_callsite_static.py tests/engine/test_callsite_inventory.py`.

Not changed: in the rare case the reviewer describes, the report still shows two rows with the same name. The finding asks only for the comment fix.

Risk: the same check also runs for a `Budget` built without `reserve_s`. If its time runs out on a ledger Run not tied to the project, the report gains one extra row and the "cut off" mark. The reviewer still marked T2.AC2 met, and the sweep command always sets the reserve to 25. I read the code but could not run any tests.
