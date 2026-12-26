e0d6124cc31eb464b1be3bc7b1f7cae6a876337c
reviewed=45f36967d5b28bdeef05f11c61a3fa830df34ba8 ref=r2-1
F16.2 sev=blocking trigger=B4 ac=T16.AC4 at=tests/review/test_review_handoff_prepare.py:529 anchor="pass a fixture roles file through the context object, never the committed one" chk=n,n,n,y family=committed-roles-in-test fix=delete the lines that expect route_unproven from the committed roles file first=A1 origin=late: one test reached prepare with a non-HandoffSeam context object and so read the committed roles file, which the route-proof task will change
applied tree=88d15ea857b9c436f43412d8e69f46313b3489ed
