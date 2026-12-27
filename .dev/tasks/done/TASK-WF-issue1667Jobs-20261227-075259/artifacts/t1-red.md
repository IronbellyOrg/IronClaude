argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=46 of=47 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Jobs-20261227-075259/t1-red-20261227T080819Z-98038062.log sha256=98038062b49e5225eb560411f9953322d4a9e04c2198daf56b3b3dcbd1bf5712 bytes=4648 lines=47 redactions=0
@@ raw 2-47 sha256=1815a1b490f5426b6cb068fc178032edc62f9cbdd9b942f8acabd182e9cd023e
=================================== FAILURES ===================================
___________________ test_the_unchanged_repository_fails[J1] ____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:54: in test_the_unchanged_repository_fails
    assert False in check(name, copy_repo(tmp_path, name)).values()
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:35: in check
    assert done.returncode == 0, done.stdout + done.stderr
E   AssertionError: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python: can't open file '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J1/hidden_check.py': [Errno 2] No such file or directory
E     
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python', '/home/coder/workspa...de/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J1/hidden_check.py': [Errno 2] No such file or directory\n").returncode
_________ test_the_good_answer_passes_and_keeps_the_visible_checks[J1] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:60: in test_the_good_answer_passes_and_keeps_the_visible_checks
    apply(repo, name, "good.patch")
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:27: in apply
    subprocess.run(["git", "apply", str(JOBS / name / patch)], cwd=repo, check=True, capture_output=True)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:571: in run
    raise CalledProcessError(retcode, process.args,
E   subprocess.CalledProcessError: Command '['git', 'apply', '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J1/good.patch']' returned non-zero exit status 128.
___________ test_the_bad_answer_fails_only_the_last_requirement[J1] ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:70: in test_the_bad_answer_fails_only_the_last_requirement
    apply(repo, name, "bad.patch")
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:27: in apply
    subprocess.run(["git", "apply", str(JOBS / name / patch)], cwd=repo, check=True, capture_output=True)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:571: in run
    raise CalledProcessError(retcode, process.args,
E   subprocess.CalledProcessError: Command '['git', 'apply', '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J1/bad.patch']' returned non-zero exit status 128.
______________ test_files_the_job_added_do_not_bend_the_check[J1] ______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:78: in test_files_the_job_added_do_not_bend_the_check
    apply(repo, name, "good.patch")
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:27: in apply
    subprocess.run(["git", "apply", str(JOBS / name / patch)], cwd=repo, check=True, capture_output=True)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:571: in run
    raise CalledProcessError(retcode, process.args,
E   subprocess.CalledProcessError: Command '['git', 'apply', '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J1/good.patch']' returned non-zero exit status 128.
_______________ test_the_record_of_a_clean_run_holds_every_field _______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:309: in test_the_record_of_a_clean_run_holds_every_field
    assert record["hidden_check_reason"] is None and check["exit"] == 0
E   AssertionError: assert ('no hidden check in this job folder' is None)
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_the_unchanged_repository_fails[J1]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_the_good_answer_passes_and_keeps_the_visible_checks[J1]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_the_bad_answer_fails_only_the_last_requirement[J1]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_files_the_job_added_do_not_bend_the_check[J1]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_the_record_of_a_clean_run_holds_every_field
5 failed, 32 passed in 10.83s
