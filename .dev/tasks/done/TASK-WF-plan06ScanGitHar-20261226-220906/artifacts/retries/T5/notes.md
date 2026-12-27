887e776a0871c0e0a5391e377854b27ed0bdc3c0
A1 r1-1 F1.1 minor tests/unit/test_crash_recovery_bootstrap.py:2313 ac=scope n,n,n,n The builder comment says the step is repeated before each question, but the test repeats it only before the control question and before the scan, not before each helper command line. Wording only: the guarded call writes no index, so the hook cases keep their force.
