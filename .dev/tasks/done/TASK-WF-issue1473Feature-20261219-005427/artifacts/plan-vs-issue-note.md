# Plan compared with the issue and the model skills (worker brief, step 2)

Modules the plan touches: scripts/release_prep.py, promote.sh, release.sh, and the tests and harness the issue lists. No new module, script, test file or fixture file. Two small additions beyond the issue's list are asked about, not assumed: tests/release_prep/test_parity.py and .dev/issues/1385/findings-ledger.md (both break otherwise; see REPORT.md findings 1 and 2).

Tests the plan adds: one new-mode test (parametrized over the seven legs) in test_check.py, one failing-line test in the promote tests, two in the release tests, and one added call in the existing read-only rule test. The issue asks for one new-mode test and one small behaviour test per caller; the release side has two because one covers `before` and one covers `merge` (the call site that passes `--skip-tag`).

Cut during this comparison: a third release test (`tag`), the line-range deletion in Task 5 (now a list of six functions), and any matrix of error codes.

Judgement calls the issue left open and the plan settled: the mode is `check [X.Y.Z] --at <sha> [--skip-tag]`; the version may be left out and is then read from pyproject at the commit (keeps that read out of promote.sh); `release.sh` calls the mode through one small function `prep_check`, replacing `prep_gate`.
