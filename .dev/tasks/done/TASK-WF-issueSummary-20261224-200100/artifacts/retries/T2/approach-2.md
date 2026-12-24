783eabeef3d6af5bb739b71791e4ad0956c426bc
Implementer claims, not verified evidence.
Built: `_all_asks` cuts with `_ends_exchange` and drops notice records (AC1, AC2, last sentence of AC3).
Built: `_repeats_pending` compares a printed copy with pending Dispatch views through `_copy_test` (AC1, AC2).
Built: `_build` adds `unparsed` to every view; `ForwardReader._one` adds `replied` after a person's reply (AC3).
Why: `_settle` keeps an ask pending after a reply ending in "?", so the view itself has to remember the reply.
Believed met: AC1-AC3 by the new tests in tests/asks/test_decision_cursor.py, AC4 by the affected test run, AC5 by not touching module.py.
Missed: the plan allows one more cursor field and this adds two.
