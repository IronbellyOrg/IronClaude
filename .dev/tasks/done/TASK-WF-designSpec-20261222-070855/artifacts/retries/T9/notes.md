571205c47ba30b652cf22ee4dbc8a8e59a72126f
A1 r1-1 F1.4 minor tests/hooks/test_launch_level_pre_push.py:2285 ac=T9.AC1 chk=n,n,n,n The filler paths of test_cap_is_complete are clean unignored paths, so the grandfathered-allowance chunking is not exercised; the cap boundary itself is tested.
A1 r1-1 F1.5 note tests/hooks/test_launch_level_pre_push.py:2544 ac=T9.AC3 chk=n,n,n,n The three chunk-boundary cases pass on version 4 by nature (guard on the unchanged 4096-byte reader); stated in the artifact.
A2 r2-1 F9.6 note tests/hooks/test_launch_level_pre_push.py:2334 ac=scope chk=n,n,n,n test_budget_resets_imported_seconds assumes a fifth git call near 29.2 s elapsed; its margin is unverified until Task 10 enables the test.
