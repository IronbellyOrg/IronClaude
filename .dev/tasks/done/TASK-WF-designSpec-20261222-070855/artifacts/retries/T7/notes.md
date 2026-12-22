9b79c992bd9b1919fb3a92e2cea3dd6541594f5d
A1 r1-1 F7.1 note tests/hooks/test_launch_level_pre_push.py:1893 ac=T7.AC2 chk=n,n,n,n test_order_protected_beats_ignored passes on version 4 (v4 already refuses protected refs); it is an order guard whose no-git assert bites after Task 10; the artifact states it.
A1 r1-1 F7.2 note tests/hooks/test_launch_level_pre_push.py:1835 ac=T7.AC2 chk=n,n,n,n test_refused_unknown_base_oid fails on v4 because the remote rejects the update (fetch first), not because of a hook line; the test asserts the hook message.
A1 r1-1 F7.3 minor tests/hooks/test_launch_level_pre_push.py:1624 ac=T7.AC1 chk=n,n,n,n allowed_new_branch_no_remote_refs_clean seeds no .gitignore so it proves little beyond no crash; it stays a false-positive guard (seeding rules on a new ref would trip the rule-change stage).
A1 r1-1 F7.4 minor tests/hooks/test_launch_level_pre_push.py:1881 ac=T7.AC1 chk=n,n,n,n tag_to_blob_refused asserts any L2-PATHS-UNKNOWN why; the design names none; Task 12 may pin it.
A1 r1-1 F7.5 note ./artifacts/t7-v4-failures.md:13 ac=T7.AC2 chk=n,n,n,n line 13 is a prose note, accurate and harmless.
