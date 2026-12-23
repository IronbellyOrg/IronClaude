117822fa09817a415c749a2d04461a23ddc868bd 153a63f8b880d189bab92109269a29b5dc8636b5
T8.AC1 unmet (F3.3) T8.AC1@docs/user-guide/commands.md:918
T8.AC2 met T8.AC2@.dev/tasks/to-do/TASK-WF-liveFix2Source-20261223-063236/artifacts/t8-pr-limits.md:7
T8.AC3 unmet (F3.3) T8.AC3@docs/user-guide/orchestrator-mode.md:76
T8.AC4 met T8.AC4@.dev/tasks/to-do/TASK-WF-liveFix2Source-20261223-063236/artifacts/t8-test.log:174
T8.AC5 met T8.AC5@src/superclaude/core/WORKER-CONTRACT.md:155

F3.1 resolved

F3.3 sev=blocking trigger=B2 ac=scope at=docs/user-guide/commands.md:918 anchor=src/superclaude/cli/sweep/classify.py:842 chk=n,y,n,n family=guide-overclaim fix=in the three files say a `blocked` contract makes the row wait when the brief says `report blocked` or has no blocked-gate line (`report blocked` is the default), or the contract names a halt that needs a ruling first=A3 origin=fix-induced: The new sentence says that otherwise a row with a `blocked` contract on an unfinished job can read `working`. That is false when the brief has no "On a blocked gate:" line: the code treats that brief as `report blocked`, so the row reads `waiting on a person`.
