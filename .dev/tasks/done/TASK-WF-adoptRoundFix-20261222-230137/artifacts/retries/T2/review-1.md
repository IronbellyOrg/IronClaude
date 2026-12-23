start=9de26463204fdbe6ace6cc107912b362dadf6cc7 tree=01582e8ee65a4993e31307f6c9cd7189a67501bb
T2.AC1 met tests/issue_pipeline/test_approval_record.py:200-222 (code src/superclaude/cli/issue_pipeline/approval_record.py:344-373)
T2.AC2 met tests/issue_pipeline/test_approval_record.py:218-222
T2.AC3 met tests/issue_pipeline/test_approval_record.py:242-272
T2.AC4 met tests/issue_pipeline/test_approval_record.py:275-283
T2.AC5 met tests/issue_pipeline/test_approval_record.py:286-302
T2.AC6 met tests/issue_pipeline/test_approval_record.py:143-177
T2.AC7 met tests/issue_pipeline/test_approval_record.py:147-150
T2.AC8 met tests/issue_pipeline/test_approval_record.py:153-162
T2.AC9 met .dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-230137/artifacts/t2-red.log:91 and t2-green.log:76
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/issue_pipeline/approval_record.py:239-242 anchor="or an `OSError` from the scan or an `lstat` is `row-invalid`" chk=n,n,n,y family=lstat-oserror fix=Map an OSError from the two _read_row calls of _rounds to row-invalid and add a monkeypatched os.lstat test covers="an `OSError` from the scan or an `lstat` is `row-invalid`" first=A1 origin=new: `_read_row` catches only `FileNotFoundError` from `os.lstat`, so a `PermissionError` or `NotADirectoryError` from the round-1 lstat or a round-file lstat escapes `_rounds` and `adopt_show` as a raw `OSError`; only the scan is mapped. No test exercises an lstat `OSError`.
