argv: uv run pytest 'tests/hooks/test_launch_level_guard_speed.py::test_speed_large_commands[heredoc-git-words-64KB]' -q -p no:cacheprovider -s
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=9 of=17 truncated=no
raw: .dev/evidence/TASK-WF-part04Source-20261227-080509/t2-speed-rerun-20261227T090527Z-dce93a00.log sha256=dce93a00f59674e9d160b25f49fc800ef5d20c171f8cd818b9054b5a5e9f5551 bytes=1404 lines=17 redactions=0
@@ raw 3-8 sha256=137e50f2284cf03460037727766c6352a4c0a7425e8488a7b2cb4bd252c163f0
=================================== FAILURES ===================================
______________ test_speed_large_commands[heredoc-git-words-64KB] _______________
tests/hooks/test_launch_level_guard_speed.py:50: in test_speed_large_commands
    assert worst < LARGE_LIMIT_S, (
E   AssertionError: T-SPD-5 heredoc-git-words-64KB: slowest run 4.293 s, limit 3.5 s
E   assert 4.29256283515133 < 3.5
@@ raw 15-17 sha256=c7b9f0de592e2fa3160fd9454bae5b42a716b3a1e0c78ee1a3a2927004d960d4
=========================== short test summary info ============================
FAILED tests/hooks/test_launch_level_guard_speed.py::test_speed_large_commands[heredoc-git-words-64KB]
1 failed, 1 warning in 87.31s (0:01:27)
