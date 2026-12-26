759ebfa1dccfb96b0b9d866cf4456fe6f9fcc70c tree=0ea887159472c6cc6172bf8f460d6e8944e463bc review=r1-1
Earlier blocking findings: none (first review).

AC marks:
- T6.AC1 met: `/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-145800/artifacts/t6-test-1.md:2` (exit code 2, import of `record` fails) and `t6-test-2.md:2` in the same folder (exit code 0). File creation times agree: the test file at 15:46:20, the failing run at 15:46:22, `record.py` at 15:46:35, the passing run at 15:46:46. Both raw log hashes match their `raw:` lines.
- T6.AC2 met: `T6.AC2@/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/eval-workspaces/exp-cost-recording/tests/test_matching.py:56` (record side, task 1, `start`) and `:63` (call side, `complete`); code at `/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/eval-workspaces/exp-cost-recording/expcost/record.py:57-60`.
- T6.AC3 met: `T6.AC3@tests/test_matching.py:69`; refused `Edit` or `Write` dropped at `expcost/record.py:37`.
- T6.AC4 met: `T6.AC4@tests/test_matching.py:84` (failed shell call paired) and `:94` (unsure call left unused); code at `expcost/record.py:61`.
- T6.AC5 met: `T6.AC5@tests/test_matching.py:99`; whole-file subtraction at `expcost/record.py:45-46`.
- T6.AC6 met: `T6.AC6@tests/test_matching.py:109` (unknown path paired) and `:116` (two packages raise); code at `expcost/record.py:28`.
- T6.AC7 met: `T6.AC7@tests/test_matching.py:126`; code at `expcost/record.py:28`.
- T6.AC8 met: `T6.AC8@tests/test_matching.py:135`.
- T6.AC9 met: `T6.AC9@tests/test_matching.py:140` (raises) and `:147` (refused `Edit` does not raise); code at `expcost/record.py:37` and `:40-41`.

Findings:
T6-F1 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/record.py:41 anchor="raises `UnmatchedRecord` with the reason `record line removed`" chk=n,n,n,n family=removal-error-label fix=build the removal message without the empty task label, for example "record line removed by call <tool call id>": the removal error is raised with an empty task id and kind, so its message starts with the junk label "T : ". The required reason text is present and the test at `tests/test_matching.py:140` passes, so no AC is affected.

My own run of `uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q -p no:cacheprovider` gave 116 passed, the 15 tests of `test_matching.py` passed alone, and `ruff check` on the folder is clean. `record.py` imports only `collections` and `expcost.sessions`, and nothing under `src/` changed.

Not checked: real session files, and the `git diff` against the start sha (it lists unrelated deletions because the task files are untracked, so I reviewed the on-disk files against the diff in the brief instead).