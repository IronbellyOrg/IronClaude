argv: uv run pytest tests/hooks/test_launch_level_guard.py tests/skills/test_issue_orca_worktree.py tests/hooks/test_launch_level_guard_registration.py tests/hooks/test_launch_level_guard_with_identity.py tests/hooks/test_launch_level_guard_l2_tokens.py tests/hooks/test_launch_level_guard_worker.py tests/hooks/test_launch_level_guard_speed.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=11 of=98 truncated=no
raw: .dev/evidence/TASK-WF-part04Source-20261227-080509/t2-green-20261227T090344Z-5e9e47f1.log sha256=5e9e47f1ddc0e0ec9da2adbe55f35fdab8a4a000e5a2f81ca7f91002c865fbc0 bytes=7979 lines=98 redactions=0
@@ raw 82-89 sha256=93d4ad67ed5f77ccd0389658a3eb4ec060199e1fdc064d568f51c299f88e24f1
=================================== FAILURES ===================================
______________ test_speed_large_commands[heredoc-git-words-64KB] _______________
tests/hooks/test_launch_level_guard_speed.py:50: in test_speed_large_commands
    assert worst < LARGE_LIMIT_S, (
E   AssertionError: T-SPD-5 heredoc-git-words-64KB: slowest run 3.923 s, limit 3.5 s
E   assert 3.922944316174835 < 3.5
----------------------------- Captured stdout call -----------------------------
T-SPD-5 guard, governed FS, heredoc-git-words-64KB | 100 | 1224.0 ms | 2037.0 ms | every run under 3.5 s (asserted; design target 1 s, reported) | FAIL (over 1 s design target): max 3922.9 ms; exit [2]
@@ raw 96-98 sha256=c6bd39cd2f4ae14e1e3c45ac20246bb0e6053e0c62d0a414dc366504366961ef
=========================== short test summary info ============================
FAILED tests/hooks/test_launch_level_guard_speed.py::test_speed_large_commands[heredoc-git-words-64KB]
1 failed, 5762 passed, 1 warning in 802.88s (0:13:22)
