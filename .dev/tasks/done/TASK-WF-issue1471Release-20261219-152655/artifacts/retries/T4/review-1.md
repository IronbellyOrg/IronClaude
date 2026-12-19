3095cfc8e6c3e38b803ec9542bf026fe5587bd03 tree=none-recorded (the first reviewed tree was not pinned before the fix)
T4.AC1 met; T4.AC2 unmet (F1.1, F1.2); T4.AC3 met
F1.1 sev=blocking trigger=B1 ac=T4.AC2 at=tests/skills/test_release_testing_file_tests.py:381 anchor="The word `assignee` appears in those files only in the `--no-assign` flag and in the one new test." chk=y,n,n,n family=assignee-word-left fix=reword the stray uses first=start origin=new: the word is still present in about 14 places
F1.2 sev=blocking trigger=B1 ac=T4.AC2 at=tests/skills/test_release_testing_templates.py:193 anchor="# The stubs of the files the session writes: evidence, assignees, waiver" chk=y,n,n,n family=assignee-word-left fix=change the comment first=start origin=new: stale comment
