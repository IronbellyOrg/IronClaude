argv: uv run pytest tests/hooks/test_launch_level_pre_push.py -q -rsxX -p no:cacheprovider
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=4 of=16 truncated=no
raw: .dev/evidence/TASK-WF-part09Source-20261227-005639/t2-green-20261227T013455Z-27d4d85b.log sha256=27d4d85bdc06644a08bbec74195126605eabb204bb947994eafde50e29ecd453 bytes=1589 lines=16 redactions=0
@@ raw 13-16 sha256=60f2672c4d30290d6e47f5103fad3f42e2766f648a6226dbb1665ae17a3ea288
=========================== short test summary info ============================
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:752: T-16c second uid: needs root and setpriv to push as another uid; the group-writable record above is the stand-in
XFAIL tests/hooks/test_launch_level_pre_push.py::test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual - stated residual: a marker that exists only inside one git call is seen by no recheck point
410 passed, 1 skipped, 1 xfailed, 1 warning in 632.37s (0:10:32)
