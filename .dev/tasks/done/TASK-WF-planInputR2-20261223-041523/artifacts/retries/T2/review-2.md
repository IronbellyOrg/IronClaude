f516b5987d7104e95032f5dfbf8a24067575147d ca75d1f205887ac25f0e698bf23010f30d6e92ae
F1.1 resolved
F1.2 resolved
F1.3 resolved
T2.AC1 met .dev/issues/1104/research/run.py:332-334, tests/skills/test_issue_research_runner.py:286-300
T2.AC2 met .dev/issues/1104/research/run.py:340-348, tests/skills/test_issue_research_runner.py:303-317
T2.AC3 met .dev/issues/1104/research/run.py:523-524, tests/skills/test_issue_research_runner.py:338-342
T2.AC4 met .dev/issues/1104/research/run.py:541-549, tests/skills/test_issue_research_runner.py:345-365
T2.AC5 met .dev/issues/1104/research/run.py:340-343, tests/skills/test_issue_research_runner.py:368-375
T2.AC6 met .dev/issues/1104/research/run.py:429-468, tests/skills/test_issue_research_runner.py:378-394
T2.AC7 met .dev/issues/1104/research/run.py:500-504, tests/skills/test_issue_research_runner.py:397-410
T2.AC8 met .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/source.md:17, .dev/issues/1104/research/run.py:497-505
F2.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:443 anchor="A failed or unavailable call is a recorded failure." chk=n,n,n,y family=jev-uncaught-error fix=catch http.client.HTTPException, treat a reply whose answers, answer entry or usage is not an object as invalid, add a test case for each covers="A failed or unavailable call is a recorded failure." first=A1 origin=late: some bad Jev replies crash the call instead of being recorded.
F2.2 sev=minor trigger=none ac=scope at=.dev/issues/1104/research/run.py:548 anchor=.dev/issues/1104/research/run.py:526 chk=n,n,n,n family=shared-model-false-reason fix=compare only served ids that are not None first=A1 origin=late: two seats with no served model also get the shared-model reason.
F2.1 resolved
