argv: uv run --extra dev pytest tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_record.py tests/skills/test_release_testing_protocol.py tests/skills/test_release_testing_baselines.py -q -n auto
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=15 of=34 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-161836/t2-test-2-20261227T163604Z-d665dae4.log sha256=d665dae407a0c167ee9a87dff3c098b48100b9e8385cd0a7d151fee99cdce8ac bytes=3432 lines=34 redactions=0
@@ raw 14-25 sha256=ac55033a4ccaa1a66ebab0da8675dda4484a01d0e4d558b4986904abae8a3a66
=================================== FAILURES ===================================
_____________ test_every_gh_line_is_repo_scoped_or_in_the_baseline _____________
[gw17] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_testing_baselines.py:117: in test_every_gh_line_is_repo_scoped_or_in_the_baseline
    assert not problems, "\n".join(problems)
E   AssertionError: new unscoped gh line, not in the baseline: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:294  refuse gh_failed "gh issue list failed: $(clip "${err:-no message}")"
E     new unscoped gh line, not in the baseline: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:300  refuse gh_failed "gh issue list returned 10000 open issues (the limit): a candidate parent may be missing"
E     new unscoped gh line, not in the baseline: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:306  and ((.body // "") | test("<!-- sc:release-testing candidate X=[0-9a-f]{40} -->"))) ]'          <<<"$list" 2>/dev/null) || refuse gh_failed "gh issue list printed no JSON array"
E     in the baseline but not an unscoped gh line any more: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:289
E     in the baseline but not an unscoped gh line any more: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:293
E     in the baseline but not an unscoped gh line any more: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:299
E   assert not ['new unscoped gh line, not in the baseline: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:294 ...seline but not an unscoped gh line any more: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:299']
@@ raw 32-34 sha256=3cdd48eb44f0e3990efb6dc8f19a265ce71a520377d3084dffb803c585243d23
=========================== short test summary info ============================
FAILED tests/skills/test_release_testing_baselines.py::test_every_gh_line_is_repo_scoped_or_in_the_baseline
1 failed, 618 passed, 29 warnings in 22.03s
