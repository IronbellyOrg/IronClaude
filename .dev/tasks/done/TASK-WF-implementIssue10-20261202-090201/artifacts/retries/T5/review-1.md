19c08033d1e4b7f1299d837233d9a12e1ee4448a
tree=72995228fd6156016f122ae96508ba0987d624ad
AC marks: T5.AC1 unmet (F1.1); T5.AC2 met
F1.1 sev=blocking trigger=B1 ac=T5.AC1 at=tests/review/test_review_telemetry.py:497 anchor="each new negative test fails when the matching validation rule is removed" chk=y,n,n,n family=negative-test-vacuous fix=make the delta_tokens bool case use a matching lane; drop the redundant status-vocabulary case first=A1 origin=new: two reconciliation negative cases are rejected by the recomputation equality even without their own rule
