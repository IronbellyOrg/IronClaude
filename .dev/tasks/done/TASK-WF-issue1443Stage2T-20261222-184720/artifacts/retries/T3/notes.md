213b41f5fc4e8dd68851fa0d277187d8f6ff1704
A1 r1-1 F1.1 note tests/sweep/test_probes_allowlist.py:3349 ac=T3.AC2 n,n,n,n The many-paths test builds the 9 MB listing three times; the speed outcome holds (15 tests in 2.13 s).
A1 r1-1 F1.2 note tests/sweep/test_probes_allowlist.py:3420 ac=T3.AC1 n,n,n,n The comment "every batch was read" says more than the assertion len(...) > 1 proves; the refusal itself is pinned by the other checks.
A1 r1-1 F1.3 note ./artifacts/t3-pytest.log:1 ac=T3.AC1 n,n,n,n The saved log holds the summary lines of three runs, not the full -q output; the counts agree with the 15 expanded test ids.
