argv: uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME=/tmp/tmp.BLGs82ThYA PYTHONDONTWRITEBYTECODE=1 pytest tests/cli/test_mcp_honest_results.py tests/cli/test_install_mcp_cli.py -q -p no:cacheprovider --deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=8 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261226-113658/t2-passing-20261226T130539Z-b424ca4c.log sha256=b424ca4c72a3fa110e8045a829470603dcc774db2bad6c629ed244adeb76f888 bytes=692 lines=8 redactions=0
@@ raw 8-8 sha256=a72faf65f90809dd8b627bace76cb928956f68d31728058f0f534340a75fbeba
33 passed, 1 warning in 1.85s
