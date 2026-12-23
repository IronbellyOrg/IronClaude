7fb262efd02a018364b4b330e7554b6aefe0ecde a84a001799e601b9cef5772194dab4b180875259

T1.AC1: met. tests/ci_support/ledger.yaml:24
T1.AC2: met. scripts/ci_selection.py:227, tests/ci_support/test_selection_ledger.py:113, tests/ci_support/test_selection_ledger.py:59
T1.AC3: met. tests/ci_support/test_selection_check.py:1245, tests/ci_support/test_selection_check.py:1252
T1.AC4: met. .dev/tasks/to-do/TASK-WF-issue1420Stage3R-20261223-042138/artifacts/t1-test-summary.txt:8
T1.AC5: met. scripts/ci_selection.py:22

F1.1 sev=blocking trigger=B2 ac=scope at=docs/developer-guide/test-suite-and-ci.md:99 anchor=scripts/ci_selection.py:159 chk=n,y,n,n family=owner-approver-format fix=use OWNER_APPROVER.fullmatch with r"owner: \S.*, \d{4}-\d{2}-\d{2}" and add a rejected case each for a missing comma and for text after the date first=A1 origin=new: The page says the approver must read `owner: <name>, <date>` and that ledger --validate refuses anything else, but the check only matches from the start and needs no comma.
