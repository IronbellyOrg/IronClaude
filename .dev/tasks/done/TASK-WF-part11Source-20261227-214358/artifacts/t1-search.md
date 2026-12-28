argv: git grep -nIE 'clean_command_names|clean-command-names|clean_command' -- . ':(exclude).dev'
exit code: 0
result: pass
complete: yes
summary: kind=command kept=4 of=4 truncated=no
raw: .dev/evidence/TASK-WF-part11Source-20261227-214358/t1-search-20261227T214957Z-292c9b95.log sha256=292c9b9585d8d285c54827b69746fb635124f5a725e376ac3476a264a8ded695 bytes=380 lines=4 redactions=0
@@ raw 1-4 sha256=292c9b9585d8d285c54827b69746fb635124f5a725e376ac3476a264a8ded695
src/superclaude/cli/dev_archive/cli.py:564:def clean_command(
tests/unit/test_cli_install.py:820:def test_removed_clean_command_names_script_not_packaged():
tests/unit/test_cli_install.py:822:    assert not (PKG / "scripts/clean_command_names.py").exists()
tests/worktree_cleanup/test_runner.py:1353:def test_literal_pathspecs_only_for_the_clean_command(runner_cls, monkeypatch):
