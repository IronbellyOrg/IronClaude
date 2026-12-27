813adeb6040609a2f340d73becd1f7f36ea11f27 d96fbada58c49db786537efb766ed18f0df44ec7
T1.AC1 to T1.AC7 marked met; the confirmed blockers below have ac=scope or the plan's rejection rule.

F1.1 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/eligibility.py:116 anchor="a candidate file cannot be read (it may be a writer)" chk=n,n,n,y family=unreadable-candidate-crash fix=Catch OSError in realcheck.candidates and list that session under every name; add a test. first=A1 origin=new: An unopenable session or helper file stops the walk instead of rejecting.
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/eligibility.py:46 anchor="or `record.rows` raises `MissingHelper`, `UnmatchedRecord`, `OpenTask`, `OverlappingTasks` or `UsageError`" chk=n,n,n,y family=stale-check-crash fix=Call sessions.replies at the start of _stale; add a test. first=A1 origin=new: A badly formed reply line raises an uncaught error in _stale.
F1.1 resolved
