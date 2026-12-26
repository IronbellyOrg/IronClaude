argv: uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=47 of=49 truncated=no
raw: .dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/t2-red-20261226T120547Z-0f714424.log sha256=0f71442489d3126f01b4dbf03d18f9b7375fed7a96f5250c98b07d050f4b84ee bytes=3711 lines=49 redactions=0
@@ raw 3-49 sha256=45aee5bd9367ddaaa96d89b87686f4f55de0c9b1d8b81158032086b718471ff7
=================================== FAILURES ===================================
____________ test_candidates_are_the_ten_newest_that_touch_the_file ____________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:208: in test_candidates_are_the_ten_newest_that_touch_the_file
    early = [each for each, _ in answer.candidates(repo, landing, merged, "src/a.py")]
                                 ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'candidates'
________________________ test_changed_lines_of_a_commit ________________________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:228: in test_changed_lines_of_a_commit
    assert answer.changed_lines(repo, change, "a.txt") == [
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'changed_lines'
_______________ test_a_commit_of_100_changed_lines_is_cut_at_80 ________________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:242: in test_a_commit_of_100_changed_lines_is_cut_at_80
    assert list(blocks) == [landing, big]
E   AssertionError: assert [] == ['4287a969130...48d57f1cf242']
E     
E     Right contains 2 more items, first extra item: '4287a969130b911095017b554e1ce0753ad1295c'
E     Use -v to get more diff
_______ test_a_finding_never_shows_more_than_400_changed_lines[80-0-80] ________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:259: in test_a_finding_never_shows_more_than_400_changed_lines
    assert list(blocks) == [ids[0]] + ids[:0:-1]  # the landing commit first, then the newest first
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   AssertionError: assert [] == ['32862e50ac2...7d3dd74b6a4a']
E     
E     Right contains 6 more items, first extra item: '32862e50ac24ec28756d5ca513e64c50518b6cb9'
E     Use -v to get more diff
_______ test_a_finding_never_shows_more_than_400_changed_lines[70-50-20] _______
.dev/eval-workspaces/exp-finding-followups/test_answer.py:259: in test_a_finding_never_shows_more_than_400_changed_lines
    assert list(blocks) == [ids[0]] + ids[:0:-1]  # the landing commit first, then the newest first
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   AssertionError: assert [] == ['c1a4839b359...28266914de54']
E     
E     Right contains 6 more items, first extra item: 'c1a4839b3599e1b05455d35ee17b8a5aacfa5be7'
E     Use -v to get more diff
____________ test_the_fix_line_can_be_read_under_the_fixing_commit _____________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:271: in test_the_fix_line_can_be_read_under_the_fixing_commit
    assert "+    return repaired_value()" in blocks[fix]
                                             ^^^^^^^^^^^
E   KeyError: 'fe28f45f608f1546773b9d3602d8200785b9b85c'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_candidates_are_the_ten_newest_that_touch_the_file
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_changed_lines_of_a_commit
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_a_commit_of_100_changed_lines_is_cut_at_80
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_a_finding_never_shows_more_than_400_changed_lines[80-0-80]
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_a_finding_never_shows_more_than_400_changed_lines[70-50-20]
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_the_fix_line_can_be_read_under_the_fixing_commit
6 failed, 92 passed in 8.48s
