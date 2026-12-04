98e81cf181eeceed7d82da7bbc048515d3d42d68 tree=5e09c5b46029718792b6042850da8c4864a690cf
T2.AC1 met T2.AC1@tests/hooks/test_freshness_subagent_start_policy.py:1-295
T2.AC2 unmet T2.AC2@.dev/tasks/to-do/TASK-WF-slice3OfIssue769-20261203-101741/artifacts/t2-old-script-check.log:2-7 F1.1
T2.AC3 met T2.AC3@tests/hooks/test_freshness_subagent_start_policy.py:81
F1.1 sev=blocking trigger=B1 ac=T2.AC2 at=tests/hooks/test_freshness_subagent_start_policy.py:287 anchor="exactly the skip cases fail while every full-copy and counter case passes" chk=y,n,n,n family=ac2-counter-split fix=make the counter test assert only the counter value so it passes on the old script too first=start origin=new: the counter test asserts stdout, so it fails on the old script
