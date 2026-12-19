d6077307bb7b30248a0c9d6d4712c79f6bdf97ac
Implementer notes for attempt 3 (claims, not evidence):
- Tests were written first and run once on the start code with -v: ./artifacts/t3-red.log shows 17 FAILED (line 36 is the anchored-rerun test) and the guard-labelled tests PASSED.
- Guard-labelled tests and their PASSED lines in ./artifacts/t3-red.log: strict-parser cases lines 30-33; stub refusals lines 90-94; symlink refusals lines 99-100; the two anchor shape cases lines 109-110.
- The code and templates were then rebuilt from attempt 2 (value comparison in finish); no test was added or relabelled afterwards.
- ./artifacts/t3-green.log shows 147 passed; ruff check clean; make sync-dev and make verify-sync clean.
