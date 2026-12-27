argv: uv run pytest .dev/eval-workspaces/exp-finding-followups/test_freeze.py -q -p no:cacheprovider
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=15 of=16 truncated=no
raw: .dev/evidence/TASK-WF-planSource0708-20261227-025559/t1-red-20261227T040618Z-b41a9e24.log sha256=b41a9e242195e0e3fa0d5572a0ecdd85aba1a6c4ca74d54ae5104758d0a52dce bytes=1037 lines=16 redactions=0
@@ raw 2-16 sha256=b148f82652d66caa4f75252f7a56e080d20a753335d2a9dd4a29fa0c7fd40c18
==================================== ERRORS ====================================
__ ERROR collecting .dev/eval-workspaces/exp-finding-followups/test_freeze.py __
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/eval-workspaces/exp-finding-followups/test_freeze.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/importlib/__init__.py:126: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:6: in <module>
    import freeze
E   ModuleNotFoundError: No module named 'freeze'
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-finding-followups/test_freeze.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.13s
