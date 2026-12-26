argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=143 of=149 truncated=no
raw: .dev/evidence/TASK-WF-plan1873CRequest-20261226-071349/t3-red-20261226T075123Z-0368275d.log sha256=0368275d866b9839ce6e5c692e7a79f723905a4b6029d7af915dc1e918b15948 bytes=11369 lines=149 redactions=0
@@ raw 7-149 sha256=bc974e1b759927586b7d3c77981b1c47d0abeef9beac2b7312c5454bb2c7dfaa
=================================== FAILURES ===================================
________ test_the_scan_takes_the_five_shapes_and_leaves_ordinary_lines _________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_case.py:239: in test_the_scan_takes_the_five_shapes_and_leaves_ordinary_lines
    assert (taken, left, short) == ([True] * 5, [False] * 4, False)
E   assert ([False, Fals...False], False) == ([True, True,...False], False)
E     
E     At index 0 diff: [False, False, False, False, False] != [True, True, True, True, True]
E     Use -v to get more diff
_ test_each_secret_shape_is_refused_in_each_place[quoted assignment in task.md] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:239: in test_each_secret_shape_is_refused_in_each_place
    assert result == (["secret"], [True], False)
E   AssertionError: assert ([], [], False) == (['secret'], [True], False)
E     
E     At index 0 diff: [] != ['secret']
E     Use -v to get more diff
_ test_each_secret_shape_is_refused_in_each_place[quoted assignment in an added line of change.diff] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:239: in test_each_secret_shape_is_refused_in_each_place
    assert result == (["secret"], [True], False)
E   AssertionError: assert ([], [], False) == (['secret'], [True], False)
E     
E     At index 0 diff: [] != ['secret']
E     Use -v to get more diff
_ test_each_secret_shape_is_refused_in_each_place[quoted assignment in the note of its record] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:239: in test_each_secret_shape_is_refused_in_each_place
    assert result == (["secret"], [True], False)
E   AssertionError: assert ([], [], False) == (['secret'], [True], False)
E     
E     At index 0 diff: [] != ['secret']
E     Use -v to get more diff
____ test_each_secret_shape_is_refused_in_each_place[json pair in task.md] _____
.dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:239: in test_each_secret_shape_is_refused_in_each_place
    assert result == (["secret"], [True], False)
E   AssertionError: assert ([], [], False) == (['secret'], [True], False)
E     
E     At index 0 diff: [] != ['secret']
E     Use -v to get more diff
_ test_each_secret_shape_is_refused_in_each_place[json pair in an added line of change.diff] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:239: in test_each_secret_shape_is_refused_in_each_place
    assert result == (["secret"], [True], False)
E   AssertionError: assert ([], [], False) == (['secret'], [True], False)
E     
E     At index 0 diff: [] != ['secret']
E     Use -v to get more diff
_ test_each_secret_shape_is_refused_in_each_place[json pair in the note of its record] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:239: in test_each_secret_shape_is_refused_in_each_place
    assert result == (["secret"], [True], False)
E   AssertionError: assert ([], [], False) == (['secret'], [True], False)
E     
E     At index 0 diff: [] != ['secret']
E     Use -v to get more diff
_ test_each_secret_shape_is_refused_in_each_place[upper-case environment name in task.md] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:239: in test_each_secret_shape_is_refused_in_each_place
    assert result == (["secret"], [True], False)
E   AssertionError: assert ([], [], False) == (['secret'], [True], False)
E     
E     At index 0 diff: [] != ['secret']
E     Use -v to get more diff
_ test_each_secret_shape_is_refused_in_each_place[upper-case environment name in an added line of change.diff] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:239: in test_each_secret_shape_is_refused_in_each_place
    assert result == (["secret"], [True], False)
E   AssertionError: assert ([], [], False) == (['secret'], [True], False)
E     
E     At index 0 diff: [] != ['secret']
E     Use -v to get more diff
_ test_each_secret_shape_is_refused_in_each_place[upper-case environment name in the note of its record] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:239: in test_each_secret_shape_is_refused_in_each_place
    assert result == (["secret"], [True], False)
