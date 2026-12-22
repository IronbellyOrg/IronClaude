0202388aba8cf328d262d380e19efedbc0527bb3
A1 r1-1 F18.1 note tests/hooks/test_launch_level_pre_push.py:2799-2804 ac=T18.AC1 chk=n,n,n,n rm_command in test_rollout_ownership mirrors the production format of _l2_conflict; a format change there needs a matching test change, but the paths are the real fixture paths.
A1 r1-1 F18.2 note tests/hooks/test_launch_level_pre_push.py:2836-2841 ac=T18.AC1 chk=n,n,n,n entry_identity covers the pre-push entry only; the data file bytes are not compared before and after the stale install attempts (the listing check covers an added or removed file).
