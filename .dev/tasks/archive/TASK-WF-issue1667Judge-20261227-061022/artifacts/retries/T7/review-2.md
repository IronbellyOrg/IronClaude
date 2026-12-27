58faef13af88d007185ec44ea1b5c20f4d8e9fa9 d710074b7a013ad435e60483921f8f0dff1a6920
F1.1 resolved
F1.2 resolved
F2.1 resolved
T7.AC1 met: `.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py:48-55`; `.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-055536/artifacts/t7-test.md:8`
T7.AC2 unmet (F2.2): `.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py:35-40`
T7.AC3 met: `.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py:83-84`
T7.AC4 met: `.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py:80-84`
T7.AC5 met: `.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py:87-97`
T7.AC6 met: `.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-055536/artifacts/t7-all.md:8` (219 passed in 2.96s, all seven files); `.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-055536/artifacts/t7-test.md:8`
F2.2 sev=blocking trigger=B1 ac=T7.AC2 at=.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py:35 anchor="A test fails when a reason that `judge.py` can give, or a function in `SIGNALS`, has no row in the table." chk=y,n,n,n family=reason-scan fix=In reason_words also collect the strings returned by _checks (including both sides of the if/else) and the keys of the dict in _limits, and add one one-word case for each to test_the_scan_sees_every_hyphenated_word. covers="A test fails when a reason that judge.py can give ... has no row" first=A1 origin=late: The test reads one-word reasons only from set literals and .add/.update calls. judge.py also produces reasons as return values (judge.py:435, 448, 449) and as dictionary keys (judge.py:398-399). I changed the text of judge.py in memory only: replacing "check-error" at line 435 or 448 with "crashed", or adding a "stall" key at line 399, produced no word without a row, so test_nothing_the_judge_can_give_lacks_a_row would still pass. A change to .add("crash") was caught.
