argv: uv run --extra dev pytest tests/unit/test_cli_install.py tests/skills tests/release_prep -q -n auto
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=21 of=191 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-161836/t4-test-3-20261227T165423Z-0dbe984c.log sha256=0dbe984c3675831781e8ddb18e4c80bb4060795757d6de29b7379a51ce614b3e bytes=14902 lines=191 redactions=0
@@ raw 165-182 sha256=e4e1932dfd58722f9bec33a156fe4d9944ab060d04d5af66836138f31d441b33
=================================== FAILURES ===================================
_ test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message _
[gw6] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_api_error_recovery_run.py:495: in test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message
    assert any(sim.is_api_error(e) for e in transcript()), (
E   AssertionError: no terminal error record; screen tail:
E     [Screen Reader Mode: on via flag]
E     Permission Required: Trust this folder?
E     > /tmp/pytest-of-coder/pytest-4840/popen-gw6/test_real_cli_halts_on_a_scrip0/wor
E     > k
E     Files here can run code without asking.
E     Learn more: https://code.claude.com/docs/en/permissions
E     y. Yes, I trust this folder
E     n. No, exit
E     Enter y/n:
E     enter to confirm · esc to cancel
E   assert False
E    +  where False = any(<generator object test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message.<locals>.<genexpr> at 0x7552e88c5d80>)
@@ raw 189-191 sha256=8df8b44cf688dd9da663e666d5c53fe22065914e2c2995f26b9d65b04c28b178
=========================== short test summary info ============================
FAILED tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message
1 failed, 11528 passed, 15 skipped, 2 xfailed, 29 warnings in 143.43s (0:02:23)
