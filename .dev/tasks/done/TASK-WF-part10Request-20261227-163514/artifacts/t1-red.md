argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_calls.py -q -p no:cacheprovider
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=15 of=16 truncated=no
raw: .dev/evidence/TASK-WF-part10Request-20261227-163514/t1-red-20261227T164500Z-a51b2c5b.log sha256=a51b2c5b60885ecb13c5086fd9f950fe39088f172e67b725ff11725c92eb9507 bytes=1198 lines=16 redactions=0
@@ raw 2-16 sha256=23fe4eded4c13ef20116840768a38314474293fd4787f00831ba8f6eef0dc365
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
E   ImportError: cannot import name 'calls' from 'ftd' (/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/__init__.py)
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-find-then-disprove/tests/test_calls.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.24s
