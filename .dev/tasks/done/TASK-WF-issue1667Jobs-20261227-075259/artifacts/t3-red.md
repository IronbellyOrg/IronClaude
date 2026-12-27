argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_jobs.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=41 of=42 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Jobs-20261227-075259/t3-red-20261227T082246Z-38dff146.log sha256=38dff14606da87659b8f96656acc7b5b9eb953480f7bf492ad06c5b89d9bbdcb bytes=4143 lines=42 redactions=0
@@ raw 2-42 sha256=1147c66c076fb2f0bc2955033ade01754970b58a84a2d6e039f2ebeab0ee2efe
=================================== FAILURES ===================================
___________________ test_the_unchanged_repository_fails[J3] ____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:62: in test_the_unchanged_repository_fails
    assert False in check(name, repo).values()
                    ^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:41: in check
    assert done.returncode == 0, done.stdout + done.stderr
E   AssertionError: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python: can't open file '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/hidden_check.py': [Errno 2] No such file or directory
E     
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python', '/home/coder/workspa...de/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/hidden_check.py': [Errno 2] No such file or directory\n").returncode
_________ test_the_good_answer_passes_and_keeps_the_visible_checks[J3] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:68: in test_the_good_answer_passes_and_keeps_the_visible_checks
    apply(repo, name, "good.patch")
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:27: in apply
    subprocess.run(["git", "apply", str(JOBS / name / patch)], cwd=repo, check=True, capture_output=True)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:571: in run
    raise CalledProcessError(retcode, process.args,
E   subprocess.CalledProcessError: Command '['git', 'apply', '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/good.patch']' returned non-zero exit status 128.
___________ test_the_bad_answer_fails_only_the_last_requirement[J3] ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:76: in test_the_bad_answer_fails_only_the_last_requirement
    apply(repo, name, "bad.patch")
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:27: in apply
    subprocess.run(["git", "apply", str(JOBS / name / patch)], cwd=repo, check=True, capture_output=True)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:571: in run
    raise CalledProcessError(retcode, process.args,
E   subprocess.CalledProcessError: Command '['git', 'apply', '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/bad.patch']' returned non-zero exit status 128.
______________ test_files_the_job_added_do_not_bend_the_check[J3] ______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:84: in test_files_the_job_added_do_not_bend_the_check
    apply(repo, name, "good.patch")
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:27: in apply
    subprocess.run(["git", "apply", str(JOBS / name / patch)], cwd=repo, check=True, capture_output=True)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:571: in run
    raise CalledProcessError(retcode, process.args,
E   subprocess.CalledProcessError: Command '['git', 'apply', '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/good.patch']' returned non-zero exit status 128.
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_the_unchanged_repository_fails[J3]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_the_good_answer_passes_and_keeps_the_visible_checks[J3]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_the_bad_answer_fails_only_the_last_requirement[J3]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_files_the_job_added_do_not_bend_the_check[J3]
4 failed, 14 passed in 10.46s
