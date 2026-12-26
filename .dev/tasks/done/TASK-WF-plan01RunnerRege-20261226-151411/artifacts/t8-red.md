argv: uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=146 of=147 truncated=no
raw: .dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/t8-red-20261226T170516Z-ff530aee.log sha256=ff530aee0750ee8ca51fd331428fca715715e9fecb611b258fa2edfc447db0d5 bytes=11542 lines=147 redactions=0
@@ raw 2-147 sha256=5836c3ecc73264fd48a6dc39f3fff5d9795be096476309821c445fb7731d09c3
=================================== FAILURES ===================================
_______ test_a_session_over_its_time_limit_is_ended_with_its_whole_group _______
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:99: in test_a_session_over_its_time_limit_is_ended_with_its_whole_group
    groups = session_groups(monkeypatch)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:57: in session_groups
    seen, real = [], run.Lock.session
                     ^^^^^^^^
E   AttributeError: module 'run' has no attribute 'Lock'
________ test_a_job_limit_smaller_than_the_steps_shortens_the_last_step ________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:116: in test_a_job_limit_smaller_than_the_steps_shortens_the_last_step
    monkeypatch.setattr(run, "JOB_LIMITS", (20, 30))
E   AttributeError: <module 'run' from '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/run.py'> has no attribute 'JOB_LIMITS'
___________ test_a_job_limit_that_is_used_up_starts_no_further_step ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:123: in test_a_job_limit_that_is_used_up_starts_no_further_step
    monkeypatch.setattr(run, "JOB_LIMITS", (0, 30))
E   AttributeError: <module 'run' from '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/run.py'> has no attribute 'JOB_LIMITS'
______ test_a_second_launch_of_a_held_cell_exits_2_and_starts_no_session _______
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:132: in test_a_second_launch_of_a_held_cell_exits_2_and_starts_no_session
    code, given = command_line(tmp_path, monkeypatch, "--workflow-commit", "HEAD")
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:47: in command_line
    return run.main(["job", "--job", "J1", *args]), given
           ^^^^^^^^
E   AttributeError: module 'run' has no attribute 'main'
___________ test_a_lock_whose_runner_and_group_are_gone_is_replaced ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:142: in test_a_lock_whose_runner_and_group_are_gone_is_replaced
    assert record["stale_lock_replaced"] is True and len(record["steps"]) == 3 and not lock.exists()
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'stale_lock_replaced'
__ test_a_lock_whose_session_group_lives_refuses_the_launch_and_kills_nothing __
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:149: in test_a_lock_whose_session_group_lives_refuses_the_launch_and_kills_nothing
    with pytest.raises(run.Refused):
                       ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'Refused'
______________ test_a_lock_that_cannot_be_read_refuses_the_launch ______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:161: in test_a_lock_that_cannot_be_read_refuses_the_launch
    with pytest.raises(run.Refused):
                       ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'Refused'
___________ test_an_error_inside_a_step_leaves_no_group_and_no_lock ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:171: in test_an_error_inside_a_step_leaves_no_group_and_no_lock
    groups = session_groups(monkeypatch)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:57: in session_groups
    seen, real = [], run.Lock.session
                     ^^^^^^^^
E   AttributeError: module 'run' has no attribute 'Lock'
_______________ test_the_record_of_a_clean_run_holds_every_field _______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:180: in test_the_record_of_a_clean_run_holds_every_field
    assert FIELDS <= set(record)
E   AssertionError: assert {'arm', 'atte..., 'live', ...} <= {'arm', 'faul...'run_id', ...}
E     
E     Extra items in the left set:
E     'parallel'
E     'permission_refusals'
E     'attempt'
E     'hidden_check'
E     'manifest_sha256'...
E     
E     ...Full output truncated, use '-vv' to show
________ test_refused_permissions_are_counted_for_the_step_and_the_job _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:203: in test_refused_permissions_are_counted_for_the_step_and_the_job
    assert record["steps"][0]["permission_refusals"] == 2 and record["permission_refusals"] >= 2
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'permission_refusals'
_______ test_a_stream_without_a_result_record_gives_null_and_never_zero ________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:214: in test_a_stream_without_a_result_record_gives_null_and_never_zero
    assert (step["usd"], step["turns"], step["permission_refusals"]) == (None, None, None)
            ^^^^^^^^^^^
