41b9226491a84207d935d5858a8822edc11d4897 tree=41b9226491a84207d935d5858a8822edc11d4897
Reviewer AC marks (from the reply):
- T17.AC1: met (117 passed, no size constant, ruff clean).
- T17.AC2: met (the eight names import, exit 0).
- T17.AC3: met for the checks that exist; the missing phrase checks are F1.1.
Earlier blocking findings: none.
F1.1 sev=blocking trigger=B1 ac=T17.AC3 at=tests/skills/test_iteration_plan_protocol.py:397 anchor="and the phrase checks for each condition Task 8 recorded" chk=n,n,n,y family=map-phrase-coverage fix=add MAP-2, MAP-12 and MAP-22 entries to MAP_CONDITIONS with the phrases of their rows and a paired negative for each, listed in t17-negatives.md first=A1 origin=new: MAP_CONDITIONS pins only MAP-13, MAP-23, MAP-25 and MAP-26, while artifacts/t8-reads.md records conditions for MAP-2, MAP-12 and MAP-22 too; with those three conditions deleted from refs/map.md in a copy, check_map_table still passes.
