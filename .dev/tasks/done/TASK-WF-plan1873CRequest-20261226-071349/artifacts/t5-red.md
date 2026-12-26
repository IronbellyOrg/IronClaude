argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=28 of=29 truncated=no
raw: .dev/evidence/TASK-WF-plan1873CRequest-20261226-071349/t5-red-20261226T081046Z-3ef1d801.log sha256=3ef1d80183868e008fb0863983e5bb79c17b2a1348d9053fe86e0c366b994996 bytes=2324 lines=29 redactions=0
@@ raw 2-29 sha256=0be5ee7b0c444f35155830dd4361576baebba1cbdda1377ebfca1fe6e155b5e1
==================================== ERRORS ====================================
_ ERROR collecting .dev/eval-workspaces/exp-find-then-disprove/tests/test_prepare_cases_command.py _
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_prepare_cases_command.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/importlib/__init__.py:126: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_prepare_cases_command.py:12: in <module>
    from test_trim import NO_RECORDS, PLAN, TEXT
.dev/eval-workspaces/exp-find-then-disprove/tests/test_trim.py:6: in <module>
    from ftd import casecheck, trim
E   ImportError: cannot import name 'trim' from 'ftd' (/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/__init__.py)
_ ERROR collecting .dev/eval-workspaces/exp-find-then-disprove/tests/test_trim.py _
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_trim.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/importlib/__init__.py:126: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_trim.py:6: in <module>
    from ftd import casecheck, trim
E   ImportError: cannot import name 'trim' from 'ftd' (/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/__init__.py)
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-find-then-disprove/tests/test_prepare_cases_command.py
ERROR .dev/eval-workspaces/exp-find-then-disprove/tests/test_trim.py
!!!!!!!!!!!!!!!!!!! Interrupted: 2 errors during collection !!!!!!!!!!!!!!!!!!!!
2 errors in 1.14s
