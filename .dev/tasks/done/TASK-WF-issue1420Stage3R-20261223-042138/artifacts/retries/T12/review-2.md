58cb06b8fa337cc06ab3e903a711b5f41e678d0c 2a33fc2e449e2a6e6c182ab9841eb14ec8521ed7

F2.1 resolved
T12.AC1: met. ./artifacts/trials/S-08-run.txt:16
T12.AC2: met. ./artifacts/trials/S-08.md:15

F3.1 sev=blocking trigger=B2 ac=scope at=./artifacts/trials/S-08.md:13 anchor=tests/hooks/test_launch_level_guard_l2_tokens.py:141 chk=n,y,n,n family=note-false-dependency fix=in S-08.md say that the file reads the hook file's LEAKS list and looks up one of its test functions first=A2 origin=fix-induced: the note says test_launch_level_guard_l2_tokens.py uses the hook file's Repo, but it never does, so its passing run says nothing about the changed Repo setup.
