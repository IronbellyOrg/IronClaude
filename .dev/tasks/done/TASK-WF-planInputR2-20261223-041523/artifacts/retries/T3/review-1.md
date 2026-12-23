3c48f310cc8d33e779f475a007a0641f2a71504f 2ee532eb6827a5328c597338c865d18edebf3a65
T3.AC1 unmet (F1.1, F1.2) .dev/issues/1104/research/run.py:592, tests/skills/test_issue_research_runner.py:465
T3.AC2 met tests/skills/test_issue_research_runner.py:474, .dev/issues/1104/research/run.py:682
T3.AC3 met tests/skills/test_issue_research_runner.py:485, .dev/issues/1104/research/run.py:635
T3.AC4 met tests/skills/test_issue_research_runner.py:499, .dev/issues/1104/research/run.py:707
T3.AC5 met .dev/issues/1104/research/run.py:623, .dev/issues/1104/research/run.py:667
F1.1 sev=blocking trigger=B4 ac=T3.AC1 at=.dev/issues/1104/research/run.py:592 anchor="finds pairs whose newer body says it duplicates, overlaps, is covered by or supersedes another issue" chk=n,n,n,y family=marker-forms fix=allow a link bracket before the number, take every number in a list after a marker, and test each form first=A1 origin=new: link and list forms are missed.
F1.2 sev=blocking trigger=B1 ac=T3.AC1 at=tests/skills/test_issue_research_runner.py:435 anchor="skips the 17 known pairs" chk=y,n,n,n family=known-pairs-test fix=build the test issues from all pairs and dropped pairs, one with the new issue numbered lower, and assert none is mined first=A1 origin=new: the test shows 2 of 17 known pairs skipped.
F1.3 sev=note trigger=none ac=T3.AC2 at=tests/skills/test_issue_research_runner.py:479 anchor=none chk=n,n,n,n family=thread-order-test fix=set parallel_calls to 1 in the test first=A1 origin=new: two threads take replies from one list, so the asserted order can fail now and then.
F1.1 resolved
F1.2 resolved
