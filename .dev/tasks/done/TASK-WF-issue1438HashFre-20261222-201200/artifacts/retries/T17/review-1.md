01aeb8cf2bc2582dda03f8f9a5b39b828afa9673 246a4d387fefa118e0fd189bd514b162e647a341

- T17.AC1: unmet (F1.1, F1.2). T17.AC1@tests/review/test_review_cross_caller.py:485
- T17.AC2: met. T17.AC2@.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t17-test.log:2

F1.1 sev=blocking trigger=B1 ac=T17.AC1 at=tests/review/test_review_cross_caller.py:464 anchor="each fails if its consumer's resolution changes" chk=y,n,n,n family=consumer-env-override fix=assert the reviewers of the command exactly as written equal the anthropic-only pin, before any --env override first=A1 origin=new: _in_env overwrites the environment the consumer's own command carries and the as-written result is thrown away, so a changed --env still passes.
F1.2 sev=blocking trigger=B1 ac=T17.AC1 at=tests/review/test_review_panel_reflect_profile.py:240 anchor="each fails if its consumer's resolution changes" chk=y,n,n,y family=hardcoded-consumer-command fix=take reflect's arguments from the Panel-mode steps block of its instruction file first=A1 origin=new: The reflect profile test hard-codes @wonsol, anthropic-only and strict distinct and never reads the instruction file.
