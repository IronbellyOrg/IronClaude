01aeb8cf2bc2582dda03f8f9a5b39b828afa9673 6c35a9e5689a4203ccf911c958f2f7e2bc021d06

F1.1 resolved
F1.2 resolved
F2.1 resolved
F2.2 resolved
F3.1 resolved
- T17.AC1: unmet (F4.1). T17.AC1@tests/review/test_review_cross_caller.py:728
- T17.AC2: met. T17.AC2@tests/review/test_review_cross_caller.py:716

F4.1 sev=blocking trigger=B1 ac=T17.AC1 at=tests/review/test_review_cross_caller.py:728 anchor="each fails if its consumer's resolution changes" chk=y,n,n,n family=decide-seat-order-unpinned fix=pin the exact seat order for each run id for both option sets of the three-seat Decide template covers="each fails if its consumer's resolution changes" first=A4 origin=new: the Decide test can miss a change in which order a given run id gets its reviewers; changing which part of the run id hash seeds the random seats left all Decide cases passing while recorded study owner30-s3 changed order.
F4.2 sev=note trigger=none ac=T17.AC1 at=tests/review/test_review_cross_caller.py:470 anchor=tests/review/test_review_cross_caller.py:470 chk=n,n,n,n family=fallbacks-uncompared fix=add each reviewer's fallback list to the compared rows first=A4 origin=new: only model, stand-in flag and launch name are compared; emptying every backup list left all tests passing.
F4.1 resolved
