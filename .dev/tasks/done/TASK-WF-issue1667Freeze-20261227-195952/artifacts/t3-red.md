argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=426 of=458 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Freeze-20261227-195952/t3-red-20261227T203616Z-f3d49f1d.log sha256=f3d49f1d29e63f4a84f84bb3af5ee499164a8f8a970cbb6817e255db2a79a63f bytes=34265 lines=458 redactions=0
@@ raw 3-378 sha256=1e89b6a79c37bc026b15130e7dc18e93d9952d00f4619e9c725589c84da1dcbc
=================================== FAILURES ===================================
__________ test_an_unscored_set_runs_its_cells_in_order[proof-cells0] __________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:103: in test_an_unscored_set_runs_its_cells_in_order
    assert made.run(name, live=False) == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
_______ test_an_unscored_set_runs_its_cells_in_order[calibration-cells1] _______
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:103: in test_an_unscored_set_runs_its_cells_in_order
    assert made.run(name, live=False) == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
_____ test_a_scored_set_runs_two_at_a_time_and_a_second_start_runs_nothing _____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:109: in test_a_scored_set_runs_two_at_a_time_and_a_second_start_runs_nothing
    assert made.run("scored-1") == 0
           ^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
___ test_a_set_that_may_not_run_is_refused_with_no_job[scored-1-False-True] ____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:127: in test_a_set_that_may_not_run_is_refused_with_no_job
    made.run(name, live=live)
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
___ test_a_set_that_may_not_run_is_refused_with_no_job[scored-1-True-False] ____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:127: in test_a_set_that_may_not_run_is_refused_with_no_job
    made.run(name, live=live)
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
_____ test_a_set_that_may_not_run_is_refused_with_no_job[proof-True-True] ______
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:127: in test_a_set_that_may_not_run_is_refused_with_no_job
    made.run(name, live=live)
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
__ test_a_set_that_may_not_run_is_refused_with_no_job[calibration-True-True] ___
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:127: in test_a_set_that_may_not_run_is_refused_with_no_job
    made.run(name, live=live)
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
__________ test_changed_files_stop_a_scored_set_before_the_next_cell ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:140: in test_changed_files_stop_a_scored_set_before_the_next_cell
    made.run("scored-1")
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
___________ test_the_first_broken_record_stops_the_set_with_no_retry ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:146: in test_the_first_broken_record_stops_the_set_with_no_retry
    assert made.run("calibration", live=False, parallel=1) == 3
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
_________ test_a_broken_record_found_before_a_launch_stops_the_set_too _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:155: in test_a_broken_record_found_before_a_launch_stops_the_set_too
    assert made.run("proof", live=False) == 3 and not made.launched
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
______________ test_a_stand_in_record_does_not_finish_a_live_cell ______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:160: in test_a_stand_in_record_does_not_finish_a_live_cell
    assert made.run("proof", live=False) == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
____________ test_an_ended_unjudged_run_is_judged_and_not_run_again ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:167: in test_an_ended_unjudged_run_is_judged_and_not_run_again
    assert made.run("proof", live=False) == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
__ test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell[launch0] ___
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:177: in test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell
    assert made.run("proof", live=False) == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
__ test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell[launch1] ___
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:177: in test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell
    assert made.run("proof", live=False) == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
__ test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell[launch2] ___
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:177: in test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell
    assert made.run("proof", live=False) == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
__ test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell[launch3] ___
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:177: in test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell
    assert made.run("proof", live=False) == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
