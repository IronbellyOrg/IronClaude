6d66246279f1cbbbdfb63e7a3a56279c7accdf1e 01b8db7126d067fef2dc484070d2e27c5b0d30c8
T7.AC1 met tests/skills/test_issue_research_runner.py:967, tests/skills/test_issue_research_runner.py:978
T7.AC2 met tests/skills/test_issue_research_runner.py:990
T7.AC3 met tests/skills/test_issue_research_runner.py:1001
T7.AC4 met tests/skills/test_issue_research_runner.py:985, .dev/issues/1104/research/run.py:1118
T7.AC5 met .dev/issues/1104/research/run.py:1375
F1.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:1351 anchor="a reply without them makes the record `unavailable`" chk=n,n,n,y family=jev-usage-missing fix=read the usage figures before any shape or probability check, make a reply without both unavailable, and test an invalid reply without usage first=A1 origin=new: an invalid reply without usage is retried and its request goes uncounted.
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:540 anchor="Before each request add its estimated price at 0.042 USD per million input tokens to one running total" chk=n,n,n,y family=jev-spend-uncounted fix=reserve the spend before the probe question and test it first=A1 origin=new: the probe question is not added to the running total.
F1.3 sev=minor trigger=none ac=T7.AC2 at=.dev/issues/1104/research/run.py:1322 anchor="Store as Jev token counts only the usage figures of the replies" chk=n,n,n,n family=jev-zero-fill fix=store only the token names reported first=A1 origin=new: a missing output count is stored as 0.
