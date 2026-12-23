ebbf1164f136365d40930e6fcc672f9cbcf77612 2f0416e8c2f4242ca384c95f59f2df332b84130b
T9.AC1 met .dev/issues/1104/research/score.py:264; tests/skills/test_issue_research_runner.py:1255
T9.AC2 met .dev/issues/1104/research/score.py:282; tests/skills/test_issue_research_runner.py:1276
T9.AC3 met .dev/issues/1104/research/score.py:173; tests/skills/test_issue_research_runner.py:1302
T9.AC4 met .dev/issues/1104/research/score.py:61; tests/skills/test_issue_research_runner.py:1320
T9.AC5 met .dev/issues/1104/research/score.py:97; tests/skills/test_issue_research_runner.py:1337
T9.AC6 met T9.AC6@.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/source.md:17; .dev/issues/1104/research/run.py:1652
F1.1 sev=blocking trigger=B2 ac=scope at=.dev/issues/1104/research/score.py:73 anchor=.dev/issues/1104/research/run.py:1193; "For each arm and set give the found count, each miss by issue number" chk=n,y,n,y family=found-count-10k fix=set screen_only = set_name == "s10k" and arm in AT_10K and add a test with judged baseline records on the 10,000-issue set covers="For each arm and set give the found count" first=A1 origin=new: the found count is blanked for every arm on the 10,000-issue set, also for arms that screen and judge there.
F1.2 sev=minor trigger=none ac=scope at=.dev/issues/1104/research/score.py:112 anchor=none chk=n,n,n,n family=retention-only-zeros fix=give empty values, not zeros, for tokens and time when a row's attempts made no model call first=A1 origin=new: the word-ranking row on the 10,000-issue set shows 0 tokens and 0.0 seconds although no model was called.
