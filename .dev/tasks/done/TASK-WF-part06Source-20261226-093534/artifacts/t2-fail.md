argv: uv run pytest -p no:cacheprovider -q -rA tests/swarm/test_kill_cmd.py -k 'unavailable_exits_usage or runs_inside or help_states_known_limit'
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=22 of=29 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261226-084437/t2-fail-20261226T094936Z-9e01199e.log sha256=9e01199e80728811de49d17cf5cdba4c48b383125daffb06245c31749e7b69bd bytes=2582 lines=29 redactions=0
@@ raw 2-18 sha256=47b0d2932db49c6a40a532f96f195aa9fa047670597167b03a54577ca9a606b8
=================================== FAILURES ===================================
____________________ test_kill_tmux_unavailable_exits_usage ____________________
tests/swarm/test_kill_cmd.py:112: in test_kill_tmux_unavailable_exits_usage
    assert "tmux is not installed" in result.stderr
E   AssertionError: assert 'tmux is not installed' in 'swarm kill: tmux is not available (missing on PATH or already nested inside a tmux session); detached jobs require tmux\n'
E    +  where 'swarm kill: tmux is not available (missing on PATH or already nested inside a tmux session); detached jobs require tmux\n' = <Result SystemExit(2)>.stderr
__________________________ test_kill_runs_inside_tmux __________________________
tests/swarm/test_kill_cmd.py:133: in test_kill_runs_inside_tmux
    assert result.exit_code == EXIT_OK, result.output
E   AssertionError: swarm kill: tmux is not available (missing on PATH or already nested inside a tmux session); detached jobs require tmux
E     
E   assert 2 == 0
E    +  where 2 = <Result SystemExit(2)>.exit_code
______________ test_kill_help_states_known_limit_and_drops_nested ______________
tests/swarm/test_kill_cmd.py:143: in test_kill_help_states_known_limit_and_drops_nested
    assert "own tmux session" in text
E   AssertionError: assert 'own tmux session' in 'Usage: swarm kill [OPTIONS] JOB_ID Terminate a detached swarm tmux session (T07.08 / FR-005). Tears down the live ``s...) observe the terminated job. When omitted, only the tmux session is torn down. -h, --help Show this message and exit.'
@@ raw 25-29 sha256=755818ca7dcef399f07e0f8a3f23dcb63fcbdfb08bf64638594aac726ec25f32
=========================== short test summary info ============================
FAILED tests/swarm/test_kill_cmd.py::test_kill_tmux_unavailable_exits_usage
FAILED tests/swarm/test_kill_cmd.py::test_kill_runs_inside_tmux - AssertionEr...
FAILED tests/swarm/test_kill_cmd.py::test_kill_help_states_known_limit_and_drops_nested
3 failed, 17 deselected, 1 warning in 2.00s
