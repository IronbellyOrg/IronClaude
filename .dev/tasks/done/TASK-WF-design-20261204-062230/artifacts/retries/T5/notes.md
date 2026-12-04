94c45195b0379d1e549050d6b6b7f62be18b2ec2
A1 r1-1 F1.3 minor tests/skills/test_issue_prepare.py:261 ac=scope n,n,n,n The one-mutation-per-field bound is checked over a whole world (fields.count(field) <= world.runs), so in a two-run test a doubled send in run 1 and none in run 2 would pass the scan; other assertions of those tests still catch it.
A1 r1-1 F1.4 minor tests/skills/test_issue_prepare.py:55 ac=scope n,n,n,n WRITE_METHODS matches whole arguments only, so the single-argument forms --method=PUT and -XPUT are not rejected; the helper sends neither form.
A2 r2-1 F2.1 minor tests/skills/test_issue_prepare.py:55 ac=scope n,n,n,n Same two advisory points as F1.3 and F1.4, raised again in the re-review.
superseded A1 r1-1 F1.2 minor ./artifacts/t5-pytest.log:6 ac=T5.AC2 n,n,n,n The log had no temporary edit for the non-GET clause; edit E was added and logged in the fix pass, so the gap is closed.
