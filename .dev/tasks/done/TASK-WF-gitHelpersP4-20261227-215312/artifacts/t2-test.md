argv: uv run pytest tests/skills tests/release_prep tests/vcs tests/test_progress.py -q -n 8 --deselect tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=10 of=205 truncated=no
raw: .dev/evidence/TASK-WF-gitHelpersP4-20261227-215312/t2-test-20261227T220933Z-cc86daec.log sha256=cc86daec3dd242c60ce72560dbb30e3c3f19e7cc10e0ebed1a7655c12e3cbd68 bytes=15965 lines=205 redactions=0
@@ raw 182-188 sha256=71aa4d9d88b2a47d74c9646d50181f96add714131a849a6980a2447a68d6a40a
=================================== FAILURES ===================================
__________ test_the_only_mentions_of_sc_git_are_the_known_prose_ones ___________
[gw4] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_implement_commit_rules.py:229: in test_the_only_mentions_of_sc_git_are_the_known_prose_ones
    assert matches, (path.name, line[:120])
E   AssertionError: ('ledger.md', '**Three readers, three levels of strictness.** `_parse_ledger` of `archive_workspace.py` reads every line: each must mat')
E   assert []
@@ raw 203-205 sha256=4f1942c3657aa19e61dda9d72066bc7af7864c6f449d7e62a64d29de1f03df34
=========================== short test summary info ============================
FAILED tests/skills/test_implement_commit_rules.py::test_the_only_mentions_of_sc_git_are_the_known_prose_ones
1 failed, 12781 passed, 29 skipped, 2 xfailed, 9 warnings in 259.54s (0:04:19)
