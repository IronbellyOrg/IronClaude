start=6e21c8ae3c46c82d66d0d411dd9c09f22fdb0228 tree=22c38110d70e4aa49623c57f318ad8a1109561d7 review=r2-1
F1.1 resolved
T2.AC1 met: .dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t2-cause.md:9
T2.AC2 met: .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:479 and .dev/eval-workspaces/exp-cost-recording/tests/test_realcheck.py:93-94; .dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t2-fails-first.md:57
T2.AC3 met: .dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py:95-96 and .dev/eval-workspaces/exp-cost-recording/tests/test_realcheck.py:93-94
T2.AC4 met: .dev/eval-workspaces/exp-cost-recording/tests/test_realcheck.py:52-61
T2.AC5 met: .dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t2-tests.md:8 and .dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t2-lint.md:8
T2.AC6 met: .dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py:10-17 and .dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:6-12
T2.AC7 met: .dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py:1
F2.1 sev=note trigger=none ac=T2.AC3 at=.dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py:98 anchor=.dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py:98 chk=n,n,n,n family=limit-timer-race fix=Switch the timer off inside the `try` right after `_check` returns, or catch `_LimitReached` around the whole block including the cleanup first=A1 origin=late: If the timer fires in the few microseconds after `_check` has returned and before the cleanup switches the timer off, `_LimitReached` is raised inside the `finally` block and leaves `main` as an uncaught error with a traceback, after the count line was already printed. With an 1800-second limit the window is tiny; this is not an interpreter crash and no AC is contradicted.
