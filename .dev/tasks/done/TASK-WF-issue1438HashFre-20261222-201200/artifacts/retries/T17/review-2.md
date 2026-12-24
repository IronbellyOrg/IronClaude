01aeb8cf2bc2582dda03f8f9a5b39b828afa9673 0475fc81ed00321cba098ec12f81346730adbe1d

F1.1 resolved
F1.2 resolved
- T17.AC1: unmet (F2.1, F2.2). T17.AC1@tests/review/test_review_cross_caller.py:444
- T17.AC2: met. T17.AC2@.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t17-test.log:2

F2.1 sev=blocking trigger=B1 ac=T17.AC1 at=tests/review/test_review_cross_caller.py:548 anchor="each fails if its consumer's resolution changes or a same-family grader is returned" chk=y,n,n,n family=grader-family-unchecked fix=after line 550 add an assert that the picked reviewer models equal the fixture arm first=A1 origin=late: the anthropic-only test gets a passing grader back but checks only the template name, never which model was picked. With the grader returning the judge's own model in that environment only, all 11 new tests still passed.
F2.2 sev=blocking trigger=B1 ac=T17.AC1 at=tests/review/test_review_cross_caller.py:94 anchor="each fails if its consumer's resolution changes" chk=y,n,n,n family=skip-instead-of-fail fix=replace the pytest.skip in _reflect_panel_engine with an assert first=A1 origin=late: if reflect's Panel-mode steps heading or block goes away, the reflect and workflow tests in this file skip instead of failing; renaming the heading in a copy gave 4 skipped, and the workflow plan review has no other test.
