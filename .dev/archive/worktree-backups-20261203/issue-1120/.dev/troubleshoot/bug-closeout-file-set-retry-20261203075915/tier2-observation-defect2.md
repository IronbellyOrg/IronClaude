# Defect 2 observation (same shell, run 2, exit status of pytest: 1 = the failure is the finding)

Command: `PYTHONPATH=. uv run pytest /tmp/ic1120/test_equal_ts.py -k equal_second_reopen_is_missed_today -p no:cacheprovider -q -s --rootdir=.` from the repository root. The test is a temporary file outside the repository; it reuses the closeout test suite's own helpers (`make_world`, `run_issue`, `comment`, the fake `gh`) and runs the real `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`. Nothing in the repository was edited.

Setup: a counting done-marker comment created at `2026-11-19T09:30:00Z`, timeline `closed` at 08:00:00Z and `reopened` at `2026-11-19T09:30:00Z` (the same second as the marker).

```text
WITNESS code=0 line='ISSUE settled n=12 links=closing how=closed_now note=already_there' writes=[['issue', 'close']]
AssertionError: (0, 'ISSUE settled n=12 links=closing how=closed_now note=already_there\n', '')
E   assert 0 == 1        (wanted: ISSUE ... why=reopened note=already_there, exit 1, no writes)
1 failed, 304 deselected
```

Reading: with the reopen in the same second as the marker, `settle.sh` does not see a reopen, runs `gh issue close` and settles. The expected behaviour is `escalated why=reopened` and no write. Run against the fake `gh` of the test suite, not against GitHub.
