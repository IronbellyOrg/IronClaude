argv: uv run pytest .dev/eval-workspaces/exp-readiness-verdict/tests/test_manifest.py -q -p no:cacheprovider
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=15 of=16 truncated=no
raw: .dev/evidence/TASK-WF-mergedRequiremen-20261227-044158/t2-red-20261227T044759Z-68fcfc7e.log sha256=68fcfc7eee7945699d057f4c3b2e99abc64ae4e481a16294267b8dc650dd621c bytes=1070 lines=16 redactions=0
@@ raw 2-16 sha256=5e06cc3afd656be39646a9fe275591a9a9ec084c9f0dac6d6a41cba7af98e497
==================================== ERRORS ====================================
_ ERROR collecting .dev/eval-workspaces/exp-readiness-verdict/tests/test_manifest.py _
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1668/.dev/eval-workspaces/exp-readiness-verdict/tests/test_manifest.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/importlib/__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-readiness-verdict/tests/test_manifest.py:3: in <module>
    import manifest
E   ModuleNotFoundError: No module named 'manifest'
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-readiness-verdict/tests/test_manifest.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.12s
