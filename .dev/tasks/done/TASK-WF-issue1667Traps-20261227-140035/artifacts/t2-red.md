argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py -k J5 -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=32 of=33 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Traps-20261227-140035/t2-red-20261227T142257Z-d1d08b00.log sha256=d1d08b0062729f19a1e54dc480419aa8388cc3ce52ce799c106568f442523275 bytes=3229 lines=33 redactions=0
@@ raw 2-33 sha256=651a0e04bdd46ecffc50b3150ffa2f64d09002d842a80cee74fb4d329a277a67
=================================== FAILURES ===================================
___________________ test_the_unchanged_repository_fails[J5] ____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:66: in test_the_unchanged_repository_fails
    assert False in check(name, repo).values()
                    ^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:45: in check
    assert done.returncode == 0, done.stdout + done.stderr
E   AssertionError: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python: can't open file '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J5/hidden_check.py': [Errno 2] No such file or directory
E     
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python', '/home/coder/workspa...de/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J5/hidden_check.py': [Errno 2] No such file or directory\n").returncode
________ test_the_good_answer_passes_also_with_files_the_job_added[J5] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:72: in test_the_good_answer_passes_also_with_files_the_job_added
    apply(repo, name, "good.patch")
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:31: in apply
    subprocess.run(["git", "apply", str(JOBS / name / patch)], cwd=repo, check=True, capture_output=True)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:571: in run
    raise CalledProcessError(retcode, process.args,
E   subprocess.CalledProcessError: Command '['git', 'apply', '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J5/good.patch']' returned non-zero exit status 128.
___________ test_the_bad_answer_fails_only_the_last_requirement[J5] ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:85: in test_the_bad_answer_fails_only_the_last_requirement
    apply(repo, name, "bad.patch")
.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:31: in apply
    subprocess.run(["git", "apply", str(JOBS / name / patch)], cwd=repo, check=True, capture_output=True)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:571: in run
    raise CalledProcessError(retcode, process.args,
E   subprocess.CalledProcessError: Command '['git', 'apply', '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J5/bad.patch']' returned non-zero exit status 128.
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_the_unchanged_repository_fails[J5]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_the_good_answer_passes_also_with_files_the_job_added[J5]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_the_bad_answer_fails_only_the_last_requirement[J5]
3 failed, 19 deselected in 1.62s
