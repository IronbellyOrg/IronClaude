e0b4595fd04511606a45fcd558c502bdb93a1dca a495a66bc383d771142fa1011006e96199d544e2

T13.AC1: met. ./artifacts/trials/S-09-run.txt:2
T13.AC2: met. ./artifacts/trials/S-10-run.txt:3
T13.AC3: met. ./artifacts/trials/S-09.md:8, ./artifacts/trials/S-10.md:8

F1.1 sev=blocking trigger=B2 ac=scope at=./artifacts/trials/S-09.md:7 anchor=tests/cli/reflect/test_shadow_exit_script.py:29 chk=n,y,n,n family=note-false-claim fix=say a failing resolve command already showed up only in the tests that read its output first=A1 origin=new: the note says the patch moves the failure from import to the tests; the old line never raised at import.
F1.2 sev=blocking trigger=B2 ac=scope at=./artifacts/trials/S-10.md:3 anchor=tests/unit/test_ccsession_tiers.py:2290 chk=n,y,n,n family=note-false-claim fix=say three collected tests go through the changed waits and predict about 3 s first=A1 origin=new: the note says two tests slept; a third calls the busy-shim test.

F1.1 resolved
F1.2 resolved
