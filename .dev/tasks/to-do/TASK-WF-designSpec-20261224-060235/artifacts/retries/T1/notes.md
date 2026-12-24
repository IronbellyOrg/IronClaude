08bede40394330b6467125f4476859943129858c
A1 r1-1 F1.2 minor tests/unit/test_ccsession_tiers.py:5061 ac=T1.AC1 n,n,n,n The 400 reply in the new test goes through the tier path and never reaches the function that writes the AGENT line, so the "status below 400" check has no failing test. The behaviour shown is correct.
A2 r2-1 F2.2 note tests/unit/test_ccsession_tiers.py:5073 ac=T1.AC1 n,n,n,n Same gap as F1.2, raised again by the second review.
A2 r2-2 F2.3 note tests/unit/test_ccsession_tiers.py:5071 ac=T1.AC1 n,n,n,n Same gap as F1.2, raised again by the operator review.