________ test_a_refused_job_or_one_with_no_folder_stops_the_schedule[2] ________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:185: in test_a_refused_job_or_one_with_no_folder_stops_the_schedule
    assert made.run("calibration", live=False, parallel=1) == 2 and len(made.launched) == 1
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
________ test_a_refused_job_or_one_with_no_folder_stops_the_schedule[1] ________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:185: in test_a_refused_job_or_one_with_no_folder_stops_the_schedule
    assert made.run("calibration", live=False, parallel=1) == 2 and len(made.launched) == 1
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
__________________ test_an_interrupted_schedule_ends_its_jobs __________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:201: in test_an_interrupted_schedule_ends_its_jobs
    made.run("calibration", live=False)
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
______________________ test_a_second_schedule_is_refused _______________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:210: in test_a_second_schedule_is_refused
    made.run("proof", live=False)
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
_ test_a_run_whose_runner_and_session_are_gone_is_judged_and_not_paid_again[lock0] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:264: in test_a_run_whose_runner_and_session_are_gone_is_judged_and_not_paid_again
    assert made.run("proof", live=False) == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
_ test_a_run_whose_runner_and_session_are_gone_is_judged_and_not_paid_again[lock1] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:264: in test_a_run_whose_runner_and_session_are_gone_is_judged_and_not_paid_again
    assert made.run("proof", live=False) == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
___________________ test_a_half_written_lock_counts_as_held ____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:273: in test_a_half_written_lock_counts_as_held
    made.run("proof", live=False)
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
_______________ test_a_crashed_job_that_left_a_folder_is_judged ________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:280: in test_a_crashed_job_that_left_a_folder_is_judged
    assert made.run("proof", live=False) == 3
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
_________ test_changed_files_stop_a_scored_set_before_a_run_is_judged __________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:294: in test_changed_files_stop_a_scored_set_before_a_run_is_judged
    made.run("scored-1")
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
_______________ test_copies_of_one_broken_record_are_one_attempt _______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:314: in test_copies_of_one_broken_record_are_one_attempt
    assert made.run("proof", live=False) == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
