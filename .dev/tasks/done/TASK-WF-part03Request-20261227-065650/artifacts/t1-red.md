argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_find_prompt.py -q -p no:cacheprovider
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=15 of=16 truncated=no
raw: .dev/evidence/TASK-WF-part03Request-20261227-065650/t1-red-20261227T071452Z-8da39798.log sha256=8da397983b12a517e29cd5cc470183caf578d29909579ca5a613a25c6fb679b5 bytes=1225 lines=16 redactions=0
@@ raw 2-16 sha256=63ee556a42bfa740632e9f3269d2d31d68f00ca7c113fe018586268e1fb335dd
==================================== ERRORS ====================================
_ ERROR collecting .dev/eval-workspaces/exp-find-then-disprove/tests/test_find_prompt.py _
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_find_prompt.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/importlib/__init__.py:126: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_find_prompt.py:6: in <module>
    from ftd import find_prompt
E   ImportError: cannot import name 'find_prompt' from 'ftd' (/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/__init__.py)
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-find-then-disprove/tests/test_find_prompt.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.38s
