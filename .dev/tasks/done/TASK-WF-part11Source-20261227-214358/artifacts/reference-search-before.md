argv: git grep -nIE 'clean_command_names|clean-command-names|clean_command' -- . ':(exclude).dev'
exit code: 0
result: pass
complete: yes
summary: kind=command kept=5 of=5 truncated=no
raw: .dev/evidence/TASK-WF-part11Source-20261227-214358/reference-search-before-20261227T214707Z-00c3122e.log sha256=00c3122e20152062dd013512269ee73cf42186a42fd30ea5df6c75140c2de6db bytes=473 lines=5 redactions=0
@@ raw 1-5 sha256=00c3122e20152062dd013512269ee73cf42186a42fd30ea5df6c75140c2de6db
src/superclaude/cli/dev_archive/cli.py:564:def clean_command(
src/superclaude/scripts/README.md:7:- **clean_command_names.py** - Command name cleaning utility
src/superclaude/scripts/clean_command_names.py:10:    python scripts/clean_command_names.py
tests/unit/test_cli_install.py:156:README.md __init__.py clean_command_names.py ic session-init.sh
tests/worktree_cleanup/test_runner.py:1353:def test_literal_pathspecs_only_for_the_clean_command(runner_cls, monkeypatch):
