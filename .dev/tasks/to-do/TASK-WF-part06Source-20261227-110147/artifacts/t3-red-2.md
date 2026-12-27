argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=30 of=31 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261227-110147/t3-red-2-20261227T114036Z-b77eb11c.log sha256=b77eb11cb90f10b2c60d481e591e852c359e56ca05f21c2646157bfad735f2c2 bytes=2389 lines=31 redactions=0
@@ raw 2-31 sha256=8aaa8357a3b20d4bbfc13a2a4701d9248338b60de52a6e48286858245cfd7a13
=================================== FAILURES ===================================
_ test_a_pack_with_a_name_only_the_solution_has_or_a_result_the_judge_rejects_makes_the_case_invalid _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:394: in test_a_pack_with_a_name_only_the_solution_has_or_a_result_the_judge_rejects_makes_the_case_invalid
    left = score.pack_names(tmp_path / "pack", "- do it", tmp_path / "start", tmp_path / "accepted")
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'pack_names'
_________ test_a_test_folder_below_the_top_is_not_part_of_the_solution _________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:408: in test_a_test_folder_below_the_top_is_not_part_of_the_solution
    assert score.solution_only("local_name", "- do it", tmp_path / "start", tmp_path / "accepted") == set()
E   AssertionError: assert {'local_name'} == set()
E     
E     Extra items in the left set:
E     'local_name'
E     Use -v to get more diff
____________ test_a_file_where_a_pack_folder_belongs_is_not_passed _____________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:414: in test_a_file_where_a_pack_folder_belongs_is_not_passed
    assert score.hidden_checks(pack[1], pack[0])["passed"] is False
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/score.py:173: in hidden_checks
    place(copy, rel, take(pack, rel))
.dev/eval-workspaces/exp-subtract-first/score.py:61: in place
    path.parent.mkdir(parents=True, exist_ok=True)
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/pathlib.py:1116: in mkdir
    os.mkdir(self, mode)
E   FileExistsError: [Errno 17] File exists: '/tmp/xsf-hidden-xqyv0n1x/tree/tests'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_pack_with_a_name_only_the_solution_has_or_a_result_the_judge_rejects_makes_the_case_invalid
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_test_folder_below_the_top_is_not_part_of_the_solution
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_file_where_a_pack_folder_belongs_is_not_passed
3 failed, 48 passed, 1 skipped in 5.53s
