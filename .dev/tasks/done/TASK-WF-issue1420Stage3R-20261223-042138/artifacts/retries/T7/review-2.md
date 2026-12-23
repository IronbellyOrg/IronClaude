5d9ec2f8bd4eaa1634a08393b21dd82c4cd272d0 ef65ad1ccd4f7b203d642feab48e75c7f115218f

F2.1 resolved
F2.2 resolved
T7.AC1: met. ./artifacts/trials/S-03-check.txt:1
T7.AC2: met. ./artifacts/trials/S-03.md:18

F3.1 sev=blocking trigger=B2 ac=scope at=./artifacts/trials/S-03.md:17 anchor=tests/hooks/test_launch_level_guard.py:1321 chk=n,y,n,n family=note-risk-overclaim fix=say that only a guard whose slowest timed run reaches 3.5 s is still caught, and that a smaller slowdown passes first=A1 origin=late: The note's risk line says "A guard that is slower on every run is still caught", but the test only checks worst < LARGE_LIMIT_S (3.5 s), so a guard that is slower on every run and stays under 3.5 s passes.
