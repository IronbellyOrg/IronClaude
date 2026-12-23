117822fa09817a415c749a2d04461a23ddc868bd dad2dc190359e437ae2b42f88c9cb7360ed20e86
T8.AC1 met T8.AC1@docs/user-guide/orchestrator-mode.md:65
T8.AC2 met T8.AC2@.dev/tasks/to-do/TASK-WF-liveFix2Source-20261223-063236/artifacts/t8-pr-limits.md:3
T8.AC3 met T8.AC3@docs/user-guide/orchestrator-mode.md:75
T8.AC4 met T8.AC4@.dev/tasks/to-do/TASK-WF-liveFix2Source-20261223-063236/artifacts/t8-test.log:174
T8.AC5 met T8.AC5@src/superclaude/core/WORKER-CONTRACT.md:155

F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/commands/sweep.md:14 anchor=src/superclaude/cli/sweep/classify.py:343 chk=n,y,n,n family=guide-overclaim fix=add the exception for a session a person started that has no Orca row first=A1 origin=new: The command text says any session with a reply in the last 45 minutes is `working`. A person's own session is excluded in the code and reads `person session (active)`.
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/commands/sweep.md:14 anchor=src/superclaude/cli/sweep/classify.py:439 chk=n,y,n,n family=guide-overclaim fix=say a live worker is silent only while it is not finished first=A1 origin=new: The command text says a worker Orca calls live that has not replied for over 45 minutes is `live but silent`. A finished worker that Orca still calls live, and that never replied after its job closed, reads `finished`.
F1.3 sev=blocking trigger=B2 ac=scope at=docs/user-guide/commands.md:910 anchor=src/superclaude/cli/sweep/classify.py:601 chk=n,y,n,n family=no-contract-group fix=say the group holds only settled rows no other rule classes, in the three places first=A1 origin=new: The text says settled workers with no readable contract are listed in that group inside `could not determine`. A settled worker that replied again after its job closed is now `working` or `live but silent`, so it is not in the group.
