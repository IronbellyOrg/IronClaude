4ec9491cc2058b5fdf22bca2b0c23c6ee0b6e9d1
A1 r1-1 F1.1 minor tests/issue_watch/test_cycle.py:11457 ac=T4.AC1 nnnn the new stop test would still pass if the cycle searched for issues before stopping or skipped the cleanup step; the code is correct.
A1 r1-1 F1.2 note tests/issue_watch/test_cycle.py:11445 ac=T4.AC2 nnnn only the Retry-After header is tested through this stop, not x-ratelimit-reset (the shared helper handles it).
A1 r1-2 F4.1 minor tests/issue_watch/test_cycle.py:11448 ac=T4.AC6 nnnn no new test seeds a stale entry, so moving the stop above the cleanup step would not fail them.
A1 r1-2 F4.2 note tests/issue_watch/test_cycle.py:11448 ac=T4.AC2 nnnn only the Retry-After header is tested through this stop, not x-ratelimit-reset.
