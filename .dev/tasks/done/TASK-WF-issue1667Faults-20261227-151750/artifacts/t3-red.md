argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py -q -p no:cacheprovider
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=15 of=16 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Faults-20261227-151750/t3-red-20261227T153957Z-8f5ece8c.log sha256=8f5ece8cece5a6ca447af133028fbee0c1855da3d586e0ee5c9a54c0ad3d901b bytes=1059 lines=16 redactions=0
@@ raw 2-16 sha256=3c0a0b4857458a76b7413d2e70f41840b804823802d20688ecd02ef0261ceacf
==================================== ERRORS ====================================
_ ERROR collecting .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py _
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/importlib/__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:13: in <module>
    import baseline
E   ModuleNotFoundError: No module named 'baseline'
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.13s
