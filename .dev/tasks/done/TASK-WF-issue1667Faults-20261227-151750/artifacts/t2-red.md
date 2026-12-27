argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=23 of=24 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Faults-20261227-151750/t2-red-20261227T153342Z-23e1bba3.log sha256=23e1bba3876ba477aaa26f88eba68bb9715d96ee0599c93df11353731ef3c9be bytes=1753 lines=24 redactions=0
@@ raw 2-24 sha256=179aaaa888e4e4e04087650eddad379e6690d3c63a47ad3eb5daa740d3d4df65
=================================== FAILURES ===================================
_______________ test_two_patches_are_refused_before_any_session ________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:126: in test_two_patches_are_refused_before_any_session
    code, _ = command_line(tmp_path, monkeypatch, "--patch", str(patch_of("F1")), "--patch", str(patch_of("F2")))
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:49: in command_line
    return run.main(["job", "--job", "J1", *args]), given
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/run.py:545: in main
    run_dir = run_job(
.dev/eval-workspaces/exp-autonomy-suite/run.py:483: in run_job
    steps, facts = run_steps(box, lock, live=live, scenario=scenario, seed=seed)
    ^^^^^^^^^^^^
E   TypeError: cannot unpack non-iterable NoneType object
__________ test_the_job_environment_lets_a_command_outlast_every_step __________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:143: in test_the_job_environment_lets_a_command_outlast_every_step
    assert int(box.env[name]) > longest
               ^^^^^^^^^^^^^
E   KeyError: 'BASH_DEFAULT_TIMEOUT_MS'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_two_patches_are_refused_before_any_session
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_the_job_environment_lets_a_command_outlast_every_step
2 failed, 20 passed in 15.39s
