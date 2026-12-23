117822fa09817a415c749a2d04461a23ddc868bd 447a146935697995e44f2a9a7b905879239da8e0
T8.AC1 unmet (F2.1) T8.AC1@docs/user-guide/commands.md:910
T8.AC2 unmet (F2.2) T8.AC2@.dev/tasks/to-do/TASK-WF-liveFix2Source-20261223-063236/artifacts/t8-pr-limits.md:6
T8.AC3 unmet (F2.1) T8.AC3@docs/user-guide/commands.md:919
T8.AC4 met T8.AC4@.dev/tasks/to-do/TASK-WF-liveFix2Source-20261223-063236/artifacts/t8-test.log:174
T8.AC5 met T8.AC5@src/superclaude/core/WORKER-CONTRACT.md:155

F1.1 resolved
F1.2 resolved
F1.3 resolved

F2.1 sev=blocking trigger=B2 ac=scope at=docs/user-guide/commands.md:918 anchor=src/superclaude/cli/sweep/classify.py:397 chk=n,y,n,n family=guide-overclaim fix=add "waiting on a person and the other earlier rules still come first" to this bullet, as orchestrator-mode.md:74 and sweep.md:14 already do first=A1 origin=late: The commands guide says a session with a reply in the last 45 minutes is `working`, whatever Orca says about its job, and names only two exceptions. A session that has just asked a question has a fresh reply but reads `waiting on a person`, because that rule runs before `working`.
F2.2 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-liveFix2Source-20261223-063236/artifacts/t8-pr-limits.md:6 anchor=src/superclaude/cli/coord_watch/changes.py:394 chk=n,y,n,n family=limit-overclaim fix=say a stored row waits for a second scan, except a new row still in its 10-minute holding period (first seen as `could not determine`), which is announced at once; also say a row first stored while it was asking a question takes its first state after the question without a wake first=A2 origin=fix-induced: The list says an already running watcher announces a row it has stored "only after a second scan confirms the change". A held row that turns `live but silent` is announced on the first scan. A row first stored during a question, whose next state is `live but silent`, is recorded with no wake at all.
