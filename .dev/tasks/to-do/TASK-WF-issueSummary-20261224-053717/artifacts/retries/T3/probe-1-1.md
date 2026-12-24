c449e0531e0e9b6ddac48bb7a100b90c86dc0470
family: run-list-failure-wording
form: a ledger failure on the Run list that lacks the wording `_call` gives (command named with its binary, hint on a non-zero exit)
command: grep -n -F -e "orca-failure: " -e "_ORCA_HINT}?" src/superclaude/cli/sweep/ledger.py
before: _fetch_runs raises at lines 337, 340 and 344 with no hint for a non-zero exit; _call at line 259 carries the hint
coupled sites: docs/user-guide/run-ledger.md:67 (expects the hint)
after: _fetch_runs raises at lines 337, 340 and 347; the last one names the binary and adds the hint on a non-zero exit (test_build.py test_orca_failure_raises exit case); 2606 tests passed
