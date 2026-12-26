090a9f196b4904cc20cbed2e24abf044125f06e4 tree=cbcdf01139997fae805c1ffd82a9fdbb5f31e8ef review=r1-1
No earlier blocking findings to mark (first review of this start).

**Acceptance criteria**

- T9.AC1 met: `T9.AC1@/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-145800/artifacts/t9-test-1.md:61` (6 failed, 148 passed, exit code 1 at line 2, every failure a `KeyError: 'incomplete'` in the new test file). The raw log's sha256 matches the header.
- T9.AC2 met: `T9.AC2@/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py:31` (both commands, every row true, one `client_starts` row with the call's timestamp), `:39` (same package without the call, false everywhere), `:50` (helper started inside a task, client start after the last record line). The code is at `/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/eval-workspaces/exp-cost-recording/expcost/record.py:302`.
- T9.AC3 met: `T9.AC3@/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py:59` (all eight functions run at lines 68 to 73, `UsageError` at 76, `UnmatchedRecord` at 79, marker check at 85).
- T9.AC4 met: `T9.AC4@/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py:99`.
- T9.AC5 met: `T9.AC5@/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py:105` and `T9.AC5@/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-145800/artifacts/t9-test-2.md:8`. My own run of `uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q` gave 154 passed.

**Findings** (neither has a yes on any of the four questions)

T9-F1 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/eval-workspaces/exp-cost-recording/expcost/record.py:165 anchor=none chk=n,n,n,n family=unrequested-change fix=leave it, or note in the task record why the working-seconds sum now starts from 0.0: The diff changes how `_finish` sums working seconds (`sum(gaps, 0.0)`), which Task 9 does not ask for. A row with fewer than two events is now written to the rows file as `0.0` instead of `0`. The file is inside the allowed folder and all tests pass.

T9-F2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/eval-workspaces/exp-cost-recording/expcost/record.py:202 anchor=none chk=n,n,n,n family=stale-docstring fix=add the `client_starts` row and the `incomplete` field to the docstring of `rows`: The one-line description of `rows` still lists only task, round, review, outside, other and totals-check rows. It is an omission, not a false statement.

**My own checks of the new code** (made-up packages in a temporary folder, no file in the repository changed): all nine cases behaved as the task text says.

- A helper started after the package window that starts a client is not counted.
- A helper nested under a task's helper that starts a client long after the window is counted, with an empty task id.
- A client start whose tool result is an error is counted.
- A `curl` call to a model address is counted.
- A call at the exact start instant of the window is left out and one at the exact end is counted.
- A helper with no start call is counted only when its first reply lies in the window.
- The `client_starts` row holds only `kind`, `calls` (timestamp and task id) and `incomplete`.

Not checked: the retry folders and `.dev/troubleshoot/` (the brief forbids reading them). One thing I left unraised: the shell calls that write the task record in the privacy test hold record lines rather than the marker string; I read "every text field" as not covering them.