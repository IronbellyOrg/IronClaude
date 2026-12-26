argv: uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME=/tmp/tmp.JKvwdW3TnA PYTHONDONTWRITEBYTECODE=1 pytest tests/cli/test_mcp_honest_results.py tests/cli/test_install_mcp_cli.py tests/cli/test_install_mcp_tavily.py tests/cli/test_install_mcp_registry.py -q -p no:cacheprovider --deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=9 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261226-113658/t5-passing-20261226T132235Z-424cc58f.log sha256=424cc58fcc87118c613974d949504a274006d87d60af8d20142e4e9b8108f431 bytes=783 lines=9 redactions=0
@@ raw 9-9 sha256=92e85a78872eec5015ac22d11b5140e508fa1419c7f650cc8bf3b67a6ee68e6d
92 passed, 1 skipped, 1 warning in 0.89s
