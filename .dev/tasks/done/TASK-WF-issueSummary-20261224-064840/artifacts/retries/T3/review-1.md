a9c9e751aceaa2728dfc0ee88aaa167143834f42 491393971450b980df29226654cd70c68a5e1ec3
- T3.AC1: met. `scripts/ci_selection.py:1167-1169`, `tests/ci_support/test_selection_check.py:1228-1235`
- T3.AC2: met. `scripts/ci_selection.py:1158-1160`, `tests/ci_support/test_selection_check.py:1238-1243`
- T3.AC3: met. `scripts/ci_selection.py:1167-1169`, `tests/ci_support/test_selection_check.py:1249-1266`, `tests/ci_support/test_selection_check.py:1178`
- T3.AC4: met. `scripts/ci_selection.py:1182-1186`, `tests/ci_support/test_selection_check.py:1269-1274`
- T3.AC5: met. `scripts/ci_selection.py:1198-1204`, `tests/ci_support/test_selection_check.py:1280-1299`
- T3.AC6: met. `T3.AC6@.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064840/artifacts/t3-test.log:3` (108 passed)
- T3.AC7: met. `scripts/ci_selection.py:1151`
F1.1 sev=blocking trigger=B2 ac=scope at=scripts/ci_selection.py:1318 anchor=scripts/ci_selection.py:1153 chk=n,y,n,n family=overbroad-refusal-claim fix=In the compare paragraph of CHECK_EPILOG, the check_compare docstring (scripts/ci_selection.py:1074-1075) and the --expected help (scripts/ci_selection.py:2114), add the exception "except the new id of a rename line whose result is unchanged". covers=The only accepted non-passing new test is the new id of an applied rename pair with the same result first=A1 origin=new: The command's help says neither the expected file nor the ledger accepts a test found only in the candidate that did not pass. That is false for a rename line whose result is unchanged (for example skipped to skipped), which the code accepts with a note (lines 1153-1157). The code behaves correctly; only the wording is too broad.
