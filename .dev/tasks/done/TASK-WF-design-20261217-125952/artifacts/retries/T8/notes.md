3549b12f43de1adeda3b26593df48120c93d892d
A1 r1-1 F1.1 note tests/release_prep/test_docs_sync.py:352 ac=T8.AC2 n,n,n,n The unknown-flag guard runs check without --docs, so it would not catch a change that swallows unknown flags only with --docs.
A1 r1-1 F1.2 note tests/release_prep/test_docs_sync.py:9 ac=scope n,n,n,n The test module docstring still describes only propose and says the file adds three reads; Task 8 added the check cases and two more fake reads.
A1 r1-1 note advisory No test calls _allowed on the new log and diff forms (every test replaces the runner); the verb test pins the verbs and the code accepts them. A reworded carried line has no test of its own (same matching code as a lost line).
