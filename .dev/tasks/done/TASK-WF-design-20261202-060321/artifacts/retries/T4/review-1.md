35cb6abdc922f3dd48724c483c27ca7f093ecbe8 tree=none
T4.AC1 met cycle.py:1016; T4.AC2 unmet (F1.1); T4.AC3 not run by the reviewer (the orchestrator ran tests/issue_watch: 3530 passed).
F1.1 sev=blocking trigger=B1 ac=T4.AC2 at=tests/issue_watch/test_cycle.py:6050 anchor="at Pipeline None and at an empty Pipeline it ends `ready_level_none` with no launch" chk=y,n,n,n family=missing-empty-pipeline-case fix=add the empty string to the parametrized list first=A1 origin=new: no test exercised an empty Pipeline for a Ready item. Resolved in the A2 re-review.
