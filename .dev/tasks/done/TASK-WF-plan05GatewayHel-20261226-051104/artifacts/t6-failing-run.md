argv: uv run pytest tests/unit/test_ccsession_tiers.py -p no:cacheprovider -q -k test_model_refresh_logs_outside_the_lock
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=9 of=16 truncated=no
raw: .dev/evidence/TASK-WF-plan05GatewayHel-20261226-051104/t6-failing-run-20261226T054637Z-50a80610.log sha256=50a80610640e7a5526b2cf0c61129929ad21fcbee1faf19a72dfdbc00a929ec5 bytes=1269 lines=16 redactions=0
@@ raw 2-7 sha256=f2836d2bec7789371c5feb7a4806e8460b929f8948b09805d039220e265eb3c5
=================================== FAILURES ===================================
___________________ test_model_refresh_logs_outside_the_lock ___________________
tests/unit/test_ccsession_tiers.py:5426: in test_model_refresh_logs_outside_the_lock
    assert free, "the log line is written while the lock is held"
E   AssertionError: the log line is written while the lock is held
E   assert False
@@ raw 14-16 sha256=4a7fbf11fca631d5535f3745cfff6369acefdde5194ac101c2fd4c8bae6b2511
=========================== short test summary info ============================
FAILED tests/unit/test_ccsession_tiers.py::test_model_refresh_logs_outside_the_lock
1 failed, 356 deselected, 1 warning in 2.84s
