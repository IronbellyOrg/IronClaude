dc68820039892411b2da6d455928bdd23773691c
A1 r1-1 F1.1 note tests/asks/test_decision_authority.py:62 ac=T8.AC1 n,n,n,n the static check covers asks.json resolutions, worker_done and decided by name but not a Dispatch tool_result; Task 10 should add a behavior test that feeds one into the real code
A1 r1-1 F1.2 note tests/asks/test_decision_authority.py:424 ac=scope n,n,n,n the property generator uses fixed ask lists, not random assistant-ask records; extend when Task 10 swaps in the real tick path
A1 r1-1 F1.3 note tests/asks/test_decision_authority.py:809 ac=T8.AC2 n,n,n,n the test name says after a registered worktree is gone but passes no registered sources; it still proves worker_done plus source_retired leave the entry open
