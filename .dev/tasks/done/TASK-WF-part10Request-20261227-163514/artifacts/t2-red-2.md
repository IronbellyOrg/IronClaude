argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=30 of=31 truncated=no
raw: .dev/evidence/TASK-WF-part10Request-20261227-163514/t2-green-20261227T170652Z-dcb87892.log sha256=dcb87892522f232d31e86952f0a001f1e2ea1fb6adb322e83ab49ee731919c6b bytes=2554 lines=31 redactions=0
@@ raw 2-31 sha256=e3a842b56d64b6c79d08b4cccc3535fb01c87d143a49001254e04cd0088e12cd
==================================== ERRORS ====================================
_ ERROR collecting .dev/eval-workspaces/exp-find-then-disprove/tests/test_calls.py _
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_calls.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/importlib/__init__.py:126: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_calls.py:6: in <module>
    from ftd import calls, formats
.dev/eval-workspaces/exp-find-then-disprove/ftd/calls.py:16: in <module>
    from superclaude.cli.review.decide.eval.runner_env import MAX_ATTEMPTS, RunnerError
E   ImportError: cannot import name 'MAX_ATTEMPTS' from 'superclaude.cli.review.decide.eval.runner_env' (/home/coder/workspaces/worktrees/IronClaude/issue-1671/src/superclaude/cli/review/decide/eval/runner_env.py)
_ ERROR collecting .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py _
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/importlib/__init__.py:126: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:8: in <module>
    from ftd import calls, formats
.dev/eval-workspaces/exp-find-then-disprove/ftd/calls.py:16: in <module>
    from superclaude.cli.review.decide.eval.runner_env import MAX_ATTEMPTS, RunnerError
E   ImportError: cannot import name 'MAX_ATTEMPTS' from 'superclaude.cli.review.decide.eval.runner_env' (/home/coder/workspaces/worktrees/IronClaude/issue-1671/src/superclaude/cli/review/decide/eval/runner_env.py)
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-find-then-disprove/tests/test_calls.py
ERROR .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py
!!!!!!!!!!!!!!!!!!! Interrupted: 2 errors during collection !!!!!!!!!!!!!!!!!!!!
2 errors in 1.34s
