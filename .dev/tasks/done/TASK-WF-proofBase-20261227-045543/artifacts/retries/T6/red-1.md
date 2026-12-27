argv: uv run pytest .dev/eval-workspaces/exp-proof-checks/tests/test_proof.py -q -p no:cacheprovider
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=15 of=16 truncated=no
raw: .dev/evidence/TASK-WF-proofBase-20261227-045543/red-1-20261227T063109Z-2ecaa668.log sha256=2ecaa6686c4bd684b0b783061b97d0659a0ea49bac15009578512c46dceaff42 bytes=1034 lines=16 redactions=0
@@ raw 2-16 sha256=4eb73a4a8b489976f42788519459aa6bf4a5aa9a5c9a444582856ed12587a865
==================================== ERRORS ====================================
__ ERROR collecting .dev/eval-workspaces/exp-proof-checks/tests/test_proof.py __
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/tests/test_proof.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/importlib/__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-proof-checks/tests/test_proof.py:4: in <module>
    import proof
E   ModuleNotFoundError: No module named 'proof'
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-proof-checks/tests/test_proof.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 1.59s
