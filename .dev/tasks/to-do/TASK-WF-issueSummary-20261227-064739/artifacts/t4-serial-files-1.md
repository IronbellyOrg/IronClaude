argv: bash /tmp/impl1969-run.sh uv run --extra dev pytest tests/cli/test_verify_sync_hooks.py tests/engine/test_worker.py tests/hooks/test_launch_level_guard_speed.py tests/ci_support/test_local_test_target.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=11 of=21 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-064739/t4-serial-files-1-20261227T083643Z-f7889e11.log sha256=f7889e11a9bc833340d5b5a7bda33dc9365bd5e0434c97804808c728056b8bd1 bytes=1767 lines=21 redactions=0
@@ raw 4-11 sha256=159c641fa03d4b74b463902a5b1db2b545bf1b0d2853d94df97af94427800996
=================================== FAILURES ===================================
______________ test_speed_large_commands[heredoc-git-words-64KB] _______________
tests/hooks/test_launch_level_guard_speed.py:50: in test_speed_large_commands
    assert worst < LARGE_LIMIT_S, (
E   AssertionError: T-SPD-5 heredoc-git-words-64KB: slowest run 6.531 s, limit 3.5 s
E   assert 6.531448015011847 < 3.5
----------------------------- Captured stdout call -----------------------------
T-SPD-5 guard, governed FS, heredoc-git-words-64KB | 100 | 798.7 ms | 1100.2 ms | every run under 3.5 s (asserted; design target 1 s, reported) | FAIL (over 1 s design target): max 6531.4 ms; exit [2]
@@ raw 18-20 sha256=f82526539ec3b73fed7d832264664a61bae4a0fb366a4b1796e5b626a06152cd
=========================== short test summary info ============================
FAILED tests/hooks/test_launch_level_guard_speed.py::test_speed_large_commands[heredoc-git-words-64KB]
1 failed, 117 passed, 1 warning in 463.36s (0:07:43)
