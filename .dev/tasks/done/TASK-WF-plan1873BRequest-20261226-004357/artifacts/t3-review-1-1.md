T3.AC1 to T3.AC12 are all met. There were no earlier blocking findings to re-mark.

- R = `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove`
- P = `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-plan1873BRequest-20261226-004357/artifacts`

```
T3.AC1 met R/tests/test_casecheck_case.py:124-134
T3.AC2 met R/tests/test_casecheck_case.py:83-121, R/tests/test_casecheck_case.py:136-141
T3.AC3 met R/tests/test_casecheck_case.py:146-147, R/tests/test_casecheck_case.py:153-157
T3.AC4 met R/tests/test_casecheck_case.py:148
T3.AC5 met R/tests/test_casecheck_case.py:149
T3.AC6 met R/tests/test_casecheck_case.py:160-180
T3.AC7 met R/tests/test_casecheck_case.py:192-218
T3.AC8 met R/tests/test_casecheck_case.py:221-222
T3.AC9 met R/tests/test_casecheck_case.py:225-228
T3.AC10 met R/tests/test_casecheck_case.py:231-235
T3.AC11 met R/tests/test_casecheck_case.py:238-242
T3.AC12 met P/t3-red.txt:1-18, P/t3-green.txt:1-7

F3.1 ac=scope at=R/ftd/casecheck.py:110 anchor="`check_case` and `check_list` return every refusal they find, in a fixed order" chk=n,n,n,y family=ruling-early-return fix=Do not return after the missing fields; also add ruling-not-confirmed when verdict is a non-blank text other than "confirmed", and add a test row with two ruling faults: A ruling with an empty date and verdict "rejected" returns only ruling-missing (run confirmed: [('ruling-missing', 'the ruling has no date')]), so the person repairing the case sees the second fault only on the next run.
F3.2 ac=scope at=R/ftd/casecheck.py:175 anchor=R/ftd/casecheck.py:24 chk=n,n,n,n family=unchecked-case-id fix=In Task 4, where the bad-id rule is built, give a record that fails it the case "-", including its case-file refusals: check_case puts record["id"] into the result unchecked, although the field comment says it is the checked identifier or "-". The rule belongs to Task 4, so this does not block Task 3.
```
