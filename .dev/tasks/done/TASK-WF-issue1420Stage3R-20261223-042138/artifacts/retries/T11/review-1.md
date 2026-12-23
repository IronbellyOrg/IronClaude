811d4f387650b5bd8ba9c5dc11981380cab66449 797e1febc750bf9ae09d1495a1e9f6685e82a6fd

T11.AC1: met. ./artifacts/trials/S-07-run.txt:3
T11.AC2: met. ./artifacts/trials/S-07.md:7

F1.1 sev=blocking trigger=B4 ac=scope at=./artifacts/trials/S-07-run.txt:5 anchor="with an old-to-new assertion map and a faulty-fixture check for each merged assertion" chk=n,n,n,y family=faulty-check-coverage fix=add faulty inputs that keep exit 1 but break the line count and the line prefix covers="a faulty-fixture check for each merged assertion" first=A1 origin=new: both parent-type faulty inputs stop at the exit-code check.
F1.2 sev=blocking trigger=B2 ac=scope at=./artifacts/trials/S-07.md:21 anchor=tests/skills/test_release_testing_file_tests.py:702 chk=n,y,n,n family=faulty-check-coverage fix=add the missing faulty runs first=A1 origin=new: the note says each merged assertion failed on a faulty input, which is false for the count and prefix checks.

F1.1 resolved
F1.2 resolved
