argv: uv run --extra dev pytest tests/skills tests/release_prep tests/commands/test_release_testing_command.py -q -n 8
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=21 of=198 truncated=no
raw: .dev/evidence/TASK-WF-releaseTestP2-20261227-181755/t3-suite-20261227T184310Z-6effa5fc.log sha256=6effa5fc1865e48f105f4827d7289969472f2d53a18681e22aa1cabe2bd15ae2 bytes=15048 lines=198 redactions=0
@@ raw 164-181 sha256=e091d4da3cfb5fc53b735215cdfc03254889d51a4f8df928456f17d6ad366364
=================================== FAILURES ===================================
_ test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message _
[gw1] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_api_error_recovery_run.py:495: in test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message
    assert any(sim.is_api_error(e) for e in transcript()), (
E   AssertionError: no terminal error record; screen tail:
E     [Screen Reader Mode: on via flag]
E     Permission Required: Trust this folder?
E     > /tmp/pytest-of-coder/pytest-5019/popen-gw1/test_real_cli_halts_on_a_scrip0/wor
E     > k
E     Files here can run code without asking.
E     Learn more: https://code.claude.com/docs/en/permissions
E     y. Yes, I trust this folder
E     n. No, exit
E     Enter y/n:
E     enter to confirm · esc to cancel
E   assert False
E    +  where False = any(<generator object test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message.<locals>.<genexpr> at 0x788bb0169f20>)
@@ raw 196-198 sha256=587afab09e5ad68851bcf5045524a19b8827f9f54a677943fe6bb3a31c9c12f9
=========================== short test summary info ============================
FAILED tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message
1 failed, 11501 passed, 15 skipped, 2 xfailed, 9 warnings in 269.97s (0:04:29)
