5c9b0be5ef7e9621d3882a924ea62607c00d3dc5 9776b91f5dd695a6d94efa22d3b693d15644e31d
T3.AC1 met tests/unit/test_ccsession_tiers.py:1998
T3.AC2 met ./artifacts/t3-red.log:15 (F1.1 concerns the content of this log)
F1.1 sev=blocking trigger=B3 ac=scope at=./artifacts/t3-red.log:21 anchor=a line of t3-red.log showing a real credential value from the captured environment (value not repeated here) chk=amiss:n,false:n,harm:y,constraint:n family=secret-exposure-in-evidence-log fix=make the test print only variable names when it fails, and re-save the red log first=start origin=new: pytest printed the whole captured environment, real secrets included, when the new test failed, and the log is saved under .dev/tasks, which is always staged.
