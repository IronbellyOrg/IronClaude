pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 2: Read the Runs that matter first and keep time for the transcripts
Acceptance criteria:
T2.AC1: A test in `tests/sweep/` builds a ledger with 15 Runs dated 10 days ago, the coordinator Run and one old Run with a running worker, with a fake clock on which each Orca call and each git call (R2:P2) costs time: the sweep stays inside the `Budget` total, the coordinator Run is read first, the transcripts are read and the running worker is listed. A second case with 15 recent Runs shows the transcripts are still read because of the reserve. It fails before the change. Skipped calls show as `unscanned` with the budget reason (R2:R1), and a `COORD-` Run under another name is still kept (R2:R4).
T2.AC2: A `Budget` built without `reserve_s` behaves as before; `--run`, a bound Run and the engine module (`src/superclaude/cli/sweep/module.py`) keep working; `tests/sweep/test_ledger_input.py` passes.
T2.AC3: Start state: none, launch path unchanged: src/superclaude/cli/sweep/commands.py:558
Steps:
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
differs-by: The two texts name the general cause (the time budget stopped a call of this Run). Attempt 2 named one case of it (a later page, or the reserve). No executable line changes from attempt 2.
