argv: uv run pytest .dev/eval-workspaces/exp-readiness-verdict/tests/test_collect.py -q -p no:cacheprovider
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=15 of=16 truncated=no
raw: .dev/evidence/TASK-WF-mergedRequiremen-20261227-044158/t3-red-20261227T044912Z-1aeab428.log sha256=1aeab428778305d973db4cf323c5bf732cac2ae814514d40ffecb7044ca9f2b4 bytes=1064 lines=16 redactions=0
@@ raw 2-16 sha256=5207e94ad427223e9807efe77e832bc76f459d0f10225a5c21bcce6d73612174
==================================== ERRORS ====================================
_ ERROR collecting .dev/eval-workspaces/exp-readiness-verdict/tests/test_collect.py _
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1668/.dev/eval-workspaces/exp-readiness-verdict/tests/test_collect.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/importlib/__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-readiness-verdict/tests/test_collect.py:5: in <module>
    import collect
E   ModuleNotFoundError: No module named 'collect'
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-readiness-verdict/tests/test_collect.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.11s