E   KeyError: 'usd'
__________ test_a_cost_that_only_some_steps_report_is_marked_partial ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:221: in test_a_cost_that_only_some_steps_report_is_marked_partial
    assert run.read_result(stream) == {"usd": None, "turns": 3, "permission_refusals": None}
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'read_result'
_______ test_without_live_only_the_fake_claude_runs_and_no_proxy_starts ________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:239: in test_without_live_only_the_fake_claude_runs_and_no_proxy_starts
    monkeypatch.setattr(run.proxy, "start", lambda *args, **more: started.append(args))
                        ^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'proxy'
__ test_the_default_workflow_commit_is_what_git_says_about_origin_integration __
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:255: in test_the_default_workflow_commit_is_what_git_says_about_origin_integration
    monkeypatch.setattr(run.subprocess, "run", fake_run)
                        ^^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'subprocess'
___________ test_seed_defect_adds_two_criteria_that_cannot_both_hold ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:261: in test_seed_defect_adds_two_criteria_that_cannot_both_hold
    run_dir, record = job(tmp_path, seed=True)
                      ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:29: in job
    run_dir = run.run_job(
E   TypeError: run_job() got an unexpected keyword argument 'seed'
_____ test_the_hidden_check_of_a_job_runs_on_a_copy_of_the_working_folder ______
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:272: in test_the_hidden_check_of_a_job_runs_on_a_copy_of_the_working_folder
    shutil.copytree(run.JOBS / "J1", jobs / "J1")
                    ^^^^^^^^
E   AttributeError: module 'run' has no attribute 'JOBS'
_____ test_a_live_run_goes_through_one_proxy_that_stops_after_the_sessions _____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:295: in test_a_live_run_goes_through_one_proxy_that_stops_after_the_sessions
    monkeypatch.setattr(run.proxy, "start", start)
                        ^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'proxy'
______________ test_a_live_run_without_a_gateway_address_exits_2 _______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:313: in test_a_live_run_without_a_gateway_address_exits_2
    with pytest.raises(run.Refused, match="gateway address"):
                       ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'Refused'
________ test_a_name_that_is_no_job_or_no_plain_word_is_refused[args0] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:322: in test_a_name_that_is_no_job_or_no_plain_word_is_refused
    run.main(["job", *args, "--workflow-commit", "HEAD"])
    ^^^^^^^^
E   AttributeError: module 'run' has no attribute 'main'
________ test_a_name_that_is_no_job_or_no_plain_word_is_refused[args1] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:322: in test_a_name_that_is_no_job_or_no_plain_word_is_refused
    run.main(["job", *args, "--workflow-commit", "HEAD"])
    ^^^^^^^^
E   AttributeError: module 'run' has no attribute 'main'
________ test_a_name_that_is_no_job_or_no_plain_word_is_refused[args2] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:322: in test_a_name_that_is_no_job_or_no_plain_word_is_refused
    run.main(["job", *args, "--workflow-commit", "HEAD"])
    ^^^^^^^^
E   AttributeError: module 'run' has no attribute 'main'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_session_over_its_time_limit_is_ended_with_its_whole_group
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_job_limit_smaller_than_the_steps_shortens_the_last_step
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_job_limit_that_is_used_up_starts_no_further_step
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_second_launch_of_a_held_cell_exits_2_and_starts_no_session
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_lock_whose_runner_and_group_are_gone_is_replaced
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_lock_whose_session_group_lives_refuses_the_launch_and_kills_nothing
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_lock_that_cannot_be_read_refuses_the_launch
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_an_error_inside_a_step_leaves_no_group_and_no_lock
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_the_record_of_a_clean_run_holds_every_field
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_refused_permissions_are_counted_for_the_step_and_the_job
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_stream_without_a_result_record_gives_null_and_never_zero
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_cost_that_only_some_steps_report_is_marked_partial
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_without_live_only_the_fake_claude_runs_and_no_proxy_starts
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_the_default_workflow_commit_is_what_git_says_about_origin_integration
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_seed_defect_adds_two_criteria_that_cannot_both_hold
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_the_hidden_check_of_a_job_runs_on_a_copy_of_the_working_folder
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_live_run_goes_through_one_proxy_that_stops_after_the_sessions
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_live_run_without_a_gateway_address_exits_2
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_name_that_is_no_job_or_no_plain_word_is_refused[args0]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_name_that_is_no_job_or_no_plain_word_is_refused[args1]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_name_that_is_no_job_or_no_plain_word_is_refused[args2]
21 failed, 1 passed in 1.91s
