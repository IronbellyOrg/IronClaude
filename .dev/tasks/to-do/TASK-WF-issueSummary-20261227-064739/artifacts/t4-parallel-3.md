argv: bash /tmp/impl1969-run.sh make test
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=69 of=1014 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-064739/t4-parallel-3-20261227T090408Z-1940cb76.log sha256=1940cb76c12925df004651bdfea4ed46017387abdabac460569e51ba85f2099d bytes=84115 lines=1014 redactions=0
@@ raw 3-12 sha256=37903aea7a67fde796c46b9e34aa10b906790fd0e747c0efc2b56be600eee7d0
============================= test session starts ==============================
platform linux -- Python 3.12.13, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1969
configfile: pyproject.toml
testpaths: tests
plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0, xdist-3.9.0
created: 28/28 workers
28 workers [55828 items]
@@ raw 790-824 sha256=87b2714d5e9311ee440d620465608143c1e16346b4dee79ee911ab04265d1514
=================================== FAILURES ===================================
___ test_a_failing_json_publish_is_one_stderr_line_and_changes_nothing_else ____
[gw19] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
tests/sweep/test_cli_contract.py:1756: in test_a_failing_json_publish_is_one_stderr_line_and_changes_nothing_else
    assert result.stdout == normal.stdout
E   assert '{"schema_ver...-sweep.md"}\n' == '{"schema_ver...-sweep.md"}\n'
E     
E     Skipping 92 identical leading characters in diff, use -v to show
E     Skipping 1130 identical trailing characters in diff, use -v to show
E     - -27T08:45:29Z", "end": "2026-12-27T08:45:29Z"}, "scope": {"runs": ["run_aaaaaaaaaaaa"], "root": "/tmp/pytest-of-coder/pytest-4046/popen-gw19/test_a_failing_json_publish_is0/root", "worktrees": 1}, "window": "6h", "orca_available": true, "sources": [{"name": "orca worker-list run_aaaaaaaaaaaa", "coverage": "read", "age_seconds": null, "unscanned": null}, {"name": "orca Run run_aaaaaaaaaaaa", "coverage": "not tied to this project", "age_seco...
E     
E     ...Full output truncated, use '-vv' to show
_ test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message _
[gw22] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
tests/skills/test_api_error_recovery_run.py:478: in test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message
    assert any(sim.is_api_error(e) for e in transcript()), (
E   AssertionError: no terminal error record; screen tail:
E     [Screen Reader Mode: on via flag]
E     Permission Required: Trust this folder?
E     > /tmp/pytest-of-coder/pytest-4046/popen-gw22/test_real_cli_halts_on_a_scrip0/wo
E     > rk
E     Files here can run code without asking.
E     Learn more: https://code.claude.com/docs/en/permissions
E     y. Yes, I trust this folder
E     n. No, exit
E     Enter y/n:
E     enter to confirm · esc to cancel
E   assert False
E    +  where False = any(<generator object test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message.<locals>.<genexpr> at 0x79774d0a3510>)
_____________________ test_at_most_three_calls_run_at_once _____________________
[gw2] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
tests/review/test_review_handoff_eval_runner.py:780: in test_at_most_three_calls_run_at_once
    assert fake.peak == 3
E   assert 2 == 3
E    +  where 2 = <test_review_handoff_eval_runner.Fake object at 0x7a9e65ab8ce0>.peak
@@ raw 972-984 sha256=bdb6cdc94ce2e34e8ffa1314cb5dda52357c782bf7be0f93cc046bdf42df5fdd
=========================== short test summary info ============================
FAILED tests/sweep/test_cli_contract.py::test_a_failing_json_publish_is_one_stderr_line_and_changes_nothing_else
FAILED tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message
FAILED tests/review/test_review_handoff_eval_runner.py::test_at_most_three_calls_run_at_once
= 3 failed, 55730 passed, 86 skipped, 10 xfailed, 179 warnings in 808.45s (0:13:28) =
============================= test session starts ==============================
platform linux -- Python 3.12.13, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1969
configfile: pyproject.toml
plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0, xdist-3.9.0
collected 114 items
@@ raw 996-1003 sha256=84b8b71d75254f94610e9cc32acb5a77793d0d83c6aeb0b6f4c5ff5148ed55fb
=================================== FAILURES ===================================
_______________ test_speed_large_commands[backslash-lines-64KB] ________________
tests/hooks/test_launch_level_guard_speed.py:50: in test_speed_large_commands
    assert worst < LARGE_LIMIT_S, (
E   AssertionError: T-SPD-5 backslash-lines-64KB: slowest run 5.051 s, limit 3.5 s
E   assert 5.050904342904687 < 3.5
----------------------------- Captured stdout call -----------------------------
T-SPD-5 guard, governed FS, backslash-lines-64KB | 100 | 795.4 ms | 1069.6 ms | every run under 3.5 s (asserted; design target 1 s, reported) | FAIL (over 1 s design target): max 5050.9 ms; exit [0]
@@ raw 1010-1012 sha256=db65afd8d34928130f4dce791489b22d5e701291772b4d92e5acc6d2c3707397
=========================== short test summary info ============================
FAILED tests/hooks/test_launch_level_guard_speed.py::test_speed_large_commands[backslash-lines-64KB]
============= 1 failed, 113 passed, 1 warning in 437.92s (0:07:17) =============
