argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_score.py -q -p no:cacheprovider
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=26 of=27 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Score-20261227-173046/t1-red-20261227T173540Z-e21040d0.log sha256=e21040d0907618192422e64d947b9743514bd4bed82d2af41258616db62ad957 bytes=1828 lines=27 redactions=0
@@ raw 2-27 sha256=c4dfffeb67ac0db22d19f8a380ad1cd988a24f464069dcacd264cca9bfc9d90f
==================================== ERRORS ====================================
_ ERROR collecting .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py _
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/importlib/__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:6: in <module>
    import freeze
E   ModuleNotFoundError: No module named 'freeze'
_ ERROR collecting .dev/eval-workspaces/exp-autonomy-suite/tests/test_score.py _
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/tests/test_score.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/importlib/__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_score.py:7: in <module>
    import freeze
E   ModuleNotFoundError: No module named 'freeze'
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py
ERROR .dev/eval-workspaces/exp-autonomy-suite/tests/test_score.py
!!!!!!!!!!!!!!!!!!! Interrupted: 2 errors during collection !!!!!!!!!!!!!!!!!!!!
2 errors in 0.15s
