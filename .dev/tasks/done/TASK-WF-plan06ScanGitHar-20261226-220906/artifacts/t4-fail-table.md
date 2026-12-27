argv: uv run pytest tests/skills/test_worker_contract.py -q -p no:cacheprovider -k classification --tb=short
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=10 of=20 truncated=no
raw: .dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/t4-fail-table-20261227T000644Z-b4878415.log sha256=b4878415ac0b3beacc21186c235f32a69511c48c39ded2a3c160b3cc8df264bb bytes=1770 lines=20 redactions=0
@@ raw 5-11 sha256=530bd2d7bd3b6eb8750534c4a19a9de7ce6f24e79e705a0be4cd762d2c08492a
=================================== FAILURES ===================================
________________ test_classification_table_has_no_stale_entries ________________
tests/skills/test_worker_contract.py:5349: in test_classification_table_has_no_stale_entries
    assert not stale, "classified lines no longer present:\n" + "\n".join(
E   AssertionError: classified lines no longer present:
E     src/superclaude/skills/sc-crash-recovery/refs/investigators.md [git stash] - git -C <PROJECT_PATH> stash list
E   assert not [('src/superclaude/skills/sc-crash-recovery/refs/investigators.md', 'git stash', '- git -C <PROJECT_PATH> stash list')]
@@ raw 18-20 sha256=51c6777d428a86073dbcf1f06c3d1d0dadb3e2f66108fd9f00a749800e0366cb
=========================== short test summary info ============================
FAILED tests/skills/test_worker_contract.py::test_classification_table_has_no_stale_entries
1 failed, 281 passed, 1458 deselected, 1 warning in 1.48s
