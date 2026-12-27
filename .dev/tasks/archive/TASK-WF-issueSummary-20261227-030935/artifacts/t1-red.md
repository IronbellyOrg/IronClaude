argv: uv run pytest tests/pr_submit/test_pr_submit_template.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=33 of=40 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-030935/t1-red-20261227T040246Z-c25bc141.log sha256=c25bc141f9ab89e79df924ce75e4c550f759812d8b5ec066f0bbd9d2e9f29834 bytes=3034 lines=40 redactions=0
@@ raw 2-28 sha256=033bb1c4ca59698f9f8306e5ac2a7716d7ea0b0b352bc52ec83f9641b2a4cef7
=================================== FAILURES ===================================
____________ test_plain_body_names_every_heading_in_template_order _____________
tests/pr_submit/test_pr_submit_template.py:27: in test_plain_body_names_every_heading_in_template_order
    assert result.returncode == 1
E   AssertionError: assert 127 == 1
E    +  where 127 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1576/src/superclaude/skills/sc-pr-su...nClaude/issue-1576/src/superclaude/skills/sc-pr-submit-protocol/scripts/check-pr-body.sh: No such file or directory\n').returncode
__________ test_template_text_passes_and_one_removed_heading_is_named __________
tests/pr_submit/test_pr_submit_template.py:34: in test_template_text_passes_and_one_removed_heading_is_named
    assert (ok.returncode, ok.stdout) == (0, "pr_body_template: ok\n")
E   AssertionError: assert (127, '') == (0, 'pr_body_template: ok\n')
E     
E     At index 0 diff: 127 != 0
E     Use -v to get more diff
________ test_heading_with_pattern_characters_is_matched_as_fixed_text _________
tests/pr_submit/test_pr_submit_template.py:46: in test_heading_with_pattern_characters_is_matched_as_fixed_text
    assert (result.returncode, result.stdout) == (1, f"missing: {heading}\n")
E   AssertionError: assert (127, '') == (1, 'missing:...pplicable)\n')
E     
E     At index 0 diff: 127 != 1
E     Use -v to get more diff
_______________ test_no_template_passes_and_bad_arguments_exit_2 _______________
tests/pr_submit/test_pr_submit_template.py:51: in test_no_template_passes_and_bad_arguments_exit_2
    assert (none.returncode, none.stdout) == (0, "pr_body_template: no template\n")
E   AssertionError: assert (127, '') == (0, 'pr_body_...o template\n')
E     
E     At index 0 diff: 127 != 0
E     Use -v to get more diff
@@ raw 35-40 sha256=457212dd937de756bcac22261a3de86cf41350c5ca95458a816219cdbd48772d
=========================== short test summary info ============================
FAILED tests/pr_submit/test_pr_submit_template.py::test_plain_body_names_every_heading_in_template_order
FAILED tests/pr_submit/test_pr_submit_template.py::test_template_text_passes_and_one_removed_heading_is_named
FAILED tests/pr_submit/test_pr_submit_template.py::test_heading_with_pattern_characters_is_matched_as_fixed_text
FAILED tests/pr_submit/test_pr_submit_template.py::test_no_template_passes_and_bad_arguments_exit_2
4 failed, 1 warning in 92.07s (0:01:32)
