argv: uv run pytest -p no:cacheprovider -q -rA tests/swarm/test_kill_cmd.py tests/swarm/test_attach_cmd.py -k 'exact_session_name or longer_id or attach_inside'
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=28 of=36 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261226-084437/t1-fail-20261226T094642Z-a84bb4e3.log sha256=a84bb4e35b97b3a4c2230b893383d038e344b621d582d9332e29cde4d4c698bc bytes=2463 lines=36 redactions=0
@@ raw 2-23 sha256=2f1b1f5bac4be553f7be7ce7fb421c75ccfa0e9558ca9722d835f9bfa174b4f4
=================================== FAILURES ===================================
_________________ test_kill_and_lookup_pass_exact_session_name _________________
tests/swarm/test_kill_cmd.py:391: in test_kill_and_lookup_pass_exact_session_name
    assert _target_values(recorder.calls) == ["=swarm-job1", "=swarm-job1"]
E   AssertionError: assert ['swarm-job1', 'swarm-job1'] == ['=swarm-job1', '=swarm-job1']
E     
E     At index 0 diff: 'swarm-job1' != '=swarm-job1'
E     Use -v to get more diff
_____________ test_kill_real_tmux_leaves_job_with_longer_id_alone ______________
tests/swarm/test_kill_cmd.py:411: in test_kill_real_tmux_leaves_job_with_longer_id_alone
    assert swarm_tmux.has_session("job1") is False
E   AssertionError: assert True is False
E    +  where True = <function has_session at 0x7dff71576b60>('job1')
E    +    where <function has_session at 0x7dff71576b60> = swarm_tmux.has_session
____________________ test_attach_passes_exact_session_name _____________________
tests/swarm/test_attach_cmd.py:235: in test_attach_passes_exact_session_name
    assert attach_calls[0][attach_calls[0].index("-t") + 1] == "=swarm-job1"
E   AssertionError: assert 'swarm-job1' == '=swarm-job1'
E     
E     - =swarm-job1
E     ? -
E     + swarm-job1
@@ raw 31-36 sha256=a311ec4f0f1d860f3fdb777abb4757b4a360a7665b655fe85316d52bb3e9ad5b
=========================== short test summary info ============================
PASSED tests/swarm/test_attach_cmd.py::test_attach_inside_tmux_exits_usage
FAILED tests/swarm/test_kill_cmd.py::test_kill_and_lookup_pass_exact_session_name
FAILED tests/swarm/test_kill_cmd.py::test_kill_real_tmux_leaves_job_with_longer_id_alone
FAILED tests/swarm/test_attach_cmd.py::test_attach_passes_exact_session_name
3 failed, 1 passed, 27 deselected, 1 warning in 2.14s
