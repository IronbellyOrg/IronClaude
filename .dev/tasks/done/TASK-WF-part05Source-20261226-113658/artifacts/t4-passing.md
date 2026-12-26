argv: uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME=/tmp/tmp.eEzAloteU6 PYTHONDONTWRITEBYTECODE=1 pytest tests/cli/test_mcp_honest_results.py tests/cli/test_install_mcp_cli.py tests/cli/test_install_mcp_tavily.py tests/cli/test_install_mcp_registry.py tests/cli/test_install_codegraph.py tests/cli/test_install_retired_mcp.py -q -p no:cacheprovider --deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=10 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261226-113658/t4-passing-20261226T131631Z-7038b7bc.log sha256=7038b7bc6406c6e6c30deb52d2076ed910ba18023b00542ab7b7ee7a521feca5 bytes=864 lines=10 redactions=0
@@ raw 10-10 sha256=45fd938b00b1bf9287431c9b3acfb60a682fa9920668748ec7273dbd5c07273e
215 passed, 1 skipped, 1 warning in 3.89s
