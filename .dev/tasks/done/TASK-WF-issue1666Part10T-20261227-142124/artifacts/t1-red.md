argv: uv run pytest .dev/eval-workspaces/exp-cost-recording/tests/test_result.py -q -p no:cacheprovider
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=15 of=16 truncated=no
raw: .dev/evidence/TASK-WF-issue1666Part10T-20261227-142124/t1-red-20261227T143043Z-167d8444.log sha256=167d8444559a17ded5eb0babc807cb32b2be20df74a12c021cdf487b9fa3c54c bytes=1208 lines=16 redactions=0
@@ raw 2-16 sha256=14eb434aca5b41f70cba1527dbeb44bfb17c4b49df38229acb0a891058d3b81d
==================================== ERRORS ====================================
_ ERROR collecting .dev/eval-workspaces/exp-cost-recording/tests/test_result.py _
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/eval-workspaces/exp-cost-recording/tests/test_result.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/importlib/__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_result.py:8: in <module>
    from expcost import eligibility, result, verdict
E   ImportError: cannot import name 'result' from 'expcost' (/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/eval-workspaces/exp-cost-recording/expcost/__init__.py)
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-cost-recording/tests/test_result.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.16s
