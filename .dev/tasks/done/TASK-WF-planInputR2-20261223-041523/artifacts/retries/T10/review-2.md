64b1f59736c0ff8611716c04fad910ce0e68307d 7a40161130725a9c121cd5969f11fb496d1d5a76
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F1.5 resolved
F1.6 resolved
T10.AC1 met tests/skills/test_issue_research_runner.py:1420 tests/skills/test_issue_research_runner.py:1435
T10.AC2 met tests/skills/test_issue_research_runner.py:1486
T10.AC3 met tests/skills/test_issue_research_runner.py:1507 tests/skills/test_issue_research_runner.py:1521
T10.AC4 met .dev/issues/1104/research/run.py:2141
F2.1 sev=blocking trigger=B2 ac=scope at=.dev/issues/1104/research/run.py:1840 anchor=.dev/issues/1104/research/score.py:84 chk=n,y,n,n family=unmeasured-as-zero fix=when a candidate is blocked or has unfinished deciding records, say it was not measured or how many records finished instead of turning a missing found count into 0; pick "came closest" only from fully finished arms and say none can be named if there are none; test with no Jev records first=A2 origin=fix-induced: the no-winner recommendation prints a missing found count as 0 and can name an arm as closest when no candidate ran.
F2.2 sev=blocking trigger=B2 ac=scope at=.dev/issues/1104/research/run.py:1808 anchor=.dev/issues/1104/research/run.py:759 chk=n,y,n,n family=invalid-called-unfinished fix=treat invalid replies as finished: say the arm has invalid replies or give its input tokens from the finished records, and do not say records are unfinished; test one invalid candidate record first=A2 origin=fix-induced: an arm with one reply still invalid after the retry is reported as having unfinished records.
