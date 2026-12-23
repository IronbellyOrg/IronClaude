f516b5987d7104e95032f5dfbf8a24067575147d 0837f0f2499aa09c1558ad55b9a5f0f6350aab6a
T2.AC1 unmet .dev/issues/1104/research/run.py:399-411 (F1.1)
T2.AC2 met tests/skills/test_issue_research_runner.py:303-317
T2.AC3 met tests/skills/test_issue_research_runner.py:338-342
T2.AC4 unmet tests/skills/test_issue_research_runner.py:345-356 (F1.3)
T2.AC5 met tests/skills/test_issue_research_runner.py:359-366
T2.AC6 met tests/skills/test_issue_research_runner.py:369-385
T2.AC7 met tests/skills/test_issue_research_runner.py:388-401
T2.AC8 met .dev/issues/1104/research/run.py:498-500
F1.1 sev=blocking trigger=B1 ac=T2.AC1 at=.dev/issues/1104/research/run.py:409 anchor="usage, duration and served model are read from its output" chk=y,n,n,n family=duration-source fix=take the duration from duration_ms of the result line, missing is not measured; fake prints a known value and the test asserts it first=A1 origin=new: the duration is timed by the runner, not read from the output.
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:290-300 anchor="It returns the reply text, the four usage counts, duration, served model ids and exit status read from the stream-json output." chk=n,n,n,y family=exit-status fix=add an exit status field set from the return code and assert it first=A1 origin=new: the call record has no exit status.
F1.3 sev=blocking trigger=B1 ac=T2.AC4 at=tests/skills/test_issue_research_runner.py:345-356 anchor="two seats with one served model, makes `probe` fail the `panel` arm" chk=y,n,n,n family=shared-seat-test fix=add a case where two seats name one model and assert the shared-model reason first=A1 origin=new: no test depends on the shared-model rule.
F1.4 sev=minor trigger=none ac=scope at=.dev/issues/1104/research/run.py:449-458 anchor=.dev/issues/1104/research/run.py:458 chk=n,n,n,n family=jev-reply-shape fix=check usage, answers and each answer are objects; catch http.client.HTTPException first=A1 origin=new: a Jev reply of the wrong shape or cut off crashes the command.
