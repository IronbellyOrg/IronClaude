argv: uv run pytest .dev/eval-workspaces/exp-proof-checks/tests/test_repro_first.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=15 of=16 truncated=no
raw: .dev/evidence/TASK-WF-reproRunner-20261228-163211/t3-test-20261228T171613Z-9c164be8.log sha256=9c164be80894e799ef1804ecfd0b870350d2b8dbba5dd20896f5b2d62458dfc0 bytes=1199 lines=16 redactions=0
@@ raw 2-16 sha256=003401b52442a32f133ef2fb93dbc20bcfd9063c695a059a4ba820848c7583aa
=================================== FAILURES ===================================
___ test_the_session_imports_its_own_folder_and_gets_no_secret_of_the_parent ___
.dev/eval-workspaces/exp-proof-checks/tests/test_repro_first.py:301: in test_the_session_imports_its_own_folder_and_gets_no_secret_of_the_parent
    assert all(f"{first['cwd']}/src/superclaude/__init__.py" in out for out in outputs), outputs
E   AssertionError: ['/tmp/proof-_2s4cb24/repo/src/superclaude/__init__.py
E     ', "F
E     =================================== FAILURES ==========...===========================
E     FAILED t_where.py::test_where - NameError: name 'at' is not defined
E     1 failed in 0.02s
E     "]
E   assert False
E    +  where False = all(<generator object test_the_session_imports_its_own_folder_and_gets_no_secret_of_the_parent.<locals>.<genexpr> at 0x7ceebf2697d0>)
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-proof-checks/tests/test_repro_first.py::test_the_session_imports_its_own_folder_and_gets_no_secret_of_the_parent
1 failed, 70 passed in 18.57s
