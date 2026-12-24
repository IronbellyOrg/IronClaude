2941c6f8452fabe6ba41e4bd1e5698f843cbf3bb 0633071c4a103d861536c79f7c045e3f859c1a58
F1.1 resolved
T1.AC1 unmet (F2.1) T1.AC1@scripts/ci_selection.py:982
T1.AC2 met T1.AC2@scripts/ci_selection.py:979-986, T1.AC2@tests/ci_support/test_selection_check.py:1132-1148
T1.AC3 unmet (F2.1) T1.AC3@scripts/ci_selection.py:1006-1012
T1.AC4 met T1.AC4@tests/ci_support/test_selection_check.py:1107-1124, T1.AC4@scripts/ci_selection.py:1242
T1.AC5 met T1.AC5@scripts/ci_selection.py:989-1013
F2.1 sev=blocking trigger=B1 ac=T1.AC1 at=scripts/ci_selection.py:982 anchor="A rename line with and without a tab reason is read, and the helper returns its two ids." chk=y,n,n,n family=rename-bracket-count fix=remove the two count comparisons and forbid `]` as well as `[` in the path and name parts, update the docstring and add one test row whose parameter has a single `[` covers="A file with two rename lines that share an old id, or share a new id, raises `InputError`" first=A2 origin=fix-induced: The fix for F1.1 requires each side to have as many `[` as `]`, but a real test id can have a lone bracket in its parameter (the test at tests/release_prep/test_parity.py:88-93 uses the value `a[b`, line 61). For a rename line naming such a test, `_rename` returns None, the line is kept as a plain entry, and two such lines sharing an old or new id raise no `InputError`.
F1.1 resolved
F2.1 resolved
