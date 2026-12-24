01aeb8cf2bc2582dda03f8f9a5b39b828afa9673 f518c84140e9d73c0ddf7c5872c6089e1ea4e3a2

F1.1 resolved
F1.2 resolved
F2.1 resolved
F2.2 resolved
- T17.AC1: unmet (F3.1). T17.AC1@tests/review/test_review_cross_caller.py:63
- T17.AC2: met. T17.AC2@.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t17-test.log:2

F3.1 sev=blocking trigger=B1 ac=T17.AC1 at=tests/review/test_review_cross_caller.py:63 anchor="each fails if its consumer's resolution changes" chk=y,n,n,n family=loop-re-review-unpinned fix=also resolve the loop's own command with --kind re-review in both environments and pin the rows covers="each fails if its consumer's resolution changes" first=A3 origin=new: the document review loop's command is used for first reviews and re-reviews, but the new tests only fill in first. Letting the template expand on re-review, or picking a non-anchor reviewer, changed the re-review while all 41 tests still passed.
F3.2 sev=note trigger=none ac=scope at=tests/review/test_review_cross_caller.py:613 anchor=none chk=n,n,n,n family=brief-tier4-wording fix=none in the tests first=A3 origin=new: tier4 holds Haiku itself in anthropic-only, so a tier4 candidate seats no stand-in; the test correctly asserts that.
