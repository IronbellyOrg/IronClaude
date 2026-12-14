809b1ba0f0f01cc9de070d96d8ea8d8d71fed821
A1 r1-1 F1.1 note tests/sweep/test_relay_contract.py:276 ac=T2.AC3 n,n,n,n for the fail-open and tolerated classes the test asserts only that check returns 0, not the pending-ask count, so the two classes are tested alike (a weakness, not a defect).
A1 r1-1 F1.2 note tests/sweep/test_relay_contract.py:225 ac=T2.AC3 n,n,n,n the comment that a missing asks[].project_key makes check return 1 was measured once by the executor but no test runs it, because the plan forbids recording check returning 1 as an expected result.
