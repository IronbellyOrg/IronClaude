argv: uv run --extra dev pytest tests/unit/test_cli_install.py tests/skills tests/release_prep -q -n auto
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=21 of=191 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-161836/t4-test-1-20261227T165050Z-25ee6842.log sha256=25ee68428c97ac19fed8408af52314e526434bd8c28000deaf9759ca3f5711bd bytes=14902 lines=191 redactions=0
@@ raw 165-182 sha256=58fce91e87f4bbeefc4cb6db611c8cf5f5574f4d7fa97f6eeb1a85c3a453f45f
=================================== FAILURES ===================================
_ test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message _
[gw6] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_api_error_recovery_run.py:495: in test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message
    assert any(sim.is_api_error(e) for e in transcript()), (
E   AssertionError: no terminal error record; screen tail:
E     [Screen Reader Mode: on via flag]
E     Permission Required: Trust this folder?
E     > /tmp/pytest-of-coder/pytest-4836/popen-gw6/test_real_cli_halts_on_a_scrip0/wor
E     > k
E     Files here can run code without asking.
E     Learn more: https://code.claude.com/docs/en/permissions
E     y. Yes, I trust this folder
E     n. No, exit
E     Enter y/n:
E     enter to confirm · esc to cancel
E   assert False
E    +  where False = any(<generator object test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message.<locals>.<genexpr> at 0x7965b5206a80>)
@@ raw 189-191 sha256=ee3a83673ecbf3f7ebb08074579b63ff23666ccc76a8988a409758a2a561ba52
=========================== short test summary info ============================
FAILED tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message
1 failed, 11528 passed, 15 skipped, 2 xfailed, 29 warnings in 149.87s (0:02:29)
