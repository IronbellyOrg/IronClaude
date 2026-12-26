argv: uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q -p no:cacheprovider
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=15 of=16 truncated=no
raw: .dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/t10-test-1-20261226T160155Z-c176537d.log sha256=c176537d9b1815886c54ff42ec7b52fdc8233ef4ed84d0c5cbd6b8095c3dec1b bytes=1230 lines=16 redactions=0
@@ raw 2-16 sha256=d047b0f43bf378da198d1d4befab202dc17b789b1b1db874542fdcf230c20bc9
==================================== ERRORS ====================================
_ ERROR collecting .dev/eval-workspaces/exp-cost-recording/tests/test_realcheck.py _
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/eval-workspaces/exp-cost-recording/tests/test_realcheck.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/importlib/__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_realcheck.py:8: in <module>
    from expcost import realcheck, record, sessions, survey
E   ImportError: cannot import name 'realcheck' from 'expcost' (/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/eval-workspaces/exp-cost-recording/expcost/__init__.py)
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-cost-recording/tests/test_realcheck.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.17s