___________ test_a_signal_while_a_job_is_started_still_ends_that_job ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:332: in test_a_signal_while_a_job_is_started_still_ends_that_job
    made.run("proof", live=False)
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
_ test_records_of_one_run_that_differ_stop_the_schedule_as_they_stop_the_scorer _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:346: in test_records_of_one_run_that_differ_stop_the_schedule_as_they_stop_the_scorer
    made.run("proof", live=False)
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
___________ test_a_job_that_does_not_fit_under_the_cap_stops_the_set ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:383: in test_a_job_that_does_not_fit_under_the_cap_stops_the_set
    assert made.run("calibration", parallel=1) == 4 and len(made.launched) == 1
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
_________________ test_a_live_set_passes_its_cap_to_every_job __________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:394: in test_a_live_set_passes_its_cap_to_every_job
    assert made.run("calibration") == 0 and set(seen) == {"150"} and len(seen) == 9
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
    return schedule.run(
E   TypeError: run() got an unexpected keyword argument 'cap'
_________ test_a_live_start_with_no_real_cap_is_refused[command0-cap0] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:403: in test_a_live_start_with_no_real_cap_is_refused
    assert run.main([*command, "--live", "--workflow-commit", "HEAD", *cap]) == 2
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:648: in main
    return schedule.run(args.set, args.live, args.parallel, RUNS, Lock, commit=commit)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:402: in <lambda>
    monkeypatch.setattr(schedule, "run", lambda *args, **more: pytest.fail("no set may start"))
                                                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: no set may start
_________ test_a_live_start_with_no_real_cap_is_refused[command0-cap1] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:403: in test_a_live_start_with_no_real_cap_is_refused
    assert run.main([*command, "--live", "--workflow-commit", "HEAD", *cap]) == 2
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:632: in main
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
run.py: error: unrecognized arguments: --cap-usd 0
_________ test_a_live_start_with_no_real_cap_is_refused[command0-cap2] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:403: in test_a_live_start_with_no_real_cap_is_refused
    assert run.main([*command, "--live", "--workflow-commit", "HEAD", *cap]) == 2
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:632: in main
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
run.py: error: unrecognized arguments: --cap-usd nan
_________ test_a_live_start_with_no_real_cap_is_refused[command0-cap3] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:403: in test_a_live_start_with_no_real_cap_is_refused
    assert run.main([*command, "--live", "--workflow-commit", "HEAD", *cap]) == 2
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:632: in main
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
run.py: error: unrecognized arguments: --cap-usd inf
_________ test_a_live_start_with_no_real_cap_is_refused[command1-cap0] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:403: in test_a_live_start_with_no_real_cap_is_refused
    assert run.main([*command, "--live", "--workflow-commit", "HEAD", *cap]) == 2
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:655: in main
    run_dir = run_job(
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:401: in <lambda>
    monkeypatch.setattr(run, "run_job", lambda *args, **more: pytest.fail("no job may start"))
                                                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: no job may start
_________ test_a_live_start_with_no_real_cap_is_refused[command1-cap1] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:403: in test_a_live_start_with_no_real_cap_is_refused
    assert run.main([*command, "--live", "--workflow-commit", "HEAD", *cap]) == 2
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:632: in main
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
run.py: error: unrecognized arguments: --cap-usd 0
_________ test_a_live_start_with_no_real_cap_is_refused[command1-cap2] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:403: in test_a_live_start_with_no_real_cap_is_refused
    assert run.main([*command, "--live", "--workflow-commit", "HEAD", *cap]) == 2
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:632: in main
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
run.py: error: unrecognized arguments: --cap-usd nan
_________ test_a_live_start_with_no_real_cap_is_refused[command1-cap3] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:403: in test_a_live_start_with_no_real_cap_is_refused
    assert run.main([*command, "--live", "--workflow-commit", "HEAD", *cap]) == 2
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:632: in main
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
run.py: error: unrecognized arguments: --cap-usd inf
_________ test_a_live_runner_that_is_told_to_stop_also_stops_its_proxy _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:205: in test_a_live_runner_that_is_told_to_stop_also_stops_its_proxy
    run.run_job(
E   TypeError: run_job() got an unexpected keyword argument 'cap_usd'
_ test_a_credential_in_a_path_a_session_chose_is_not_written_into_the_run_record _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:223: in test_a_credential_in_a_path_a_session_chose_is_not_written_into_the_run_record
    run_dir = run.run_job(
E   TypeError: run_job() got an unexpected keyword argument 'cap_usd'
_____ test_a_live_run_goes_through_one_proxy_that_stops_after_the_sessions _____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:430: in test_a_live_run_goes_through_one_proxy_that_stops_after_the_sessions
    run_dir = run.run_job(
E   TypeError: run_job() got an unexpected keyword argument 'cap_usd'
______________ test_a_live_run_without_a_gateway_address_exits_2 _______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:446: in test_a_live_run_without_a_gateway_address_exits_2
    run.run_job("J1", None, "B", 1, True, cap_usd=150, workflow_commit="HEAD", runs_dir=tmp_path / "runs", build_options=build_options)
E   TypeError: run_job() got an unexpected keyword argument 'cap_usd'
__________ test_the_money_counted_is_that_of_this_freeze_s_live_runs ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:492: in test_the_money_counted_is_that_of_this_freeze_s_live_runs
    assert run.counted(tmp_path) == 8.5 + 30
           ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'counted'
___ test_a_live_job_starts_only_when_its_limit_fits_under_the_cap[68.5-True] ___
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:512: in test_a_live_job_starts_only_when_its_limit_fits_under_the_cap
    assert start().is_dir() and ran
           ^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:506: in start
    return run.run_job(
E   TypeError: run_job() got an unexpected keyword argument 'cap_usd'
__ test_a_live_job_starts_only_when_its_limit_fits_under_the_cap[68.4-False] ___
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:515: in test_a_live_job_starts_only_when_its_limit_fits_under_the_cap
    start()
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:506: in start
    return run.run_job(
E   TypeError: run_job() got an unexpected keyword argument 'cap_usd'
__ test_a_live_job_starts_only_when_its_limit_fits_under_the_cap[None-False] ___
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:515: in test_a_live_job_starts_only_when_its_limit_fits_under_the_cap
    start()
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:506: in start
    return run.run_job(
E   TypeError: run_job() got an unexpected keyword argument 'cap_usd'
___ test_a_live_job_starts_only_when_its_limit_fits_under_the_cap[nan-False] ___
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:515: in test_a_live_job_starts_only_when_its_limit_fits_under_the_cap
    start()
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:506: in start
    return run.run_job(
E   TypeError: run_job() got an unexpected keyword argument 'cap_usd'
_______ test_a_job_that_waits_for_the_check_sees_the_one_that_passed_it ________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:528: in test_a_job_that_waits_for_the_check_sees_the_one_that_passed_it
    assert seen == ["refused"]
E   AssertionError: assert [] == ['refused']
E     
E     Right contains one more item: 'refused'
E     Use -v to get more diff
@@ raw 409-458 sha256=6c6e97da0aece89cc31ab95b9607c61396ea865c79f370d1c788e27f3764883b
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_an_unscored_set_runs_its_cells_in_order[proof-cells0]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_an_unscored_set_runs_its_cells_in_order[calibration-cells1]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_scored_set_runs_two_at_a_time_and_a_second_start_runs_nothing
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_set_that_may_not_run_is_refused_with_no_job[scored-1-False-True]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_set_that_may_not_run_is_refused_with_no_job[scored-1-True-False]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_set_that_may_not_run_is_refused_with_no_job[proof-True-True]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_set_that_may_not_run_is_refused_with_no_job[calibration-True-True]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_changed_files_stop_a_scored_set_before_the_next_cell
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_the_first_broken_record_stops_the_set_with_no_retry
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_broken_record_found_before_a_launch_stops_the_set_too
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_stand_in_record_does_not_finish_a_live_cell
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_an_ended_unjudged_run_is_judged_and_not_run_again
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell[launch0]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell[launch1]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell[launch2]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell[launch3]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_refused_job_or_one_with_no_folder_stops_the_schedule[2]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_refused_job_or_one_with_no_folder_stops_the_schedule[1]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_an_interrupted_schedule_ends_its_jobs
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_second_schedule_is_refused
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_run_whose_runner_and_session_are_gone_is_judged_and_not_paid_again[lock0]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_run_whose_runner_and_session_are_gone_is_judged_and_not_paid_again[lock1]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_half_written_lock_counts_as_held
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_crashed_job_that_left_a_folder_is_judged
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_changed_files_stop_a_scored_set_before_a_run_is_judged
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_copies_of_one_broken_record_are_one_attempt
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_signal_while_a_job_is_started_still_ends_that_job
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_records_of_one_run_that_differ_stop_the_schedule_as_they_stop_the_scorer
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_job_that_does_not_fit_under_the_cap_stops_the_set
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_live_set_passes_its_cap_to_every_job
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_live_start_with_no_real_cap_is_refused[command0-cap0]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_live_start_with_no_real_cap_is_refused[command0-cap1]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_live_start_with_no_real_cap_is_refused[command0-cap2]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_live_start_with_no_real_cap_is_refused[command0-cap3]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_live_start_with_no_real_cap_is_refused[command1-cap0]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_live_start_with_no_real_cap_is_refused[command1-cap1]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_live_start_with_no_real_cap_is_refused[command1-cap2]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_live_start_with_no_real_cap_is_refused[command1-cap3]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_live_runner_that_is_told_to_stop_also_stops_its_proxy
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_credential_in_a_path_a_session_chose_is_not_written_into_the_run_record
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_live_run_goes_through_one_proxy_that_stops_after_the_sessions
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_live_run_without_a_gateway_address_exits_2
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_the_money_counted_is_that_of_this_freeze_s_live_runs
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_live_job_starts_only_when_its_limit_fits_under_the_cap[68.5-True]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_live_job_starts_only_when_its_limit_fits_under_the_cap[68.4-False]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_live_job_starts_only_when_its_limit_fits_under_the_cap[None-False]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_live_job_starts_only_when_its_limit_fits_under_the_cap[nan-False]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_job_that_waits_for_the_check_sees_the_one_that_passed_it
48 failed, 37 passed, 1 warning in 47.76s
