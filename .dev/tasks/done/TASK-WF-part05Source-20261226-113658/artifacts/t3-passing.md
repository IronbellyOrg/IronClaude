argv: uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME=/tmp/tmp.zTirh9IjXf PYTHONDONTWRITEBYTECODE=1 pytest tests/cli/test_mcp_honest_results.py tests/cli/test_install_mcp_cli.py tests/cli/test_install_mcp_tavily.py tests/cli/test_install_mcp_registry.py -q -p no:cacheprovider --deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=8 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261226-113658/t3-passing-20261226T130819Z-def3d61d.log sha256=def3d61d9a4e997597243451c155e7b1d41fea67182fcac4634e578b1025613b bytes=703 lines=8 redactions=0
@@ raw 8-8 sha256=7797afa9e502e3b102d423e1c52dd667a0e85117b6c096c2c6fbf48bfbbaa447
67 passed, 1 skipped, 1 warning in 2.35s
