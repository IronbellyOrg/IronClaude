argv: bash /tmp/impl1969-run.sh make test
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=270 of=1202 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-064739/t4-parallel-2-20261227T080334Z-d80d8d2a.log sha256=d80d8d2a6e052535a15211661e3dd9272405bfc3939cbca9a56b4b598647d865 bytes=100030 lines=1202 redactions=0
@@ raw 3-12 sha256=633c499a9511b9ea1778ff73b89671a7f8359f1bcc7cc2423ac9a6b06431bdb2
============================= test session starts ==============================
platform linux -- Python 3.12.13, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1969
configfile: pyproject.toml
testpaths: tests
plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0, xdist-3.9.0
created: 28/28 workers
28 workers [55934 items]
@@ raw 791-1020 sha256=198ba991a88f9bf7739464f2e7cef202c5f77ea218dcb35de36db67180a31062
=================================== FAILURES ===================================
______________________ test_speed_large_commands[1MB-big] ______________________
[gw20] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
tests/hooks/test_launch_level_guard_speed.py:50: in test_speed_large_commands
    assert worst < LARGE_LIMIT_S, (
E   AssertionError: T-SPD-5 1MB-big: slowest run 3.794 s, limit 3.5 s
E   assert 3.7943559889681637 < 3.5
----------------------------- Captured stdout call -----------------------------
T-SPD-5 guard, governed FS, 1MB-big | 100 | 1077.8 ms | 2027.7 ms | every run under 3.5 s (asserted; design target 1 s, reported) | FAIL (over 1 s design target): max 3794.4 ms; exit [2]
_______________ test_speed_large_commands[backslash-lines-64KB] ________________
[gw7] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
tests/hooks/test_launch_level_guard_speed.py:50: in test_speed_large_commands
    assert worst < LARGE_LIMIT_S, (
E   AssertionError: T-SPD-5 backslash-lines-64KB: slowest run 5.018 s, limit 3.5 s
E   assert 5.017604466062039 < 3.5
----------------------------- Captured stdout call -----------------------------
T-SPD-5 guard, governed FS, backslash-lines-64KB | 100 | 1482.9 ms | 2447.6 ms | every run under 3.5 s (asserted; design target 1 s, reported) | FAIL (over 1 s design target): max 5017.6 ms; exit [0]
______________ test_speed_large_commands[heredoc-git-words-64KB] _______________
[gw1] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
tests/hooks/test_launch_level_guard_speed.py:50: in test_speed_large_commands
    assert worst < LARGE_LIMIT_S, (
E   AssertionError: T-SPD-5 heredoc-git-words-64KB: slowest run 5.507 s, limit 3.5 s
E   assert 5.507227530004457 < 3.5
----------------------------- Captured stdout call -----------------------------
T-SPD-5 guard, governed FS, heredoc-git-words-64KB | 100 | 1614.8 ms | 2575.2 ms | every run under 3.5 s (asserted; design target 1 s, reported) | FAIL (over 1 s design target): max 5507.2 ms; exit [2]
_______________ test_speed_large_commands[git-status-lines-64KB] _______________
[gw14] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
tests/hooks/test_launch_level_guard_speed.py:50: in test_speed_large_commands
    assert worst < LARGE_LIMIT_S, (
E   AssertionError: T-SPD-5 git-status-lines-64KB: slowest run 5.267 s, limit 3.5 s
E   assert 5.266509464010596 < 3.5
----------------------------- Captured stdout call -----------------------------
T-SPD-5 guard, governed FS, git-status-lines-64KB | 100 | 2046.1 ms | 4087.5 ms | every run under 3.5 s (asserted; design target 1 s, reported) | FAIL (over 1 s design target): max 5266.5 ms; exit [0]
_ test_la3_launch_failure_removes_the_record_and_prints_a_hand_command[not-json] _
[gw18] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
tests/skills/test_issue_orca_worktree.py:1651: in test_la3_launch_failure_removes_the_record_and_prints_a_hand_command
    assert list(pending_dir(fake_orca).iterdir()) == []
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1056: in iterdir
    for name in os.listdir(self):
                ^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-3901/popen-gw18/test_la3_launch_failure_remove2/home/.claude/state/launch-level/pending'
___ test_real_git_test_policy_only_refuses_exact_protected_refs[main-extra] ____
[gw21] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
tests/hooks/test_launch_job_identity.py:1449: in test_real_git_test_policy_only_refuses_exact_protected_refs
    updated = rewritten(job, hook_event(fixture.push_command(branch)))
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/hooks/test_launch_job_identity.py:689: in rewritten
    result = adapt(job, event, script)
             ^^^^^^^^^^^^^^^^^^^^^^^^^
tests/hooks/test_launch_job_identity.py:677: in adapt
    return subprocess.run(
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:550: in run
    stdout, stderr = process.communicate(input, timeout=timeout)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:1209: in communicate
    stdout, stderr = self._communicate(input, endtime, timeout)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:2116: in _communicate
    self._check_timeout(endtime, orig_timeout, stdout, stderr)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:1253: in _check_timeout
    raise TimeoutExpired(
E   subprocess.TimeoutExpired: Command '['/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1969/src/superclaude/hooks/scripts/launch-job-identity.sh']' timed out after 10 seconds
______________ test_gh_named_cases[gh-gh_writes_need_submit-2-WA] ______________
[gw5] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
tests/hooks/test_launch_level_guard.py:3209: in test_gh_named_cases
    _git_case(tmp_path, command, level, msg_id)
tests/hooks/test_launch_level_guard.py:2577: in _git_case
    result = _run(_bash(command), tmp_path)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/hooks/test_launch_level_guard.py:141: in _run
    return subprocess.run(
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:550: in run
    stdout, stderr = process.communicate(input, timeout=timeout)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:1209: in communicate
    stdout, stderr = self._communicate(input, endtime, timeout)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:2116: in _communicate
    self._check_timeout(endtime, orig_timeout, stdout, stderr)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:1253: in _check_timeout
    raise TimeoutExpired(
E   subprocess.TimeoutExpired: Command '['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1969/src/superclaude/hooks/scripts/launch-level-guard.sh']' timed out after 10 seconds
_ test_second_name_escape_rows_are_refused[orca-ide worktree create --name x-WA] _
[gw9] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
tests/hooks/test_launch_level_guard.py:5130: in test_second_name_escape_rows_are_refused
    _git_case(tmp_path, command, level, TAMPER_ESCAPE_ORACLE["ESCAPE"][level])
tests/hooks/test_launch_level_guard.py:2577: in _git_case
    result = _run(_bash(command), tmp_path)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/hooks/test_launch_level_guard.py:141: in _run
    return subprocess.run(
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:550: in run
    stdout, stderr = process.communicate(input, timeout=timeout)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:1209: in communicate
    stdout, stderr = self._communicate(input, endtime, timeout)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:2116: in _communicate
    self._check_timeout(endtime, orig_timeout, stdout, stderr)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:1253: in _check_timeout
    raise TimeoutExpired(
E   subprocess.TimeoutExpired: Command '['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1969/src/superclaude/hooks/scripts/launch-level-guard.sh']' timed out after 10 seconds
_ test_pending_drafts_preserve_transport_and_author_gates[absent-operator-clean] _
[gw14] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
tests/pr_submit/test_cosmos_poll.py:263: in test_pending_drafts_preserve_transport_and_author_gates
    result, _ = adapter(data)
                ^^^^^^^^^^^^^
tests/pr_submit/test_cosmos_poll.py:178: in run
    result = subprocess.run(
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:550: in run
    stdout, stderr = process.communicate(input, timeout=timeout)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:1209: in communicate
    stdout, stderr = self._communicate(input, endtime, timeout)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:2116: in _communicate
    self._check_timeout(endtime, orig_timeout, stdout, stderr)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:1253: in _check_timeout
    raise TimeoutExpired(
E   subprocess.TimeoutExpired: Command '['/home/coder/workspaces/worktrees/IronClaude/issue-1969/src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-augment-review.sh', '--pr', '266', '--repo', 'acme/widgets']' timed out after 30 seconds
_______ test_bootstrap_scan_empty_and_large_inventories[large_sessions] ________
[gw27] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
tests/unit/test_crash_recovery_bootstrap.py:340: in test_bootstrap_scan_empty_and_large_inventories
    result = subprocess.run(
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:550: in run
    stdout, stderr = process.communicate(input, timeout=timeout)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:1209: in communicate
    stdout, stderr = self._communicate(input, endtime, timeout)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:2116: in _communicate
    self._check_timeout(endtime, orig_timeout, stdout, stderr)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:1253: in _check_timeout
    raise TimeoutExpired(
E   subprocess.TimeoutExpired: Command '['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1969/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh', '/tmp/pytest-of-coder/pytest-3901/popen-gw27/test_bootstrap_scan_empty_and_2/project']' timed out after 30 seconds
_ test_a_kill_during_a_latest_json_rewrite_gives_unavailable_data_and_no_new_stamps _
[gw6] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
tests/engine/test_worker.py:310: in test_a_kill_during_a_latest_json_rewrite_gives_unavailable_data_and_no_new_stamps
    assert result.status == "ran" and result.modules[0]["status"] == "running"
E   AssertionError: assert ('ran' == 'ran'
E     
E       ran and 'success' == 'running'
E     
E     - running
E     + success)
__ test_a_kill_before_the_final_state_commit_is_interrupted_on_the_next_tick ___
[gw6] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
tests/engine/test_worker.py:325: in test_a_kill_before_the_final_state_commit_is_interrupted_on_the_next_tick
    assert result.status == "ran" and result.modules[0]["status"] == "running"
E   AssertionError: assert ('ran' == 'ran'
E     
E       ran and None == 'running')
__________________________ test_check_is_fast_enough ___________________________
[gw1] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
/home/coder/workspaces/worktrees/IronClaude/issue-1969/tests/evidence/test_check.py:334: in test_check_is_fast_enough
    assert staged < 2
E   assert 3.274813854834065 < 2
----------------------------- Captured stdout call -----------------------------
check --staged 200 files: 3.27s; --range 50: 3.48s
__________________ test_p_bleed_runs_at_most_3_calls_at_once ___________________
[gw22] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
tests/review/test_review_handoff_eval_stages.py:324: in test_p_bleed_runs_at_most_3_calls_at_once
    assert fake.peak == 3
E   assert 2 == 3
E    +  where 2 = <test_review_handoff_eval_stages.EvalFake object at 0x7836615a65a0>.peak
_ test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message _
[gw19] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
tests/skills/test_api_error_recovery_run.py:478: in test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message
    assert any(sim.is_api_error(e) for e in transcript()), (
E   AssertionError: no terminal error record; screen tail:
E     [Screen Reader Mode: on via flag]
E     Permission Required: Trust this folder?
E     > /tmp/pytest-of-coder/pytest-3901/popen-gw19/test_real_cli_halts_on_a_scrip0/wo
E     > rk
E     Files here can run code without asking.
E     Learn more: https://code.claude.com/docs/en/permissions
E     y. Yes, I trust this folder
E     n. No, exit
E     Enter y/n:
E     enter to confirm · esc to cancel
E   assert False
E    +  where False = any(<generator object test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message.<locals>.<genexpr> at 0x7f82479936b0>)
_________ test_name_holder_and_repo_name_direct[name-holder --resume] __________
[gw1] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
tests/unit/test_ccsession_tag.py:8076: in test_name_holder_and_repo_name_direct
    assert seconds < 2, seconds
E   AssertionError: 2.082420569844544
E   assert 2.082420569844544 < 2
______________________ test_pathcheck_raw_output_over_cap ______________________
[gw7] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
tests/hooks/test_launch_level_pre_push.py:2688: in test_pathcheck_raw_output_over_cap
    paths_unknown(r, "output too large")
tests/hooks/test_launch_level_pre_push.py:1669: in paths_unknown
    assert lines[0] == head + why + tail, lines[0]
E   AssertionError: launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git timed out); the whole push was refused. A person reviews and pushes.
E   assert 'launch-level...s and pushes.' == 'launch-level...s and pushes.'
E     
E     Skipping 64 identical leading characters in diff, use -v to show
E     - ed paths (output too large); the whole push was refused. A person reviews and pushes.
E     ?              -------------
E     + ed paths (git timed out); the whole push was refused. A person reviews and pushes.
E     ?           ++++++++++
_____________________ test_pathcheck_record_count_over_cap _____________________
[gw7] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
tests/hooks/test_launch_level_pre_push.py:2705: in test_pathcheck_record_count_over_cap
    paths_unknown(r, "output too large")
tests/hooks/test_launch_level_pre_push.py:1669: in paths_unknown
    assert lines[0] == head + why + tail, lines[0]
E   AssertionError: launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git timed out); the whole push was refused. A person reviews and pushes.
E   assert 'launch-level...s and pushes.' == 'launch-level...s and pushes.'
E     
E     Skipping 64 identical leading characters in diff, use -v to show
E     - ed paths (output too large); the whole push was refused. A person reviews and pushes.
E     ?              -------------
E     + ed paths (git timed out); the whole push was refused. A person reviews and pushes.
E     ?           ++++++++++
_______________________ test_refused_new_branch_ignored ________________________
[gw1] linux -- Python 3.12.13 /home/coder/workspaces/worktrees/IronClaude/issue-1969/.venv/bin/python
tests/hooks/test_launch_level_pre_push.py:1883: in test_refused_new_branch_ignored
    ignored(r, ".env")
tests/hooks/test_launch_level_pre_push.py:1554: in ignored
    assert r.rc == 1 and line in r.err.splitlines(), (r.rc, r.err)
E   AssertionError: (1, "launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git failed); the whole push was refused...iled to push some refs to '/tmp/pytest-of-coder/pytest-3901/popen-gw1/test_refused_new_branch_ignore0/r/remote.git'
E     ")
E   assert (1 == 1 and 'launch-level pre-push: L2-IGNORED: a governed launch session may not push .env, which the ignore rules match and which a pushed commit adds; the whole push was refused. A person reviews and pushes.' in ['launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git failed); the whole push was refused. A...failed to push some refs to '/tmp/pytest-of-coder/pytest-3901/popen-gw1/test_refused_new_branch_ignore0/r/remote.git'"])
E    +  where 1 = <tests.hooks.test_launch_level_pre_push.Result object at 0x726c254d6360>.rc
E    +  and   ['launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git failed); the whole push was refused. A...failed to push some refs to '/tmp/pytest-of-coder/pytest-3901/popen-gw1/test_refused_new_branch_ignore0/r/remote.git'"] = <built-in method splitlines of str object at 0x726c29f8bc30>()
E    +    where <built-in method splitlines of str object at 0x726c29f8bc30> = "launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git failed); the whole push was refused. A ...ailed to push some refs to '/tmp/pytest-of-coder/pytest-3901/popen-gw1/test_refused_new_branch_ignore0/r/remote.git'\n".splitlines
E    +      where "launch-level pre-push: L2-PATHS-UNKNOWN: could not list the pushed paths (git failed); the whole push was refused. A ...ailed to push some refs to '/tmp/pytest-of-coder/pytest-3901/popen-gw1/test_refused_new_branch_ignore0/r/remote.git'\n" = <tests.hooks.test_launch_level_pre_push.Result object at 0x726c254d6360>.err
@@ raw 1162-1190 sha256=9c3231874f7cf4a33ecfef62e253b81d25af0a90db5196d147e665a4be3e9181
=========================== short test summary info ============================
FAILED tests/hooks/test_launch_level_guard_speed.py::test_speed_large_commands[1MB-big]
FAILED tests/hooks/test_launch_level_guard_speed.py::test_speed_large_commands[backslash-lines-64KB]
FAILED tests/hooks/test_launch_level_guard_speed.py::test_speed_large_commands[heredoc-git-words-64KB]
FAILED tests/hooks/test_launch_level_guard_speed.py::test_speed_large_commands[git-status-lines-64KB]
FAILED tests/skills/test_issue_orca_worktree.py::test_la3_launch_failure_removes_the_record_and_prints_a_hand_command[not-json]
FAILED tests/hooks/test_launch_job_identity.py::test_real_git_test_policy_only_refuses_exact_protected_refs[main-extra]
FAILED tests/hooks/test_launch_level_guard.py::test_gh_named_cases[gh-gh_writes_need_submit-2-WA]
FAILED tests/hooks/test_launch_level_guard.py::test_second_name_escape_rows_are_refused[orca-ide worktree create --name x-WA]
FAILED tests/pr_submit/test_cosmos_poll.py::test_pending_drafts_preserve_transport_and_author_gates[absent-operator-clean]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[large_sessions]
FAILED tests/engine/test_worker.py::test_a_kill_during_a_latest_json_rewrite_gives_unavailable_data_and_no_new_stamps
FAILED tests/engine/test_worker.py::test_a_kill_before_the_final_state_commit_is_interrupted_on_the_next_tick
FAILED tests/evidence/test_check.py::test_check_is_fast_enough - assert 3.274...
FAILED tests/review/test_review_handoff_eval_stages.py::test_p_bleed_runs_at_most_3_calls_at_once
FAILED tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message
FAILED tests/unit/test_ccsession_tag.py::test_name_holder_and_repo_name_direct[name-holder --resume]
FAILED tests/hooks/test_launch_level_pre_push.py::test_pathcheck_raw_output_over_cap
FAILED tests/hooks/test_launch_level_pre_push.py::test_pathcheck_record_count_over_cap
FAILED tests/hooks/test_launch_level_pre_push.py::test_refused_new_branch_ignored
= 19 failed, 55820 passed, 86 skipped, 10 xfailed, 179 warnings in 961.81s (0:16:01) =
============================= test session starts ==============================
platform linux -- Python 3.12.13, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1969
configfile: pyproject.toml
plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0, xdist-3.9.0
collected 8 items
@@ raw 1200-1200 sha256=a3c5dbedc58147b1486f2469e1dbfd8e5a8bc8eaaf0a0024be529291083fdc3c
=================== 8 passed, 1 warning in 225.01s (0:03:45) ===================
