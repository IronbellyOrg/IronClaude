6d66246279f1cbbbdfb63e7a3a56279c7accdf1e 67f86ba6f74943fa09a0e6fb507cac0e6a0e1bc2
F1.1 open
F1.2 resolved
T7.AC1 met tests/skills/test_issue_research_runner.py:983 tests/skills/test_issue_research_runner.py:994
T7.AC2 met tests/skills/test_issue_research_runner.py:1006
T7.AC3 met tests/skills/test_issue_research_runner.py:1017
T7.AC4 met tests/skills/test_issue_research_runner.py:1001 .dev/issues/1104/research/run.py:1124
T7.AC5 met .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/source.md:17
F2.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:463 anchor="a reply without them makes the record `unavailable`" chk=n,n,n,y family=jev-usage-missing fix=drop the `shape and` guard from the usage check so every reply without both counts is unavailable, change the [1] test row to expect unavailable and add a {} row first=A1 origin=late: an empty or non-object reply has no usage but is marked invalid and asked again.
F2.2 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:1328 anchor="Store as Jev token counts only the usage figures of the replies" chk=n,n,n,y family=jev-usage-partial fix=start jev_tokens empty, add only the names the reply reported, and test a reply carrying only input_tokens first=A1 origin=late: a missing output count is stored as a measured 0.
