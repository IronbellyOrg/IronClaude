e0d6124cc31eb464b1be3bc7b1f7cae6a876337c tree=88d15ea857b9c436f43412d8e69f46313b3489ed
T16.AC1 unmet (F16.3) src/superclaude/cli/review/handoff_cmd.py:277-301; tests/review/test_review_handoff_prepare.py:80-87
T16.AC2 met src/superclaude/cli/review/handoff_cmd.py:429-430,512,1296-1309; tests/review/test_review_handoff_prepare.py:316-320
T16.AC3 met src/superclaude/cli/review/handoff_cmd.py:394-413; tests/review/test_review_handoff_prepare.py:447-476
T16.AC4 met src/superclaude/cli/review/handoff_cmd.py:375-380; tests/review/test_review_handoff_prepare.py:518-525
T16.AC5 met tests/review/test_review_handoff_cmd.py:105; tests/review/test_review_handoff_accept.py:136; tests/review/test_review_handoff_assemble.py:124
T16.AC6 met src/superclaude/cli/review/handoff_cmd.py:277
F16.1 resolved
F16.2 resolved
F16.3 sev=blocking trigger=B1 ac=T16.AC1 at=tests/review/test_review_handoff_prepare.py:80 anchor="with an explicitly unproven fixture roles file (never the committed one) it exits 6 `route_unproven`" chk=y,n,n,n family=committed-roles-in-test fix=in write_roles set route_proof for every model, with passed false for any model not in proven, as test_review_handoff_engine.py:52 already does; the same pattern is in the fixtures of test_review_handoff_accept.py:110-121 and test_review_handoff_assemble.py:98-109, and test_review_handoff_accept.py:576 reads the committed file directly first=A1 origin=late: the fixture only overwrites the proven models, so every other model keeps what the committed roles file says; once the route-proof probe records passes there, the below-minimum, skipped-model and failed-fallback tests would fail
F16.1 resolved
F16.2 resolved
F16.3 resolved
