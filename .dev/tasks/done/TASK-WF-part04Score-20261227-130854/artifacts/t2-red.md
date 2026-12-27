argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py -q -p no:cacheprovider
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=15 of=16 truncated=no
raw: .dev/evidence/TASK-WF-part04Score-20261227-130854/t2-red-20261227T131734Z-e001eaee.log sha256=e001eaee5400cba7269303718f72a667d05f9506e5c981639db63838f738f484 bytes=1205 lines=16 redactions=0
@@ raw 2-16 sha256=bfcef892ad23825e0c04a58f93355b5743a02fd8402cebba9b40d5d9a58cba63
==================================== ERRORS ====================================
_ ERROR collecting .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py _
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/importlib/__init__.py:126: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:3: in <module>
    from ftd import passrule, result
E   ImportError: cannot import name 'result' from 'ftd' (/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/__init__.py)
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.16s
