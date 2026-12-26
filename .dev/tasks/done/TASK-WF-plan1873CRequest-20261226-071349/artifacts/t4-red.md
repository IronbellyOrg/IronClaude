argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=28 of=29 truncated=no
raw: .dev/evidence/TASK-WF-plan1873CRequest-20261226-071349/t4-red-20261226T075833Z-b245e12a.log sha256=b245e12ad2d9931242d82a781ad808f01ce2da04dc9254bbdcd040f57880802f bytes=2337 lines=29 redactions=0
@@ raw 2-29 sha256=476108e3adfc9221c97f1e853cf1c324e5cd9b696a209081ab2e7f2a06b6055f
==================================== ERRORS ====================================
_ ERROR collecting .dev/eval-workspaces/exp-find-then-disprove/tests/test_draw.py _
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_draw.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/importlib/__init__.py:126: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_draw.py:8: in <module>
    from ftd import casecheck, draw, formats
E   ImportError: cannot import name 'draw' from 'ftd' (/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/__init__.py)
_ ERROR collecting .dev/eval-workspaces/exp-find-then-disprove/tests/test_prepare_cases_command.py _
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_prepare_cases_command.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/importlib/__init__.py:126: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_prepare_cases_command.py:11: in <module>
    from test_draw import key, many, reject
.dev/eval-workspaces/exp-find-then-disprove/tests/test_draw.py:8: in <module>
    from ftd import casecheck, draw, formats
E   ImportError: cannot import name 'draw' from 'ftd' (/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/__init__.py)
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-find-then-disprove/tests/test_draw.py
ERROR .dev/eval-workspaces/exp-find-then-disprove/tests/test_prepare_cases_command.py
!!!!!!!!!!!!!!!!!!! Interrupted: 2 errors during collection !!!!!!!!!!!!!!!!!!!!
2 errors in 1.10s
