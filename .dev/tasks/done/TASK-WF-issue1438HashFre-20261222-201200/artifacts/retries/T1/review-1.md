start=d6e85a335c8e5fe80c5ac61327e599c1c7c2fad4 tree=836ad3cda6477b56c1e0cf8fdbe72b99d2315426
T1.AC1 met design-decisions.md:3,12,30,65,80
T1.AC2 unmet design-decisions.md:34-39 [F1.1]
T1.AC3 met design-decisions.md:12-28
T1.AC4 unmet design-decisions.md:87 [F1.2]
F1.1 sev=blocking trigger=B1 ac=T1.AC2 at=.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/design-decisions.md:34 anchor="the command that produced the list is pasted" chk=y,y,n,n family=recipe-not-runnable fix=replace the fragment with a runnable command that prints the repo-relative paths first=A1 origin=new: the pasted command is three assignment lines with no print, so run as written it outputs nothing, and the prose says it prints keys that are dotted names
F1.2 sev=blocking trigger=B2 ac=T1.AC4 at=.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/design-decisions.md:87 anchor=src/superclaude/commands/decide.md:3 chk=n,y,n,n family=search-result-misrecorded fix=record one match for the pattern model at decide.md:3 first=A1 origin=new: the decide.md row says the pattern model gives no match, but line 3 contains models.jsonl
