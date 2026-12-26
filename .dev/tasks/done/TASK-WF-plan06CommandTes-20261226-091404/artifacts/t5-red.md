argv: env HOME=/tmp/tmp.h5GAHBGjZH UV_CACHE_DIR=/home/coder/.cache/uv uv run pytest tests/cli/eval/test_exit_codes.py -q -k modules_import
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=24 of=31 truncated=no
raw: .dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/t5-red-20261226T094554Z-2f0350b2.log sha256=2f0350b2bb7c95783d2c54167df851e553d309bb4f0bdc175940caca2a70e493 bytes=2026 lines=31 redactions=0
@@ raw 2-22 sha256=2806e179f669489c078f9d9f183bc7bb84cc123f05f077449dd277dbc75cc981
=================================== FAILURES ===================================
___________________ test_modules_import_without_the_program ____________________
tests/cli/eval/test_exit_codes.py:204: in test_modules_import_without_the_program
    runpy.run_path(str(Path(__file__).with_name(name)))
<frozen runpy>:291: in run_path
    ???
<frozen runpy>:98: in _run_module_code
    ???
<frozen runpy>:88: in _run_code
    ???
tests/cli/eval/test_exit_codes.py:99: in <module>
    SUPERCLAUDE_BIN = _resolve_superclaude_bin()
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/cli/eval/test_exit_codes.py:93: in _resolve_superclaude_bin
    pytest.skip(
E   Skipped: superclaude console-script not found on this environment; exit-code tests need the operator-visible CLI shim.

During handling of the above exception, another exception occurred:
tests/cli/eval/test_exit_codes.py:207: in test_modules_import_without_the_program
    pytest.fail(f"importing {name} raised a skip: {exc}")
E   Failed: importing test_exit_codes.py raised a skip: superclaude console-script not found on this environment; exit-code tests need the operator-visible CLI shim.
@@ raw 29-31 sha256=81d4095701c0e0a489e6d4a3e46f886d3c77a231394a009db5c515eece73da97
=========================== short test summary info ============================
FAILED tests/cli/eval/test_exit_codes.py::test_modules_import_without_the_program
1 failed, 11 deselected, 1 warning in 11.76s
