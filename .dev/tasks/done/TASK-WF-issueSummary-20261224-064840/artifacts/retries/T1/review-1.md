2941c6f8452fabe6ba41e4bd1e5698f843cbf3bb 8dc0d6940c1526a4232f8b6d5b9fa47d5bcf9548
T1.AC1: met scripts/ci_selection.py:975, tests/ci_support/test_selection_check.py:1127
T1.AC2: unmet (F1.1) tests/ci_support/test_selection_check.py:1144, scripts/ci_selection.py:970
T1.AC3: met scripts/ci_selection.py:999, scripts/ci_selection.py:2159, tests/ci_support/test_selection_check.py:1148
T1.AC4: met tests/ci_support/test_selection_check.py:1107, scripts/ci_selection.py:1234
T1.AC5: met scripts/ci_selection.py:998
F1.1 sev=blocking trigger=B1 ac=T1.AC2 at=scripts/ci_selection.py:970 anchor="A plain node id whose parameter holds ` -> ` and a plain whole-file entry are not treated as renames." chk=y,y,n,n family=rename-split-inside-parameter fix=balance the brackets of both sides of a split first=A1 origin=new: the plain id tests/a/test_a.py::test_z[[a] -> b.py::c] is read as a rename, so the comment that a plain id stays plain is false
