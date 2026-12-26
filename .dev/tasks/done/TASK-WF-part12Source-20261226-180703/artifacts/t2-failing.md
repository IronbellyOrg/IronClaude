argv: uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME=/tmp/tmp.anKk89o9NK PYTHONDONTWRITEBYTECODE=1 pytest tests/cli/test_mcp_honest_results.py -k program_name --tb=short -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=59 of=66 truncated=no
raw: .dev/evidence/TASK-WF-part12Source-20261226-180703/t2-failing-20261226T183526Z-d599b624.log sha256=d599b6249d1e287ae096ce1ade29ed7e162502358d998882ea624b750394a314 bytes=5258 lines=66 redactions=0
@@ raw 2-50 sha256=b8f7fd77a493063db7374e8919b81e5e74b8fb1c0c666d4b32851bc038cae7e7
=================================== FAILURES ===================================
_______________ test_unusual_program_name_starts_no_program[a&b] _______________
tests/cli/test_mcp_honest_results.py:642: in test_unusual_program_name_starts_no_program
    assert install_mcp.check_binary_available(name) is False
E   AssertionError: assert True is False
E    +  where True = <function check_binary_available at 0x7fab089216c0>('a&b')
E    +    where <function check_binary_available at 0x7fab089216c0> = install_mcp.check_binary_available
_______________ test_unusual_program_name_starts_no_program[a|b] _______________
tests/cli/test_mcp_honest_results.py:642: in test_unusual_program_name_starts_no_program
    assert install_mcp.check_binary_available(name) is False
E   AssertionError: assert True is False
E    +  where True = <function check_binary_available at 0x7fab089216c0>('a|b')
E    +    where <function check_binary_available at 0x7fab089216c0> = install_mcp.check_binary_available
_______________ test_unusual_program_name_starts_no_program[%X%] _______________
tests/cli/test_mcp_honest_results.py:642: in test_unusual_program_name_starts_no_program
    assert install_mcp.check_binary_available(name) is False
E   AssertionError: assert True is False
E    +  where True = <function check_binary_available at 0x7fab089216c0>('%X%')
E    +    where <function check_binary_available at 0x7fab089216c0> = install_mcp.check_binary_available
_______________ test_unusual_program_name_starts_no_program[a b] _______________
tests/cli/test_mcp_honest_results.py:642: in test_unusual_program_name_starts_no_program
    assert install_mcp.check_binary_available(name) is False
E   AssertionError: assert True is False
E    +  where True = <function check_binary_available at 0x7fab089216c0>('a b')
E    +    where <function check_binary_available at 0x7fab089216c0> = install_mcp.check_binary_available
_______________ test_unusual_program_name_starts_no_program[a"b] _______________
tests/cli/test_mcp_honest_results.py:642: in test_unusual_program_name_starts_no_program
    assert install_mcp.check_binary_available(name) is False
E   assert True is False
E    +  where True = <function check_binary_available at 0x7fab089216c0>('a"b')
E    +    where <function check_binary_available at 0x7fab089216c0> = install_mcp.check_binary_available
________________ test_unusual_program_name_starts_no_program[] _________________
tests/cli/test_mcp_honest_results.py:642: in test_unusual_program_name_starts_no_program
    assert install_mcp.check_binary_available(name) is False
E   AssertionError: assert True is False
E    +  where True = <function check_binary_available at 0x7fab089216c0>('')
E    +    where <function check_binary_available at 0x7fab089216c0> = install_mcp.check_binary_available
____________ test_unusual_program_name_starts_no_program[bin/tool] _____________
tests/cli/test_mcp_honest_results.py:642: in test_unusual_program_name_starts_no_program
    assert install_mcp.check_binary_available(name) is False
E   AssertionError: assert True is False
E    +  where True = <function check_binary_available at 0x7fab089216c0>('bin/tool')
E    +    where <function check_binary_available at 0x7fab089216c0> = install_mcp.check_binary_available
______________ test_unusual_program_name_starts_no_program[None] _______________
tests/cli/test_mcp_honest_results.py:642: in test_unusual_program_name_starts_no_program
    assert install_mcp.check_binary_available(name) is False
E   assert True is False
E    +  where True = <function check_binary_available at 0x7fab089216c0>(None)
E    +    where <function check_binary_available at 0x7fab089216c0> = install_mcp.check_binary_available
@@ raw 57-66 sha256=25326cbb51c05bd82f7aeec0f989e013e6457bcc71f3838988d837662c51f0b4
=========================== short test summary info ============================
FAILED tests/cli/test_mcp_honest_results.py::test_unusual_program_name_starts_no_program[a&b]
FAILED tests/cli/test_mcp_honest_results.py::test_unusual_program_name_starts_no_program[a|b]
FAILED tests/cli/test_mcp_honest_results.py::test_unusual_program_name_starts_no_program[%X%]
FAILED tests/cli/test_mcp_honest_results.py::test_unusual_program_name_starts_no_program[a b]
FAILED tests/cli/test_mcp_honest_results.py::test_unusual_program_name_starts_no_program[a"b]
FAILED tests/cli/test_mcp_honest_results.py::test_unusual_program_name_starts_no_program[]
FAILED tests/cli/test_mcp_honest_results.py::test_unusual_program_name_starts_no_program[bin/tool]
FAILED tests/cli/test_mcp_honest_results.py::test_unusual_program_name_starts_no_program[None]
8 failed, 1 passed, 64 deselected, 1 warning in 0.93s
