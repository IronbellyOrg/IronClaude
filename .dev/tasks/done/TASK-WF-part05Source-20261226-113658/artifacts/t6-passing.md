argv: uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME=/tmp/tmp.B3w7FyQVCJ PYTHONDONTWRITEBYTECODE=1 pytest tests/cli/test_mcp_honest_results.py tests/cli/test_install_mcp_cli.py tests/cli/test_install_mcp_tavily.py tests/cli/test_install_mcp_registry.py tests/cli/test_install_codegraph.py tests/cli/test_install_retired_mcp.py -q -p no:cacheprovider --deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=11 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261226-113658/t6-passing-20261226T132751Z-d8d45f33.log sha256=d8d45f334ef108bcb283b58562c29e8bc0a7adf480f2de655126661e52a78295 bytes=933 lines=11 redactions=0
@@ raw 11-11 sha256=3dee396a18427145bd22fd2d7c63ba9646d517b4de58ce339bf4bada189b98f0
237 passed, 1 warning in 3.48s
