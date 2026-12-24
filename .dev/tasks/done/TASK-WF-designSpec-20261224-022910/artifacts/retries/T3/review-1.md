4f7c6535c4418477904f615d0140fa91575a4302 c2a64cf41fcc095e4b83e8aabc3209dd2ebe31dd
Reviewer marks (S = src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py, T = tests/skills/test_issue_jev_trial.py):
T3.AC1 unmet (F1.1) S:391, S:449-465
T3.AC2 met S:357-372, S:515-517, T:422
T3.AC3 unmet (F1.2) S:392-398, T:495
T3.AC4 met S:343-354, S:371-372, S:389-390, T:532
T3.AC5 met S:470-488, T:384
T3.AC6 met T:558
T3.AC7 met S:510-534
T3.AC8 met T:384

F1.1 sev=blocking trigger=B1 ac=T3.AC1 at=src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:391 anchor="at most 30 seconds each and 300 seconds a filing" chk=y,n,n,n family=time-limit fix=put one overall clock limit on the whole request (a worker thread joined with a timeout) and add a test where a fake server sends its reply headers a few bytes at a time first=A1 origin=new: The 30-second limit is not enforced on a whole request. The network timeout restarts every time some bytes arrive, and the clock check only runs while the reply body is being read; slowly sent headers ran 6 s against a 1 s limit.
F1.2 sev=blocking trigger=B1 ac=T3.AC3 at=src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:394 anchor="timeout, network error, redirect (not followed), missing usage, other model and missing or out-of-range score each give `not_run` with their closed reason" chk=y,n,n,n family=closed-reason fix=treat a short body as a network error and add a test with a cut-off reply first=A1 origin=new: A connection that drops partway through the reply body is recorded as bad_reply instead of network; read1 returns the partial body without raising.
F1.3 sev=blocking trigger=B4 ac=scope at=tests/skills/test_issue_jev_trial.py:329 anchor="run in a temporary git repository" chk=n,n,n,y family=test-isolation fix=make every test in the file run inside the temporary repository fixture first=A1 origin=new: The new sender tests use the fake server and test key but run from the real checkout.
