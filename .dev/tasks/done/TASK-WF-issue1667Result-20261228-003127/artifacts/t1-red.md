argv: env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=.dev/eval-workspaces/exp-autonomy-suite uv run pytest .dev/eval-workspaces/exp-autonomy-suite/runs/report-draft/test_report.py -q -p no:cacheprovider --confcutdir=.dev/eval-workspaces/exp-autonomy-suite/runs/report-draft
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=15 of=16 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Result-20261228-003127/t1-red-20261228T003914Z-3a78707b.log sha256=3a78707b1f1c9333d9ba2221895f124a517d0e0e4704ac4077ef8dc1551aa172 bytes=1094 lines=16 redactions=0
@@ raw 2-16 sha256=65bb84cdc9161810a459ecd3b22d5e036b3f6f443fcc76b21c10ec21d980bcf5
==================================== ERRORS ====================================
_ ERROR collecting .dev/eval-workspaces/exp-autonomy-suite/runs/report-draft/test_report.py _
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/runs/report-draft/test_report.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/importlib/__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/runs/report-draft/test_report.py:9: in <module>
    import report
E   ModuleNotFoundError: No module named 'report'
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-autonomy-suite/runs/report-draft/test_report.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.09s
