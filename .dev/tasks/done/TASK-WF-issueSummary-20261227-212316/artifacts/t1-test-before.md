argv: uv run pytest tests/test_progress.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=11 of=18 truncated=no
raw: .dev/evidence/T1/t1-test-before-20261227T213922Z-da58d502.log sha256=da58d502fec23654710300aaaa8d59321866af856a2c01512e781f456274fd6f bytes=1351 lines=18 redactions=0
@@ raw 2-9 sha256=b5fff15ccdda18a526687127448ceff4d5c0e471ef3fbc00612faeeaf9bd038e
=================================== FAILURES ===================================
_______ test_task_records_without_a_start_line_are_still_held_to_the_pin _______
tests/test_progress.py:456: in test_task_records_without_a_start_line_are_still_held_to_the_pin
    assert (facts.state, facts.reason) == ("conflict", reason)
E   AssertionError: assert ('ok', None) == ('conflict', 'plan-changed')
E     
E     At index 0 diff: 'ok' != 'conflict'
E     Use -v to get more diff
@@ raw 16-18 sha256=0e4932b67c9afe42476ec5c4a7c7c163d4a5aa9238b0767f4f1f1bd20bb2669e
=========================== short test summary info ============================
FAILED tests/test_progress.py::test_task_records_without_a_start_line_are_still_held_to_the_pin
1 failed, 58 passed, 1 warning in 4.43s
