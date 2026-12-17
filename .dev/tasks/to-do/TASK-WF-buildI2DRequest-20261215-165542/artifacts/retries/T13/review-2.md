5b15e426e00457b66e596cfddd723e961a7b58e5 tree=none
T13.AC1 met handoffs.md:9 against state.py:238-258, 334-368 (F2.2 open)
T13.AC2 unmet drift-sweep-i2d.md:292-310 F2.1
T13.AC3 met tests/skills/test_iteration_plan_protocol.py:978-999 (static evidence)
T13.AC4 met tests/skills/test_iteration_plan_protocol.py (the only .py file in the diff)
F2.1 sev=blocking trigger=B1 ac=T13.AC2 at=.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md:292 anchor="one section each for `publish.md`, `handoffs.md` and `refresh.md` recording each independent read's disagreement count" chk=y,n,n,n family=ledger-sections fix=split the section into three, each with its own read counts and left-over list first=start origin=new: the ledger holds one combined section for the three refs
F2.2 sev=blocking trigger=B2 ac=T13.AC1 at=src/superclaude/skills/sc-iteration-plan-protocol/refs/handoffs.md:9 anchor=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py:238-247 chk=n,y,n,n family=handoff-hash-fence fix=say the hash takes the lines up to the next BUILT-END or to the end of the file first=start origin=new: a BUILT-START line with no BUILT-END after it takes every later line of the file, which the ref does not say
F3.1 sev=blocking trigger=B2 ac=T13.AC1 at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1731-1732 anchor=iterplan.py:656-665 chk=n,y,n,n family=live-missing-files fix=say a missing keys.tsv gives E-ITER-SNAPSHOT-COUNT first=start origin=new: refresh.md:8 said a missing keys.tsv exits 1 with no error code
F3.2 sev=blocking trigger=B2 ac=T13.AC1 at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py:466-470 anchor=closeout.py:469 chk=n,y,n,n family=final-lock-stopped fix=add unless the run is stopped first=start origin=new: refresh.md:8 had no stopped-run exception for the status --final refusal
F2.1 resolved
F2.2 resolved
