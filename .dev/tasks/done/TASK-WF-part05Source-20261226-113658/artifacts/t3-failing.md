argv: uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME=/tmp/tmp.3V3TqrYP5a PYTHONDONTWRITEBYTECODE=1 pytest tests/cli/test_mcp_honest_results.py::test_similar_server_name_is_not_installed -q -p no:cacheprovider --deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=10 of=17 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261226-113658/t3-failing-20261226T130758Z-2180e575.log sha256=2180e57552cd4598e83d97ed759c4bdabc1a913dfe049dd1966211fbc7768516 bytes=1418 lines=17 redactions=0
@@ raw 2-8 sha256=cad5e50006282f8d10117feb3ee1cc72db0f3082d0393684c0ef31912e6719c3
=================================== FAILURES ===================================
__________________ test_similar_server_name_is_not_installed ___________________
tests/cli/test_mcp_honest_results.py:169: in test_similar_server_name_is_not_installed
    assert install_mcp.check_mcp_server_installed("tavily") is False
E   AssertionError: assert True is False
E    +  where True = <function check_mcp_server_installed at 0x7b09b70f8ae0>('tavily')
E    +    where <function check_mcp_server_installed at 0x7b09b70f8ae0> = install_mcp.check_mcp_server_installed
@@ raw 15-17 sha256=611ca2e03aff645845916c6ea6bef6d82b92c9168e689f831da606c60632cdb3
=========================== short test summary info ============================
FAILED tests/cli/test_mcp_honest_results.py::test_similar_server_name_is_not_installed
1 failed, 1 warning in 5.77s
