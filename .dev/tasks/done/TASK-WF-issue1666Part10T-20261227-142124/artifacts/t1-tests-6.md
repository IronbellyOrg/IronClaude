argv: uv run pytest .dev/eval-workspaces/exp-cost-recording/tests -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=11 of=16 truncated=no
raw: .dev/evidence/TASK-WF-issue1666Part10T-20261227-142124/t1-tests-6-20261227T144426Z-a92502cb.log sha256=a92502cb70e2a7cf7e1efe2bbc07c486f1a379af897bb64d48381da6b0c775a7 bytes=1847 lines=16 redactions=0
@@ raw 6-16 sha256=f83a07ee030b6f0203991212c33736180b74b3a7142b9ffafe285eb5ed744654
=================================== FAILURES ===================================
_ test_the_made_up_study_reports_fail_five_not_run_the_spread_and_both_1_percent_figures _
/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/eval-workspaces/exp-cost-recording/tests/test_result.py:102: in test_the_made_up_study_reports_fail_five_not_run_the_spread_and_both_1_percent_figures
    assert "| elapsed seconds | 10 | 10 | 10 |" in text and "| working seconds | 10 | 10 | 10 |" in text
E   AssertionError: assert ('| elapsed seconds | 10 | 10 | 10 |' in '# Result of issue 1666: the recorder failed, so no saving was tested\n\n## In plain words\n\nBackground: the recorder...-WF-recorderWalk-20261227-103651/long.log`, sha256 2908069ee9b52c3675357da115f994f8dc4e9fa732b48b16ee9a6bef83f03ad9.\n' and '| working seconds | 10 | 10 | 10 |' in '# Result of issue 1666: the recorder failed, so no saving was tested\n\n## In plain words\n\nBackground: the recorder...-WF-recorderWalk-20261227-103651/long.log`, sha256 2908069ee9b52c3675357da115f994f8dc4e9fa732b48b16ee9a6bef83f03ad9.\n')
----------------------------- Captured stdout call -----------------------------
written
written
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_result.py::test_the_made_up_study_reports_fail_five_not_run_the_spread_and_both_1_percent_figures
1 failed, 348 passed in 2.52s
