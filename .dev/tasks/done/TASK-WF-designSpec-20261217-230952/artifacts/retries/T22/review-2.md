65e40644763515adc311d68252d0882a097ae8f6 5fd4c63115a0d82e50732b6ad0d545adc5193667
Status lines for earlier blocking findings (reviewer): F1.1 resolved; F1.2 resolved
AC marks (reviewer; line numbers counted from the files):
- T22.AC1 met. T22.AC1@tests/sweep/test_asks.py:1645-1647 and tests/sweep/test_asks.py:1650-1668
- T22.AC2 met. T22.AC2@tests/sweep/test_asks.py:1720-1724 and tests/sweep/fixtures/ask-format-coverage.jsonl:13-17
- T22.AC3 unmet (F2.1). T22.AC3@tests/sweep/test_asks.py:1591-1594
F2.1 sev=blocking trigger=B1 ac=T22.AC3 at=tests/sweep/test_asks.py:1591 anchor="If slice 0 observed a form with no detector, the test names it as a failed criterion instead of skipping it." chk=y,n,n,n family=observed-form-undetected-not-named fix=add an announced-file-ask example that has no marker line and no `ask_format` line (the announcement names the file only in prose, as the two undetected logged asks did), expect count 0, and name `announced-file-ask` in `FAILED_CRITERIA` (and in the test that reads it) covers="names it as a failed criterion instead of skipping it" first=start origin=late: `.dev/issues/1298/coverage/summary.md` sections 4.2 and 7 list announced-file-ask as a form with no detector (2 of 3 asks undetected); the only non-synthetic example of that form carries a marker line, so the marker route catches it and the test passes without naming the undetected shape.
F2.1 resolved
