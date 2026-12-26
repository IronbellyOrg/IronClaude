argv: uv run pytest -p no:cacheprovider -q tests/swarm/test_contract_emission.py -k 'times or time' -rA
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=46 of=53 truncated=no
raw: .dev/evidence/TASK-WF-issue1765Part05S-20261226-042249/t4-fail-20261226T050852Z-c62bf27d.log sha256=c62bf27d51b55e734bd8a793e3c6a25653fb9b61dc1999d499142f00b00bff52 bytes=3602 lines=53 redactions=0
@@ raw 2-39 sha256=95a8f63a4bd911d286130430e6eb5cc41cf7c95087742d212cba6b1b32405a7f
=================================== FAILURES ===================================
_________ test_new_run_result_holds_the_start_finish_and_elapsed_time __________
tests/swarm/test_contract_emission.py:725: in test_new_run_result_holds_the_start_finish_and_elapsed_time
    assert _times(out) == (_T0, _T1, 2500)
E   AssertionError: assert ('', '', 0) == ('2026-01-01T...00:03Z', 2500)
E     
E     At index 0 diff: '' != '2026-01-01T00:00:00Z'
E     Use -v to get more diff
____________ test_resumed_run_result_holds_the_times_of_the_resume _____________
tests/swarm/test_contract_emission.py:753: in test_resumed_run_result_holds_the_times_of_the_resume
    assert _times(out) == (_T2, _T3, 7000)
E   AssertionError: assert ('', '', 0) == ('2026-02-02T...00:07Z', 7000)
E     
E     At index 0 diff: '' != '2026-02-02T10:00:00Z'
E     Use -v to get more diff
_____________ test_failed_start_result_holds_the_times[transport] ______________
tests/swarm/test_contract_emission.py:779: in test_failed_start_result_holds_the_times
    assert _times(out) == (_T0, _T1, 2500)
E   AssertionError: assert ('', '', 0) == ('2026-01-01T...00:03Z', 2500)
E     
E     At index 0 diff: '' != '2026-01-01T00:00:00Z'
E     Use -v to get more diff
__________ test_failed_start_result_holds_the_times[empty-model-list] __________
tests/swarm/test_contract_emission.py:779: in test_failed_start_result_holds_the_times
    assert _times(out) == (_T0, _T1, 2500)
E   AssertionError: assert ('', '', 0) == ('2026-01-01T...00:03Z', 2500)
E     
E     At index 0 diff: '' != '2026-01-01T00:00:00Z'
E     Use -v to get more diff
____________ test_new_run_with_the_real_clock_records_ordered_times ____________
tests/swarm/test_contract_emission.py:791: in test_new_run_with_the_real_clock_records_ordered_times
    assert started and finished
E   AssertionError: assert ('')
____________________ test_attempt_times_never_go_backwards _____________________
tests/swarm/test_contract_emission.py:803: in test_attempt_times_never_go_backwards
    assert commands._attempt_times(_T0, 100.0) == (_T0, _T0, 0)
           ^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'superclaude.cli.swarm.commands' has no attribute '_attempt_times'
@@ raw 46-53 sha256=f35e32c1ce23018756a2d3b42b3daba54a948c7f144254c7f4be635c6f723088
=========================== short test summary info ============================
FAILED tests/swarm/test_contract_emission.py::test_new_run_result_holds_the_start_finish_and_elapsed_time
FAILED tests/swarm/test_contract_emission.py::test_resumed_run_result_holds_the_times_of_the_resume
FAILED tests/swarm/test_contract_emission.py::test_failed_start_result_holds_the_times[transport]
FAILED tests/swarm/test_contract_emission.py::test_failed_start_result_holds_the_times[empty-model-list]
FAILED tests/swarm/test_contract_emission.py::test_new_run_with_the_real_clock_records_ordered_times
FAILED tests/swarm/test_contract_emission.py::test_attempt_times_never_go_backwards
6 failed, 34 deselected, 1 warning in 221.54s (0:03:41)
