argv: uv run pytest tests/skills tests/release_prep -q -n 8
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=31 of=210 truncated=no
raw: .dev/evidence/TASK-WF-releaseP3-20261227-200907/t4-test-20261227T205258Z-6333031d.log sha256=6333031d53a9d2c8bc009465a55404820f58ed22f4078db9d393c74b029c214d bytes=16533 lines=210 redactions=0
@@ raw 166-192 sha256=59ae564bcc2b565c4b0849740566723565bf3ae55a51e7762d8b8c7f588a5bc3
=================================== FAILURES ===================================
_____________ test_every_gh_line_is_repo_scoped_or_in_the_baseline _____________
[gw7] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_testing_baselines.py:117: in test_every_gh_line_is_repo_scoped_or_in_the_baseline
    assert not problems, "\n".join(problems)
E   AssertionError: new unscoped gh line, not in the baseline: src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:124  unknown gh_failed "gh pr view failed (exit $rc)"
E     new unscoped gh line, not in the baseline: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:700  name=$(gh api "users/$login" --jq .name </dev/null 2>/dev/null)
E     in the baseline but not an unscoped gh line any more: src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:121
E     in the baseline but not an unscoped gh line any more: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:693
E   assert not ['new unscoped gh line, not in the baseline: src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:124 ... the baseline but not an unscoped gh line any more: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:693']
_ test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message _
[gw2] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_api_error_recovery_run.py:495: in test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message
    assert any(sim.is_api_error(e) for e in transcript()), (
E   AssertionError: no terminal error record; screen tail:
E     [Screen Reader Mode: on via flag]
E     Permission Required: Trust this folder?
E     > /tmp/pytest-of-coder/pytest-5299/popen-gw2/test_real_cli_halts_on_a_scrip0/wor
E     > k
E     Files here can run code without asking.
E     Learn more: https://code.claude.com/docs/en/permissions
E     y. Yes, I trust this folder
E     n. No, exit
E     Enter y/n:
E     enter to confirm · esc to cancel
E   assert False
E    +  where False = any(<generator object test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message.<locals>.<genexpr> at 0x7e022c7c7780>)
@@ raw 207-210 sha256=9619785ffbfdd9a172d9dcb13e0fa326824f9b0899c854c3cf91fd642fd8ca9b
=========================== short test summary info ============================
FAILED tests/skills/test_release_testing_baselines.py::test_every_gh_line_is_repo_scoped_or_in_the_baseline
FAILED tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message
2 failed, 11584 passed, 15 skipped, 2 xfailed, 9 warnings in 236.40s (0:03:56)
