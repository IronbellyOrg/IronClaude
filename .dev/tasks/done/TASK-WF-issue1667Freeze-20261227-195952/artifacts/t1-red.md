argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=360 of=361 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Freeze-20261227-195952/t1-red-20261227T203029Z-4700a8b0.log sha256=4700a8b07fb467c067478051740a544dc82debe1c22285d2fb9a2b52ac0186f4 bytes=24355 lines=361 redactions=0
@@ raw 2-361 sha256=873af4edcec13dac9a8c668429feda5741ba07ad23f4f2fc22dd847650b21faf
=================================== FAILURES ===================================
_______________ test_only_a_new_failure_that_repeats_is_noticed ________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:99: in test_only_a_new_failure_that_repeats_is_noticed
    assert world.main() == 0
           ^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
    return run.main(
.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
    self.error(msg)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: run.py [-h] {job,schedule,known-good,baseline} ...
run.py: error: unrecognized arguments: --prepare-command true
____________ test_a_run_with_no_failure_line[clean0-patched0-False] ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:122: in test_a_run_with_no_failure_line
    assert world.main() == 0
           ^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
    return run.main(
.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
    self.error(msg)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: run.py [-h] {job,schedule,known-good,baseline} ...
run.py: error: unrecognized arguments: --prepare-command true
____________ test_a_run_with_no_failure_line[clean1-patched1-True] _____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:122: in test_a_run_with_no_failure_line
    assert world.main() == 0
           ^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
    return run.main(
.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
    self.error(msg)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: run.py [-h] {job,schedule,known-good,baseline} ...
run.py: error: unrecognized arguments: --prepare-command true
__________ test_a_patch_that_does_not_apply_stops_before_any_command ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:132: in test_a_patch_that_does_not_apply_stops_before_any_command
    assert world.main(test=f"touch {ran}", lint=f"touch {ran}") == 2
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
    return run.main(
.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
    self.error(msg)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: run.py [-h] {job,schedule,known-good,baseline} ...
run.py: error: unrecognized arguments: --prepare-command true
________________ test_a_missing_patch_stops_before_any_command _________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:142: in test_a_missing_patch_stops_before_any_command
    assert world.main(test=f"touch {ran}", lint=f"touch {ran}") == 2
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
    return run.main(
.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
    self.error(msg)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: run.py [-h] {job,schedule,known-good,baseline} ...
run.py: error: unrecognized arguments: --prepare-command true
_______ test_a_command_past_its_time_is_not_noticed_and_leaves_no_child ________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:158: in test_a_command_past_its_time_is_not_noticed_and_leaves_no_child
    assert world.main(lint=command) == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
    return run.main(
.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
    self.error(msg)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: run.py [-h] {job,schedule,known-good,baseline} ...
run.py: error: unrecognized arguments: --prepare-command true
_________ test_an_interrupted_run_leaves_no_child_no_clone_and_no_lock _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:176: in test_an_interrupted_run_leaves_no_child_no_clone_and_no_lock
    world.main(test=command)
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
    return run.main(
.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
    self.error(msg)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: run.py [-h] {job,schedule,known-good,baseline} ...
run.py: error: unrecognized arguments: --prepare-command true
____________ test_the_baseline_holds_its_lock_while_a_command_runs _____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:186: in test_the_baseline_holds_its_lock_while_a_command_runs
    assert world.main(lint=f"test -e {world.runs}/locks/baseline.lock") == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
    return run.main(
.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
    self.error(msg)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: run.py [-h] {job,schedule,known-good,baseline} ...
run.py: error: unrecognized arguments: --prepare-command true
______________________ test_a_job_lock_stops_the_baseline ______________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:195: in test_a_job_lock_stops_the_baseline
    assert world.main() == 2
           ^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
    return run.main(
.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
    self.error(msg)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: run.py [-h] {job,schedule,known-good,baseline} ...
run.py: error: unrecognized arguments: --prepare-command true
_____ test_every_clone_is_prepared_after_its_patch_and_before_its_commands _____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:218: in test_every_clone_is_prepared_after_its_patch_and_before_its_commands
    assert world.main(prepare=note, lint=lint) == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
    return run.main(
.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
    self.error(msg)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: run.py [-h] {job,schedule,known-good,baseline} ...
run.py: error: unrecognized arguments: --prepare-command sh -c 'cat state.txt >> /tmp/pytest-of-coder/pytest-5257/test_every_clone_is_prepared_a0/seen; echo ready > prepared.txt'
_________ test_a_preparation_that_fails_leaves_no_record_and_no_clone __________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:227: in test_a_preparation_that_fails_leaves_no_record_and_no_clone
    assert world.main(prepare="false") == 2
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
    return run.main(
.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
    self.error(msg)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: run.py [-h] {job,schedule,known-good,baseline} ...
run.py: error: unrecognized arguments: --prepare-command false
_____________ test_the_tests_left_out_replace_what_the_caller_had ______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:236: in test_the_tests_left_out_replace_what_the_caller_had
    assert world.main(lint=f"sh -c 'echo \"$PYTEST_ADDOPTS\" > {seen}'") == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
    return run.main(
.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
    self.error(msg)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: run.py [-h] {job,schedule,known-good,baseline} ...
run.py: error: unrecognized arguments: --prepare-command true
____ test_clean_only_runs_the_unpatched_clone_and_writes_nothing[state0-0] _____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:248: in test_clean_only_runs_the_unpatched_clone_and_writes_nothing
    assert world.main(more=["--clean-only"]) == code
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
    return run.main(
.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
    self.error(msg)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: run.py [-h] {job,schedule,known-good,baseline} ...
run.py: error: unrecognized arguments: --prepare-command true --clean-only
____ test_clean_only_runs_the_unpatched_clone_and_writes_nothing[state1-1] _____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:248: in test_clean_only_runs_the_unpatched_clone_and_writes_nothing
    assert world.main(more=["--clean-only"]) == code
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
    return run.main(
.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
    self.error(msg)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: run.py [-h] {job,schedule,known-good,baseline} ...
run.py: error: unrecognized arguments: --prepare-command true --clean-only
____ test_clean_only_runs_the_unpatched_clone_and_writes_nothing[state2-1] _____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:248: in test_clean_only_runs_the_unpatched_clone_and_writes_nothing
    assert world.main(more=["--clean-only"]) == code
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
    return run.main(
.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
    self.error(msg)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: run.py [-h] {job,schedule,known-good,baseline} ...
run.py: error: unrecognized arguments: --prepare-command true --clean-only
______________ test_the_baseline_adds_one_record_per_fault[False] ______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:162: in test_the_baseline_adds_one_record_per_fault
    assert world.main() == 0
           ^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
    return run.main(
.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
    self.error(msg)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: run.py [-h] {job,schedule,known-good,baseline} ...
run.py: error: unrecognized arguments: --prepare-command true
______________ test_the_baseline_adds_one_record_per_fault[True] _______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:162: in test_the_baseline_adds_one_record_per_fault
    assert world.main() == 0
           ^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
    return run.main(
.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
    self.error(msg)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: run.py [-h] {job,schedule,known-good,baseline} ...
run.py: error: unrecognized arguments: --prepare-command true
_ test_a_baseline_record_says_whether_its_commands_were_the_fixed_ones[make test-make sync-dev-False] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:186: in test_a_baseline_record_says_whether_its_commands_were_the_fixed_ones
    "prepare_command": prepare, "deselected": list(baseline.DESELECTED),
                                                   ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'baseline' has no attribute 'DESELECTED'
_ test_a_baseline_record_says_whether_its_commands_were_the_fixed_ones[true-make sync-dev-True] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:186: in test_a_baseline_record_says_whether_its_commands_were_the_fixed_ones
    "prepare_command": prepare, "deselected": list(baseline.DESELECTED),
                                                   ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'baseline' has no attribute 'DESELECTED'
_ test_a_baseline_record_says_whether_its_commands_were_the_fixed_ones[make test-true-True] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:186: in test_a_baseline_record_says_whether_its_commands_were_the_fixed_ones
    "prepare_command": prepare, "deselected": list(baseline.DESELECTED),
                                                   ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'baseline' has no attribute 'DESELECTED'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_only_a_new_failure_that_repeats_is_noticed
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_a_run_with_no_failure_line[clean0-patched0-False]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_a_run_with_no_failure_line[clean1-patched1-True]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_a_patch_that_does_not_apply_stops_before_any_command
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_a_missing_patch_stops_before_any_command
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_a_command_past_its_time_is_not_noticed_and_leaves_no_child
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_an_interrupted_run_leaves_no_child_no_clone_and_no_lock
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_the_baseline_holds_its_lock_while_a_command_runs
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_a_job_lock_stops_the_baseline
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_every_clone_is_prepared_after_its_patch_and_before_its_commands
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_a_preparation_that_fails_leaves_no_record_and_no_clone
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_the_tests_left_out_replace_what_the_caller_had
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_clean_only_runs_the_unpatched_clone_and_writes_nothing[state0-0]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_clean_only_runs_the_unpatched_clone_and_writes_nothing[state1-1]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_clean_only_runs_the_unpatched_clone_and_writes_nothing[state2-1]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_the_baseline_adds_one_record_per_fault[False]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_the_baseline_adds_one_record_per_fault[True]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_a_baseline_record_says_whether_its_commands_were_the_fixed_ones[make test-make sync-dev-False]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_a_baseline_record_says_whether_its_commands_were_the_fixed_ones[true-make sync-dev-True]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_a_baseline_record_says_whether_its_commands_were_the_fixed_ones[make test-true-True]
20 failed, 17 passed in 12.35s
