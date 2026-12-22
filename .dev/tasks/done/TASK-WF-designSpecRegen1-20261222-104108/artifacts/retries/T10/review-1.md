3bb9c25153876f9602cc1c3629cfa78e65035f54 tree=3d2a783b16cf08803a9ac75f580322b62185f31f
T10.AC1 unmet scripts/ci_selection.py:482 finding F1.1
T10.AC2 met scripts/ci_selection.py:559-625 tests/ci_support/test_selection_check.py:286
T10.AC3 met scripts/ci_selection.py:507-556
T10.AC4 met tests/ci_support/ledger.yaml:1 scripts/ci_selection.py:507
T10.AC5 met tests/ci_support/test_selection_check.py:352
T10.AC6 unmet scripts/ci_selection.py:649 finding F6.1
T10.AC7 met scripts/ci_selection.py:659-700
T10.AC8 met ./artifacts/t10-test-summary.txt:1
F1.1 sev=blocking trigger=B1 ac=T10.AC1 at=scripts/ci_selection.py:482 anchor="for those six, the same inputs with a matching ledger row exit 0" chk=y,n,n,n family=ac1-plan-no-lane-restore fix=let check_plan accept a ledger row that names the file for the in-no-lane case and add the matching-row exit-0 test covers="one file removed from every lane" first=A1 origin=new: The "in no lane" problem is raised whatever the ledger holds; a drop row naming the file still gives the problem and the test has no exit-0 variant.
F3.1 sev=blocking trigger=B4 ac=scope at=scripts/ci_selection.py:530 anchor="an id deselected by `-k` or `--deselect` is never accounted for by a marker expression and needs a ledger row" chk=n,n,n,y family=job-k-attributed-to-marker fix=in check_job, when keyword is non-empty do not let the marker expression account for any deselected id; add a test and trim the CHECK_EPILOG limit text first=A1 origin=new: by_marker only excludes ids removed by --deselect; a probe with keyword "not x" and an id marked inv in the swarm-imm lane returned no problem.
F6.1 sev=blocking trigger=B1 ac=T10.AC6 at=scripts/ci_selection.py:649 anchor="every difference must be explained by a ledger row" chk=y,n,n,n family=compare-keep-explains fix=skip keep rows when deciding whether a difference is explained, as check_job does, and add a test with a keep row first=A1 origin=new: check_compare counts any row that names the id, including a keep row, which says the test still runs; with 191 seeded keep rows a removed id would pass compare unflagged.
