argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py -q -p no:cacheprovider
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=15 of=16 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-043637/t1-red-20261227T044245Z-e757f4cc.log sha256=e757f4ccae102218d4652ecec210649830ae813b808cba6af2a1b9220b13d3f3 bytes=1068 lines=16 redactions=0
@@ raw 2-16 sha256=15735d0267c0c3fddc14abb1831b731220c8288155684b1abcf0c37aae4c7c9a
==================================== ERRORS ====================================
_ ERROR collecting .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py _
ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/importlib/__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py:9: in <module>
    import judge
E   ModuleNotFoundError: No module named 'judge'
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.18s
