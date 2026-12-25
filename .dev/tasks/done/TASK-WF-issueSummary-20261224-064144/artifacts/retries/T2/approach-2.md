a68827ca05ef70f2d929a4850fdfcaf9979fab45
Implementer claims (not verified by this file):
Built decide_worker.py: a read-only proof from the session's saved conversation, the Run's worker list and a tab record.
T2.AC1: the cases in tests/asks/test_decision_decide_worker.py. T2.AC2: person_typed() and its parametrized tests.
T2.AC3: only bind_run and read_workers call Orca. T2.AC4: the test file passes (62 with the owned tests).
Fixed F1.1 (damaged conversation line) in the fix pass and F2.1 (queued meta message) in the one repair.
Open: the reason text for a failed Run lookup says "no Run bound" also when Orca is unavailable.
