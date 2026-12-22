start=5f09a1e1ce5d8c7822c903d86aa24425be551604 tree=none (the reviewed tree was not pinned before the fix edits began; origin of every finding is new)
T15.AC1 met
T15.AC2 unmet F1.1 F1.2 F1.3 F1.4 docs/developer-guide/sweep-engine-runbook.md:35
T15.AC3 met
T15.AC4 unmet F2.1 artifacts/t15-red-green.md:32-39
F1.1 sev=blocking trigger=B1 ac=T15.AC2 at=docs/developer-guide/sweep-engine-runbook.md:35 anchor=its source (the coordinator's report or a named command) chk=y,n,n,n family=d1-row fix=name the source first=start origin=new: the D-1 row gives Source: none yet
F1.2 sev=blocking trigger=B4 ac=scope at=docs/developer-guide/sweep-engine-runbook.md:35 anchor=run it read-only when the host files exist and record its output with the date chk=n,n,n,y family=d1-row fix=check whether the host files exist and run the sequence first=start origin=new: the existence of the host files was never checked
F1.3 sev=blocking trigger=B2 ac=scope at=docs/developer-guide/sweep-engine-runbook.md:142 anchor=src/superclaude/cli/coord_watch/changes.py:281-282 chk=n,y,n,n family=d1-prose fix=say later ticks compare and the first seed reads no baseline first=start origin=new
F1.4 sev=blocking trigger=B2 ac=scope at=docs/developer-guide/sweep-engine-runbook.md:144 anchor=docs/developer-guide/sweep-engine-runbook.md:150 chk=n,y,n,n family=d1-prose fix=say second command first=start origin=new
F2.1 sev=blocking trigger=B1 ac=T15.AC4 at=artifacts/t15-red-green.md:32-39 anchor=The final whole-change gate passes chk=y,n,n,n family=final-gate fix=run the gate as written and record it first=start origin=new
