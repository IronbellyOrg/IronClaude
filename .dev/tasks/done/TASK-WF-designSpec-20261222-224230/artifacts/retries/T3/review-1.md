df244170d294adfdcfacfa687c1424bb694451f3 5b8d8c0f8063b68636bfc0fa0e6027e3ff569eb4
T3.AC1 met T3.AC1@src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1186
T3.AC2 met T3.AC2@src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1185
T3.AC3 unmet T3.AC3@tests/skills/test_closeout_protocol.py:6665 findings=F1.1
T3.AC4 met T3.AC4@src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1198-1205
T3.AC5 met T3.AC5@./artifacts/t3-token-set.md:1
F1.1 sev=blocking trigger=B1 ac=T3.AC3 at=tests/skills/test_closeout_protocol.py:6665 anchor="show the ISSUE, TASK and TERMINAL lines unchanged in each case" chk=amiss=y,false=n,harm=n,constraint=n family=ac3-isolation-lines fix=Run the issue, task and terminal steps in each of the three failure tests and assert the lines equal those of a control run first=A1 origin=new: Only the failed-post case touches the lines, in part; no test produces a TERMINAL line.
