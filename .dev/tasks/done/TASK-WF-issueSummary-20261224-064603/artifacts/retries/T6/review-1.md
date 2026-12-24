b83e4aca32861cb780424b27e80542c3f6d7e2c1 tree=ff481ae76c435aecf953a52d0bc6255c76bf7a07
T6.AC1 met: src/superclaude/skills/sc-issue-protocol/refs/claim.md:68
T6.AC2 unmet (F1.1): tests/skills/test_issue_allowed_files_agent.py:48
T6.AC3 met: tests/skills/test_issue_allowed_files_agent.py:69
T6.AC4 met: src/superclaude/skills/sc-issue-protocol/refs/claim.md:68

F1.1 sev=blocking trigger=B1 ac=T6.AC2 at=tests/skills/test_issue_allowed_files_agent.py:48 anchor="A static test fails when the 20 minute limit, the `TaskStop` of the finder, the warning line or (F1) the wait is removed from the Wave 4 text." chk=y,n,n,n family=static-test-pin-not-unique fix=pin the timeout sentence itself in LIMIT_PARTS in place of the bare phrase covers="the `TaskStop` of the finder" first=A1 origin=new: The pinned phrase "stop the finder with `TaskStop`" appears twice in the Wave 4 paragraph. Deleting it from the timeout sentence alone leaves the test passing, and the removal test deletes both copies at once.
F1.1 resolved
