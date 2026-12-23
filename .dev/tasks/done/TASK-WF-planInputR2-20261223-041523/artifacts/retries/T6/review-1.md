77377978b8f347b0065cb21168a823bf80adc59c bee4f2e0f0a968e8053482b2b1a2694e40ddfc9d
T6.AC1 met tests/skills/test_issue_research_runner.py:895-902
T6.AC2 unmet tests/skills/test_issue_research_runner.py:905-918 (F6.1)
T6.AC3 met tests/skills/test_issue_research_runner.py:916-918
T6.AC4 met tests/skills/test_issue_research_runner.py:921-926
T6.AC5 met .dev/issues/1104/research/run.py:1229-1245
F6.1 sev=blocking trigger=B1 ac=T6.AC2 at=tests/skills/test_issue_research_runner.py:915 anchor="the union is still screened and judged with its tokens stored" chk=y,n,n,n family=wordrank-judge-untested fix=flag an issue of the union, assert a judge call, a ruling and tokens of both calls first=A1 origin=new: the test never reaches the judge.
F6.2 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:1214 anchor="Start from the ranking in `.dev/issues/1104/worker-research/probe_wordrank.py`" chk=n,n,n,y family=wordrank-query-heading fix=drop the fixed heading line before building the query and test that its words do not count first=A1 origin=new: the ranking query includes the file heading.
F6.3 sev=minor trigger=none ac=T6.AC3 at=tests/skills/test_issue_research_runner.py:881 anchor=tests/skills/test_issue_research_runner.py:917 chk=n,n,n,n family=wordrank-fixture-identical-lists fix=make the two top lists differ in the test data first=A1 origin=new: the test cannot tell the union from one list.
F6.1 resolved
F6.2 resolved
