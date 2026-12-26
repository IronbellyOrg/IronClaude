argv: uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME=/tmp/tmp.CT7kzNFIHF PYTHONDONTWRITEBYTECODE=1 pytest tests/cli/test_mcp_honest_results.py -k 'without_a_shell or missing_program or cannot_start' -q -p no:cacheprovider --deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=14 of=21 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261226-113658/t4-failing-20261226T131029Z-eb9a3dc0.log sha256=eb9a3dc01c1e1740e476c7d10f9f77186db74ef01980ee5d1419d281a070b8d0 bytes=2050 lines=21 redactions=0
@@ raw 2-11 sha256=316a5ee0647904ab453657803ab47a3688b4acc521b9f2b4ca60a7818d7a277e
=================================== FAILURES ===================================
______________________ test_commands_run_without_a_shell _______________________
tests/cli/test_mcp_honest_results.py:197: in test_commands_run_without_a_shell
    assert "shell" not in seen[0]
E   AssertionError: assert 'shell' not in {'shell': True, 'env': environ({'AIDEV_HEARTBEAT_URL': '', 'AIDEV_ORCA_NATIVE_ENDPOINT_FILE': '/home/coder/.aidev-orca...of-coder/pytest-2770/test_commands_run_without_a_sh0/config'}), 'executable': '/bin/bash', 'capture_output': True, ...}
______________ test_program_that_cannot_start_is_a_failed_result _______________
tests/cli/test_mcp_honest_results.py:220: in test_program_that_cannot_start_is_a_failed_result
    assert result.returncode == 126
E   AssertionError: assert 127 == 126
E    +  where 127 = CompletedProcess(args='/tmp/pytest-of-coder/pytest-2770/test_program_that_cannot_start0/broken-program', returncode=12...rr='/tmp/pytest-of-coder/pytest-2770/test_program_that_cannot_start0/broken-program: line 1: not: command not found\n').returncode
@@ raw 18-21 sha256=e8ac367a0da266ca3c4c486b54529ac7172730662cc34747c4c2eba617d9f804
=========================== short test summary info ============================
FAILED tests/cli/test_mcp_honest_results.py::test_commands_run_without_a_shell
FAILED tests/cli/test_mcp_honest_results.py::test_program_that_cannot_start_is_a_failed_result
2 failed, 1 passed, 9 deselected, 1 warning in 1.80s
