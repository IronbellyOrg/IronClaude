a55d6d0d9e19225b3cf534248b1bed2bdefeb93b tree=ede1f596b2cb0b7d09fded9874d94ba2807f071a
F1.1 sev=blocking trigger=B1 ac=T3.AC3 at=tests/skills/test_iteration_plan_protocol.py:531 anchor="Each added condition has an `ASSIGN_PHRASES` entry and a paired negative that fails when it is dropped" chk=amiss:y,false:n,harm:n,constraint:n family=assign-phrase-coverage first=A1 origin=new: several added conditions of assign.md had no key phrase
F2.1 sev=minor ac=T3.AC1 at=src/superclaude/skills/sc-iteration-plan-protocol/refs/assign.md:3 chk=amiss:n,false:n,harm:n,constraint:n family=assign-intro-writes: the intro said the verb writes both files, on E-ITER-NO-OWNER it writes neither
F2.2 sev=note family=design-sync: the design files call rule 5 "follows its higher-placed member"; not plainly wrong
