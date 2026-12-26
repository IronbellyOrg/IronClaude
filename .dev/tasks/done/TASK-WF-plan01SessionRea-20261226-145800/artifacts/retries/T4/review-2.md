59fe237dcfac9fe04896733ab99b8137f0917570 tree=a13aa3cffc789d7fe9b3fe8222191eeca4e51a04 review=r2-1
T4-F1 resolved

Evidence for T4-F1: the sentence above the function `_bash_write` at `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:215` now says "(position, target)". That matches what the code builds at line 220 and what its caller unpacks at line 244.

I re-ran the plan's test command read-only (no cache, no bytecode written): 88 passed. I also probed the new functions directly with the commands named in the acceptance criteria (AC); all gave the required values.

AC marks:
- T4.AC1 met: `.dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-145800/artifacts/t4-test-1.md:1` (exit code 1, 47 failed, each on a missing `running_totals` or `tool_calls`); the later run passes at `.dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-145800/artifacts/t4-test-3.md:1` (88 passed).
- T4.AC2 met: T4.AC2@`.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:131`; test at `.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:26`.
- T4.AC3 met: T4.AC3@`.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:195`; tests at `.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:57`, `:70` and `:84`.
- T4.AC4 met: T4.AC4@`.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:246`; test at `.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:95`.
- T4.AC5 met: T4.AC5@`.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:214`; test at `.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:119`.
- T4.AC6 met: T4.AC6@`.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:253`; tests at `.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:125` and `:136`.
- T4.AC7 met: T4.AC7@`.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:250`; test at `.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:153`.
- T4.AC8 met: T4.AC8@`.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:295` (result), `:276` (calls only from `assistant` records) and `:306` (`merge_calls`); tests at `.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:161`, `:168` and `:174`.
- T4.AC9 met: T4.AC9@`.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:177`; tests at `.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:194` and `:208`.
- T4.AC10 met: T4.AC10@`.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:217`; the call mapping is built at `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:285` from fixed fields only. See T4-G1 for a non-blocking weakness in this test.

New findings:

T4-G1 ac=T4.AC10 at=.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:225 anchor=.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:218 chk=n,n,n,n family=marker-test-masks-record-path fix=Take the marker string out of the write target on line 218 (use `/x/pkg-a/progress.md`) and drop the `"record_path": None` replacement on line 225, so the check covers every returned value: The marker test puts the marker string in the folder name of the write target, then blanks `record_path` before checking, so that one returned value is never checked. The code is right: the task requires `record_path` to be the target as named, and a folder name is not message text. Only the test is weaker than it could be.

Not checked: I did not test the scope rule against `git status`, because everything in this worktree is untracked; I relied on the brief's diff, which touches only the two allowed folders. I did not read the retry or troubleshoot folders.