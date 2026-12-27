argv: uv run pytest /tmp/t4-red.7Nj9ql0N/tests -q -p no:cacheprovider
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=15 of=16 truncated=no
raw: .dev/evidence/TASK-WF-mergedRequiremen-20261227-044158/t4-red-20261227T045633Z-63d29596.log sha256=63d2959618ecb751c3391cfe35cab210ff357076fa85b89480be3f8245f3ffb5 bytes=955 lines=16 redactions=0
@@ raw 2-16 sha256=76cc8cb3a1312a5545804c9a6a1056b452ec1a9607ef53300dc3532ea66a1f87
==================================== ERRORS ====================================
_______________________ ERROR collecting test_queries.py _______________________
ImportError while importing test module '/tmp/t4-red.7Nj9ql0N/tests/test_queries.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/importlib/__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/t4-red.7Nj9ql0N/tests/test_queries.py:7: in <module>
    import collect
E   ModuleNotFoundError: No module named 'collect'
=========================== short test summary info ============================
ERROR ../../../../../../tmp/t4-red.7Nj9ql0N/tests/test_queries.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.12s
