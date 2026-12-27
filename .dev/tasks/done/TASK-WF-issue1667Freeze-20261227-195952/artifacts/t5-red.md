argv: env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/tmp/j2-red.ZjP3qcwl/suite uv run pytest /tmp/j2-red.ZjP3qcwl/suite/tests/test_freeze.py -q -p no:cacheprovider -k lock_file
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=22 of=23 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Freeze-20261227-195952/t5-red-20261227T233940Z-4788c02d.log sha256=4788c02d8a03a46f9fa8522daa4fc6f09e80c2b80040336ec4b2423a40ef53d2 bytes=1407 lines=23 redactions=0
@@ raw 2-23 sha256=0f14b8920aa08b983c28edde81b6475bf40410dd65e771fcfcfebda02fa05ac4
=================================== FAILURES ===================================
___________________ test_verify_refuses_a_changed_lock_file ____________________

made = (PosixPath('/tmp/pytest-of-coder/pytest-5542/test_verify_refuses_a_changed_0/co'), PosixPath('/tmp/pytest-of-coder/pytest-5542/test_verify_refuses_a_changed_0/co/suite'))
capsys = <_pytest.capture.CaptureFixture object at 0x778169aaea80>

    def test_verify_refuses_a_changed_lock_file(made, capsys):
        root, _ = made
        freeze.main(["freeze", "--workflow-commit", "HEAD"])
        (root / "uv.lock").write_text("two\n")
>       assert freeze.main(["verify"]) == 2
E       AssertionError: assert 0 == 2
E        +  where 0 = <function main at 0x77816aaf9760>(['verify'])
E        +    where <function main at 0x77816aaf9760> = freeze.main

/tmp/j2-red.ZjP3qcwl/suite/tests/test_freeze.py:93: AssertionError
----------------------------- Captured stdout call -----------------------------
570743b592e03f247a112514e6e2be6ad0dae76b98497f6a8821770fb962b562
570743b592e03f247a112514e6e2be6ad0dae76b98497f6a8821770fb962b562
=========================== short test summary info ============================
FAILED ../../../../../../tmp/j2-red.ZjP3qcwl/suite/tests/test_freeze.py::test_verify_refuses_a_changed_lock_file
1 failed, 21 deselected in 1.98s
