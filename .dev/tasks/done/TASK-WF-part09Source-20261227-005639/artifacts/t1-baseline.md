argv: uv run pytest tests/hooks/test_launch_level_pre_push.py -q -rsxX -p no:cacheprovider
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=4 of=16 truncated=no
raw: .dev/evidence/TASK-WF-part09Source-20261227-005639/t1-baseline-20261227T011711Z-c44da662.log sha256=c44da662a49fcc05f5e465f4690dc3e7f0e8de6c21d6c8a591e2f6cde9a40af2 bytes=1589 lines=16 redactions=0
@@ raw 13-16 sha256=87b0334ba1be0d2523c2952fd89b70ab645b734b7e00902163e1ec11e4523daf
=========================== short test summary info ============================
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:752: T-16c second uid: needs root and setpriv to push as another uid; the group-writable record above is the stand-in
XFAIL tests/hooks/test_launch_level_pre_push.py::test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual - stated residual: a marker that exists only inside one git call is seen by no recheck point
409 passed, 1 skipped, 1 xfailed, 1 warning in 573.44s (0:09:33)