E   AssertionError: assert ([], [], False) == (['secret'], [True], False)
E     
E     At index 0 diff: [] != ['secret']
E     Use -v to get more diff
_ test_each_secret_shape_is_refused_in_each_place[bare assignment in task.md] __
.dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:239: in test_each_secret_shape_is_refused_in_each_place
    assert result == (["secret"], [True], False)
E   AssertionError: assert ([], [], False) == (['secret'], [True], False)
E     
E     At index 0 diff: [] != ['secret']
E     Use -v to get more diff
_ test_each_secret_shape_is_refused_in_each_place[bare assignment in an added line of change.diff] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:239: in test_each_secret_shape_is_refused_in_each_place
    assert result == (["secret"], [True], False)
E   AssertionError: assert ([], [], False) == (['secret'], [True], False)
E     
E     At index 0 diff: [] != ['secret']
E     Use -v to get more diff
_ test_each_secret_shape_is_refused_in_each_place[bare assignment in the note of its record] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:239: in test_each_secret_shape_is_refused_in_each_place
    assert result == (["secret"], [True], False)
E   AssertionError: assert ([], [], False) == (['secret'], [True], False)
E     
E     At index 0 diff: [] != ['secret']
E     Use -v to get more diff
____ test_each_secret_shape_is_refused_in_each_place[passphrase in task.md] ____
.dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:239: in test_each_secret_shape_is_refused_in_each_place
    assert result == (["secret"], [True], False)
E   AssertionError: assert ([], [], False) == (['secret'], [True], False)
E     
E     At index 0 diff: [] != ['secret']
E     Use -v to get more diff
_ test_each_secret_shape_is_refused_in_each_place[passphrase in an added line of change.diff] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:239: in test_each_secret_shape_is_refused_in_each_place
    assert result == (["secret"], [True], False)
E   AssertionError: assert ([], [], False) == (['secret'], [True], False)
E     
E     At index 0 diff: [] != ['secret']
E     Use -v to get more diff
_ test_each_secret_shape_is_refused_in_each_place[passphrase in the note of its record] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py:239: in test_each_secret_shape_is_refused_in_each_place
    assert result == (["secret"], [True], False)
E   AssertionError: assert ([], [], False) == (['secret'], [True], False)
E     
E     At index 0 diff: [] != ['secret']
E     Use -v to get more diff
________ test_the_saved_candidate_list_is_sorted_and_holds_no_key_twice ________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py:67: in test_the_saved_candidate_list_is_sorted_and_holds_no_key_twice
    keys = [(record["package"], record["task"]) for record in formats.read_records(saved, CANDIDATE)]
                                                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:385: in read_records
    return [record for record, _ in read_records_raw(path, format)]
                                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:363: in read_records_raw
    with open(path, encoding="utf-8", newline="") as handle:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/draw/candidates.jsonl'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_case.py::test_the_scan_takes_the_five_shapes_and_leaves_ordinary_lines
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py::test_each_secret_shape_is_refused_in_each_place[quoted assignment in task.md]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py::test_each_secret_shape_is_refused_in_each_place[quoted assignment in an added line of change.diff]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py::test_each_secret_shape_is_refused_in_each_place[quoted assignment in the note of its record]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py::test_each_secret_shape_is_refused_in_each_place[json pair in task.md]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py::test_each_secret_shape_is_refused_in_each_place[json pair in an added line of change.diff]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py::test_each_secret_shape_is_refused_in_each_place[json pair in the note of its record]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py::test_each_secret_shape_is_refused_in_each_place[upper-case environment name in task.md]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py::test_each_secret_shape_is_refused_in_each_place[upper-case environment name in an added line of change.diff]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py::test_each_secret_shape_is_refused_in_each_place[upper-case environment name in the note of its record]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py::test_each_secret_shape_is_refused_in_each_place[bare assignment in task.md]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py::test_each_secret_shape_is_refused_in_each_place[bare assignment in an added line of change.diff]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py::test_each_secret_shape_is_refused_in_each_place[bare assignment in the note of its record]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py::test_each_secret_shape_is_refused_in_each_place[passphrase in task.md]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py::test_each_secret_shape_is_refused_in_each_place[passphrase in an added line of change.diff]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py::test_each_secret_shape_is_refused_in_each_place[passphrase in the note of its record]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py::test_the_saved_candidate_list_is_sorted_and_holds_no_key_twice
17 failed, 349 passed in 17.46s
