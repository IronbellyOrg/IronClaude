argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py -q
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=15 of=16 truncated=no
raw: .dev/evidence/TASK-WF-part07Source-20261227-142155/t2-red-20261227T143216Z-7acd6c3f.log sha256=7acd6c3fd5deb66518dc0e347d1a40f64f87e0e3afacb904aa46230555d8b6bf bytes=1047 lines=16 redactions=0
@@ raw 2-16 sha256=ec9c78f957e5c50bceae9650dee498e4d26ccf1aa26d23091f009f6d165b47ab
==================================== ERRORS ====================================
_ ERROR collecting .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py _
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/importlib/__init__.py:126: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:9: in <module>
    import freeze
E   ModuleNotFoundError: No module named 'freeze'
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.96s
