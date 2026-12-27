argv: uv run --extra dev pytest tests/unit/test_cli_install.py -q -k finding_profile
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=10 of=17 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-161836/t4-red-1-20261227T171752Z-090f7bd1.log sha256=090f7bd15f7ed7558d2645f851781c2ac00bfee13ff00fbb9b95a1fec502f215 bytes=1416 lines=17 redactions=0
@@ raw 2-8 sha256=07a2a497e490a2e2d962f2b8dc0a7e757e5901b395e005a34c854cbde67b155b
=================================== FAILURES ===================================
______________ test_removed_finding_profile_template_not_packaged ______________
tests/unit/test_cli_install.py:817: in test_removed_finding_profile_template_not_packaged
    assert not (PKG / path).exists()
E   AssertionError: assert not True
E    +  where True = exists()
E    +    where exists = (PosixPath('/home/coder/workspaces/worktrees/IronClaude/issue-1782/src/superclaude') / 'skills/sc-cleanup-audit-protocol/templates/finding-profile.md').exists
@@ raw 15-17 sha256=2abc79b958727dea81a1502aa9ba52d8dfd6703b66a6d55c7f30904c200af679
=========================== short test summary info ============================
FAILED tests/unit/test_cli_install.py::test_removed_finding_profile_template_not_packaged
1 failed, 86 deselected, 1 warning in 1.60s
