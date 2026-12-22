6d359a57e3c449a49848047c3b81089072ab4420
A1 r1-1 F1.2 note tests/issue_watch/test_cycle.py:10656 ac=T5.AC4 n,n,n,n The protected-only test asserts a fixed exit code 0 and never compares it with an untrimmed run; exit 0 is the clean-store exit, so this is a weak assertion, not a missing outcome.
