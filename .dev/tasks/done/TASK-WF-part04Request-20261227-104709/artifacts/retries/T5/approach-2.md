04db39d3e7102decd93d88d05e2cc1b9b9a55c8a
Implementer claims (attempt 2, the one fix pass after the first review):
- Attempt 1 wrote README.md lines, the LEFT-OUT-RULES.md section (D1 to D10 and limits) and tests/test_score_purity.py, and saved the runs; the first review met AC1, AC3, AC4, AC5 and raised four blockers under AC2.
- Attempt 2 corrected three statements (D2, D3, the B-today limit) and reworded D4, D5, D7, D9 and two limits, and grew the check script /tmp/ic1671/impl6/doc_checks.py from 18 to 55 checks.
- Still open (F1.4): the script checks cases picked by hand, so some statements or clauses have no check, and the run sits in t5-doc-checks-2.md while the criterion names t5-doc-checks.md.
