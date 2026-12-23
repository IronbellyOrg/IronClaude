7757629ccbce02f24c2c4e613551591bb5d5cde0
Implementer claims (attempt 2):
- Built the tasklist locator, its memo, the main-checkout label and the activity rule inside read_progress_inputs (probes.py), plus tests in tests/sweep/test_probes_allowlist.py.
- Chose the locator reads (the head of source.md and of the contract, 4096 bytes, regular files only) and a memo on the Budget object, as the task text says.
- Believed AC1 met by the three-worktree test and the five-session collect test, AC2 by the tied and untied package test, AC3 by the two-package test, AC4 by the no-evidence test, AC5 by the 105-package memo test, AC6 by the whole sweep suite, AC7 because module.py is untouched.
- Did not test the ledger shape whose last record is a complete with tasks still open.
