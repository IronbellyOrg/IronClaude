argv: uv run pytest tests/unit/test_cli_install.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=10 of=18 truncated=no
raw: .dev/evidence/TASK-WF-part11Source-20261227-214358/t1-red-20261227T214944Z-5eccb0ed.log sha256=5eccb0edf16ebc46b321290a54c86384a7451e6d17f3b35fc89a4860b800016d bytes=1493 lines=18 redactions=0
@@ raw 3-9 sha256=173b4902c59f2a420b90e8ef2a6c3f75dfa5d8239a7741dfdf56b4bf475ac1f8
=================================== FAILURES ===================================
_____________ test_removed_clean_command_names_script_not_packaged _____________
tests/unit/test_cli_install.py:822: in test_removed_clean_command_names_script_not_packaged
    assert not (PKG / "scripts/clean_command_names.py").exists()
E   AssertionError: assert not True
E    +  where True = exists()
E    +    where exists = (PosixPath('/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude') / 'scripts/clean_command_names.py').exists
@@ raw 16-18 sha256=cbb92ff11b70b20086704bed5509b1b67740f12a25e2b790ef43c561b51eb054
=========================== short test summary info ============================
FAILED tests/unit/test_cli_install.py::test_removed_clean_command_names_script_not_packaged
1 failed, 87 passed, 1 warning in 5.63s
