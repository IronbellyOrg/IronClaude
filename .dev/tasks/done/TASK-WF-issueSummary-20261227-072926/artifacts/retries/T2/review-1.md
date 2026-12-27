49584f5b46d0fbb05ec89cd58031bdc6401c0f88 c661fb5c95e2093f45a8813394ec1db4d6913237
T2.AC1 met tests/skills/test_issue_estimate_claim_wiring.py:133
T2.AC2 met .dev/tasks/to-do/TASK-WF-issueSummary-20261227-072926/artifacts/t2-test.md:8
F1.1 sev=blocking trigger=B4 ac=scope at=tests/skills/test_issue_estimate_claim_wiring.py:141 anchor="In the same test, assert that claim-mode item 5 of `SKILL.md` holds \"and never a `name`\"." chk=n,n,n,y family=assert-scope fix=assert the phrase in the item 5 line, not the whole file covers="assert that claim-mode item 5 of `SKILL.md` holds" first=A1 origin=new: the test searches all of SKILL.md instead of item 5.
