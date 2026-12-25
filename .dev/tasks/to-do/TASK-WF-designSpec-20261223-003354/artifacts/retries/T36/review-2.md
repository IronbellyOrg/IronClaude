083fed9da87f5aac95025c594da2a5375d144769 tree=f8d123f0f5c2aeedd301d8a04bfa24450711393f
F36.1 resolved
F36.2 resolved
F36.3 resolved
T36.AC1 met docs/user-guide/commands.md:47 (also docs/user-guide/commands.md:256, .dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/t36-docs.md:3-7)
T36.AC2 met .dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/t36-offline-suite.txt:4
T36.AC3 met .dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/t36-offline-suite.txt:2-5
F36.6 sev=blocking trigger=B2 ac=scope at=docs/user-guide/commands.md:269 anchor=src/superclaude/skills/sc-handoff-protocol/SKILL.md:15 chk=n,y,n,n family=who-starts-agents fix=say the helper program cuts and cleans the log and decides each step, and your session starts the agents it names and hands their replies back to it first=A1 origin=late: the page says the helper program starts the agents, but the calling session starts every agent.
F36.7 sev=blocking trigger=B2 ac=scope at=docs/user-guide/commands.md:280 anchor=src/superclaude/skills/sc-handoff-protocol/SKILL.md:134 chk=n,y,n,n family=exit-code-meaning fix=add to the code 2 row that the helper program itself failed (reason internal_usage) and that the log holds no conversation first=A1 origin=late: code 2 is also what a failed program step gives, so the row sends that reader to check the arguments, log and output folder.
