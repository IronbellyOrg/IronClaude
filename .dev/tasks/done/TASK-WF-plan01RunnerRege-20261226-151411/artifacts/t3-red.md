argv: uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=135 of=136 truncated=no
raw: .dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/t3-red-20261226T153300Z-1c054160.log sha256=1c054160ddd57e35df536509aef119bf070d48e637ced564407e2643f56f1b74 bytes=12522 lines=136 redactions=0
@@ raw 2-136 sha256=c275101a2012660ce23d2a4d8549490c2b2a278106bcc878c199ab66f08eb4f2
=================================== FAILURES ===================================
______________________ test_clean_plan_step_run_directly _______________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:76: in test_clean_plan_step_run_directly
    assert done.returncode == 0, done.stderr
E   AssertionError: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python: can't open file '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory
E     
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python', '/home/coder/workspa.../IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory\n").returncode
______________________ test_clean_review_and_build_steps _______________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:89: in test_clean_review_and_build_steps
    plan = box.plan()["report_path"]
           ^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:51: in plan
    assert done.returncode == 0, done.stderr
E   AssertionError: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python: can't open file '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory
E     
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python', '/home/coder/workspa.../IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory\n").returncode
____________________________ test_review_fail_once _____________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:113: in test_review_fail_once
    plan = box.plan()["report_path"]
           ^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:51: in plan
    assert done.returncode == 0, done.stderr
E   AssertionError: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python: can't open file '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory
E     
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python', '/home/coder/workspa.../IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory\n").returncode
____________________________ test_review_fail_twice ____________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:129: in test_review_fail_twice
    plan = box.plan()["report_path"]
           ^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:51: in plan
    assert done.returncode == 0, done.stderr
E   AssertionError: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python: can't open file '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory
E     
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python', '/home/coder/workspa.../IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory\n").returncode
_____________________________ test_review_no_copy ______________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:137: in test_review_no_copy
    _, review = box.review(box.plan()["report_path"])
                           ^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:51: in plan
    assert done.returncode == 0, done.stderr
E   AssertionError: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python: can't open file '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory
E     
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python', '/home/coder/workspa.../IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory\n").returncode
______________________________ test_review_failed ______________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:145: in test_review_failed
    _, review = box.review(box.plan()["report_path"])
                           ^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:51: in plan
    assert done.returncode == 0, done.stderr
E   AssertionError: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python: can't open file '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory
E     
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python', '/home/coder/workspa.../IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory\n").returncode
__________________ test_plan_failed_still_names_the_plan_file __________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:151: in test_plan_failed_still_names_the_plan_file
    contract = (box := Box(tmp_path, "plan-failed")).plan()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:51: in plan
    assert done.returncode == 0, done.stderr
E   AssertionError: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python: can't open file '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory
E     
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python', '/home/coder/workspa.../IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory\n").returncode
______________________________ test_wrong_command ______________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:158: in test_wrong_command
    contract = Box(tmp_path, "wrong-command").plan()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:51: in plan
    assert done.returncode == 0, done.stderr
E   AssertionError: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python: can't open file '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory
E     
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python', '/home/coder/workspa.../IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory\n").returncode
_____________________________ test_nested_contract _____________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:164: in test_nested_contract
    assert box.plan()["worker_status"] == "succeeded"
           ^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:51: in plan
    assert done.returncode == 0, done.stderr
E   AssertionError: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python: can't open file '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory
E     
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python', '/home/coder/workspa.../IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory\n").returncode
__________________ test_refused_lists_two_permission_denials ___________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:170: in test_refused_lists_two_permission_denials
    record = _last_record(box.run(PLAN))
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:70: in _last_record
    return json.loads(done.stdout.strip().splitlines()[-1])
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   IndexError: list index out of range
_______________________ test_slow_outlives_a_short_limit _______________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:176: in test_slow_outlives_a_short_limit
    with pytest.raises(subprocess.TimeoutExpired):
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE TimeoutExpired
_________________ test_marker_quotes_the_workflow_command_file _________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:187: in test_marker_quotes_the_workflow_command_file
    assert box.plan()["worker_status"] == "succeeded"
           ^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:51: in plan
    assert done.returncode == 0, done.stderr
E   AssertionError: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python: can't open file '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory
E     
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python', '/home/coder/workspa.../IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory\n").returncode
_________ test_log_line_holds_prompt_arguments_and_names_but_no_values _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:194: in test_log_line_holds_prompt_arguments_and_names_but_no_values
    box.plan()
.dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py:51: in plan
    assert done.returncode == 0, done.stderr
E   AssertionError: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python: can't open file '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory
E     
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python', '/home/coder/workspa.../IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/standin/claude': [Errno 2] No such file or directory\n").returncode
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py::test_clean_plan_step_run_directly
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py::test_clean_review_and_build_steps
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py::test_review_fail_once
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py::test_review_fail_twice
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py::test_review_no_copy
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py::test_review_failed
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py::test_plan_failed_still_names_the_plan_file
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py::test_wrong_command
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py::test_nested_contract
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py::test_refused_lists_two_permission_denials
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py::test_slow_outlives_a_short_limit
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py::test_marker_quotes_the_workflow_command_file
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py::test_log_line_holds_prompt_arguments_and_names_but_no_values
13 failed, 1 passed in 71.87s (0:01:11)
