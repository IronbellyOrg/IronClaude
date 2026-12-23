ebbf1164f136365d40930e6fcc672f9cbcf77612 d885d57efe4f804609317072087ac409ef77fb74
F1.1 resolved
T9.AC1 met `tests/skills/test_issue_research_runner.py:1255`
T9.AC2 met `tests/skills/test_issue_research_runner.py:1276`
T9.AC3 met `tests/skills/test_issue_research_runner.py:1301`
T9.AC4 met `tests/skills/test_issue_research_runner.py:1320`
T9.AC5 met `tests/skills/test_issue_research_runner.py:1337`
T9.AC6 met `.dev/issues/1104/research/run.py:1624`
F2.1 sev=minor trigger=none ac=scope at=.dev/issues/1104/research/score.py:101 anchor=.dev/issues/1104/research/run.py:1286 chk=n,n,n,n family=unrun-stage-time-zero fix=report None for the times of stages that never ran on the 10,000-issue set covers="screen, judge and total time" first=A1 origin=new: word ranking makes no model call on the 10,000-issue set yet its row shows 0.0 seconds, and Jev's row shows 0.0 seconds for a judge step that never ran.
F2.2 sev=minor trigger=none ac=T9.AC2 at=tests/skills/test_issue_research_runner.py:1293 anchor="the cheapest overall passer ranks first" chk=n,n,n,n family=rank-token-test fix=in the ranking test, give two passing arms different token counts and make the cheaper one slower first=A1 origin=new: the two passers in the ranking test have equal tokens, so it would still pass if ranking used time alone.
