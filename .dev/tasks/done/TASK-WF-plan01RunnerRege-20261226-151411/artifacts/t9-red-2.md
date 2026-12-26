argv: uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py -q -p no:cacheprovider -k refused_build
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=11 of=12 truncated=no
raw: .dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/t9-red-2-20261226T172215Z-c605e7d6.log sha256=c605e7d68c8eeebe129c1d285d09baa6c49eb5951be5ba60494ee41bf9bd16e5 bytes=890 lines=12 redactions=0
@@ raw 2-12 sha256=6c5307a9f915d78404278e686bb1ef4a35ac27d9a327c2fbed9454ed7fabadd8
=================================== FAILURES ===================================
____ test_a_refused_build_exits_2_and_an_error_after_the_sessions_does_not _____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:331: in test_a_refused_build_exits_2_and_an_error_after_the_sessions_does_not
    with pytest.raises(run.sandbox.SandboxError):
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE SandboxError
----------------------------- Captured stderr call -----------------------------
refused: E-NO-SPACE: under 5 GB free
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_refused_build_exits_2_and_an_error_after_the_sessions_does_not
1 failed, 22 deselected in 1.04s
