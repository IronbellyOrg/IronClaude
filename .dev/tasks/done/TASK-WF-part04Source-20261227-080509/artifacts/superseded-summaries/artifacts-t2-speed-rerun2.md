argv: uv run pytest tests/hooks/test_launch_level_guard_speed.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=11 of=18 truncated=no
raw: .dev/evidence/TASK-WF-part04Source-20261227-080509/t2-speed-rerun2-20261227T091224Z-87741c10.log sha256=87741c109afd6db2c2503fa4f1dda16f2035b8f33ad4b1e5e4978c67c2106d07 bytes=1573 lines=18 redactions=0
@@ raw 2-9 sha256=fddb6542c6774fb88feb227b2429bf68dc642291330bc395a59767fdd8698365
=================================== FAILURES ===================================
_______________ test_speed_large_commands[git-status-lines-64KB] _______________
tests/hooks/test_launch_level_guard_speed.py:50: in test_speed_large_commands
    assert worst < LARGE_LIMIT_S, (
E   AssertionError: T-SPD-5 git-status-lines-64KB: slowest run 4.812 s, limit 3.5 s
E   assert 4.811784409219399 < 3.5
----------------------------- Captured stdout call -----------------------------
T-SPD-5 guard, governed FS, git-status-lines-64KB | 100 | 1109.6 ms | 1573.6 ms | every run under 3.5 s (asserted; design target 1 s, reported) | FAIL (over 1 s design target): max 4811.8 ms; exit [0]
@@ raw 16-18 sha256=3afb03b74e3d58a8f16b1612839b734c9260bdc1c34b2bede370a6f625ab00fa
=========================== short test summary info ============================
FAILED tests/hooks/test_launch_level_guard_speed.py::test_speed_large_commands[git-status-lines-64KB]
1 failed, 3 passed, 1 warning in 342.06s (0:05:42)
