7757629ccbce02f24c2c4e613551591bb5d5cde0 tree=76eda42b0914b8d00b04d9abe64bc485a5213bf1
F1.1 resolved
T7.AC1 met. tests/sweep/test_probes_allowlist.py:4884 (three active worktrees and a finished one) and 4918 (the five-session collect test: five orca_rows, three progress rows, activeWorktrees 3); activity rule at src/superclaude/cli/sweep/probes.py:1707.
T7.AC2 unmet (F2.1). tests/sweep/test_probes_allowlist.py:4957 covers only a ledger whose last record is a start; the other shape, a complete with tasks still open, has no row. The without-locator drop-out and the version-one limit comment are covered in the same test.
T7.AC3 met. tests/sweep/test_probes_allowlist.py:4987: two package facts, total 4, label "two +2 pkgs".
T7.AC4 met. tests/sweep/test_probes_allowlist.py:4957 (bare fixture: active None, reason no-evidence); rule at probes.py:1713.
T7.AC5 met. tests/sweep/test_probes_allowlist.py:5039 and _many_packages at 5032 (105 packages, memoized equals unmemoized, a new size and a new mtime_ns invalidate); memo at probes.py:216.
T7.AC6 met. The test-file diff only appends.
T7.AC7 met. src/superclaude/cli/sweep/module.py:406 is unchanged.
F2.1 sev=blocking trigger=B1 ac=T7.AC2 at=tests/sweep/test_probes_allowlist.py:4957 anchor="whose last ledger record is a start or a complete with tasks still open" chk=y,n,n,n family=ac2-complete-variant fix=add a locator-tied fixture whose ledger ends on a complete with a task still open and assert active is True and tasks.open is 1 covers="a complete with tasks still open" first=A1 origin=late: Only the start-ended ledger is tested; the code path is the same for both, because the binding at probes.py:1683 does not read the last record kind, but the complete-with-open-tasks clause of the AC still has no evidence row.
F2.1 resolved
