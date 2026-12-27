argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=16 of=22 truncated=no
raw: .dev/evidence/TASK-WF-part02Request-20261227-013734/t1-green-20261227T015148Z-33f9bc4a.log sha256=33f9bc4a6dc33d03c50c1293162ab70ed3ec67442ef3dfc5f10a4bdf9eeef710 bytes=1869 lines=22 redactions=0
@@ raw 7-22 sha256=a4f806f3e5649c6d17e791754a74e6ad6b01d504a9bad8221a43416d7031ec18
=================================== FAILURES ===================================
_ test_only_a_prefix_is_added_and_every_number_is_in_the_line_sets[several files] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_numbered_diff.py:77: in test_only_a_prefix_is_added_and_every_number_is_in_the_line_sets
    assert numbers == (11 if lines is DIFF else 3)
E   assert 10 == 11
__________ test_walk_yields_line_path_number_and_mark_for_every_line ___________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_numbered_diff.py:113: in test_walk_yields_line_path_number_and_mark_for_every_line
    assert list(difflines.walk("\n".join(lines))) == list(zip(lines, paths, numbers, marks))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/ftd/difflines.py:64: in walk
    raise DiffError("hunk", "a hunk does not hold the lines its header announces")
E   ftd.difflines.DiffError: a hunk does not hold the lines its header announces
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_numbered_diff.py::test_only_a_prefix_is_added_and_every_number_is_in_the_line_sets[several files]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_numbered_diff.py::test_walk_yields_line_path_number_and_mark_for_every_line
2 failed, 419 passed in 32.40s
