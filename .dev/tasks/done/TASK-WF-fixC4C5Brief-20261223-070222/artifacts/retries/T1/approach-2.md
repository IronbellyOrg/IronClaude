Implementer claims, not verified evidence.
One function `_bash_answers` in sweep/asks.py decides what answers a Bash ask; `_dispatch_all` and `_settled_by` (dispatch kind only) use it.
The ask's own result answers unless it is a failure, a send receipt, a background notice (any command, per the coordinator) or a timeout.
A waiting ask is answered by a `Re: Question` reply (JSON or plain) in a later ordinary `check`; Orca's three notices are excluded; each reply id once.
Believed met: AC1 to AC6 in tests/sweep/test_asks.py and tests/asks/test_decision_cursor.py; 3424 tests passed.
