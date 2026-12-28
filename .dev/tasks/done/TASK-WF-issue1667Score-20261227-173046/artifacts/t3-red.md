argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py -q -p no:cacheprovider
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=15 of=16 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Score-20261227-173046/t3-red-20261227T174657Z-4da057d2.log sha256=4da057d2e79530ca4f57781d4a6b5b7b4c69c97b100fc429073352b53360e64e bytes=1059 lines=16 redactions=0
@@ raw 2-16 sha256=e9d08efbd50dc68f6cb8f79f90fb5c5abde891cb7cacfe43e1934048f4204c64
==================================== ERRORS ====================================
_ ERROR collecting .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py _
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/importlib/__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:11: in <module>
    import schedule
E   ModuleNotFoundError: No module named 'schedule'
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 1.17s
