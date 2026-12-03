4b96ee4d0ae56d257b85efed1c4e499dda479f1e
A1 r1-1 F1.1 note tests/skills/test_issue_orca_worktree.py:2876-2895 ac=T1.AC2 chk=n,n,n,n no test names the branch x/issue-1143/../y; the behaviour is correct (orca_worktree.py valid_branch refuses ".."), and a..b is tested
A1 r1-1 F1.2 note tests/skills/test_issue_orca_worktree.py:2946-2960 ac=T1.AC4 chk=n,n,n,n the detached-HEAD success half runs only at level full; the code path is level-independent because issue_branch is gated on args.submit
