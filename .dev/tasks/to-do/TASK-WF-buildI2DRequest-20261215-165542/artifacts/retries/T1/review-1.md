5d6823030a804edeef0ffde972743adaacba3085 tree=e94268a087772902e1fe08d2a358749b899871d2
T1.AC1 met (map.md rows and sentences read against mapcheck.py, workmap.py, planrecord.py, selection.py, iterplan.py)
T1.AC2 met (drift-sweep-i2d.md:8-20)
T1.AC3 unmet: F1.1
T1.AC4 met (only refs/map.md and the protocol test changed outside .dev)
F1.1 sev=blocking trigger=B1 ac=T1.AC3 at=src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md:44 anchor="Each added condition has a `MAP_CONDITIONS` phrase and a paired negative" chk=amiss:y,false:n,harm:n,constraint:y family=missing-phrase fix=add a MAP-17 entry and phrases for the other additions listed first=A1 origin=new: several conditions added to map.md have no key phrase (MAP-17 repository and fenced text, MAP-20 zone label, MAP-21 unit forms, three sort fallbacks, keys.tsv missing story)
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md:16-18 anchor="for each one that held the text line, the code line, what the text said, what the code does and what changed" chk=amiss:n,false:n,harm:n,constraint:y family=ledger-form fix=add text line and old wording to each held row first=A1 origin=new: ledger rows lack the text line and the old wording
