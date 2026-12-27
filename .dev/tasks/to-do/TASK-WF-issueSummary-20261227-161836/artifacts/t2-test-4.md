argv: uv run --extra dev pytest tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_record.py tests/skills/test_release_testing_protocol.py tests/skills/test_release_testing_baselines.py -q -n auto
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=11 of=29 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-161836/t2-test-4-20261227T164530Z-471adf80.log sha256=471adf80a7d358b37f6685dfc23d93d81f9f2388bb91522f870fe5aebf4d3688 bytes=2614 lines=29 redactions=0
@@ raw 13-20 sha256=b78e054f10edf6a3d44c89eae30e27e0933078da9d05dbe64d37879cd58fd12c
=================================== FAILURES ===================================
_____________ test_every_gh_line_is_repo_scoped_or_in_the_baseline _____________
[gw17] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1782/.venv/bin/python
tests/skills/test_release_testing_baselines.py:117: in test_every_gh_line_is_repo_scoped_or_in_the_baseline
    assert not problems, "\n".join(problems)
E   AssertionError: new unscoped gh line, not in the baseline: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:290  refuse gh_failed "gh issue list failed: $(clip "$(head -n 1 "$WORK/gh.err")")"
E     in the baseline but not an unscoped gh line any more: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:306
E   assert not ['new unscoped gh line, not in the baseline: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:290 ...seline but not an unscoped gh line any more: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:306']
@@ raw 27-29 sha256=961a3319b34829f517e9b5171ef05853a78b56c40df0decd7f0b0afd691a9d10
=========================== short test summary info ============================
FAILED tests/skills/test_release_testing_baselines.py::test_every_gh_line_is_repo_scoped_or_in_the_baseline
1 failed, 618 passed, 29 warnings in 32.72s
