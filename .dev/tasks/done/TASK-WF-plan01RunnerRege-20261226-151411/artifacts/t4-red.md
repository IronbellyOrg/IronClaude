argv: uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py -q -p no:cacheprovider
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=15 of=16 truncated=no
raw: .dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/t4-red-20261226T153759Z-33b12b2f.log sha256=33b12b2f3f3553769f810212d7bc2c2f4722ae606cd394bb59c263cb8821166f bytes=1053 lines=16 redactions=0
@@ raw 2-16 sha256=27b4ea8f334194732e0bfde2fd1be02580a5c021cd1881fa061e8bddc7d693dc
==================================== ERRORS ====================================
_ ERROR collecting .dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py _
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/importlib/__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py:11: in <module>
    import sandbox
E   ModuleNotFoundError: No module named 'sandbox'
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.15s
