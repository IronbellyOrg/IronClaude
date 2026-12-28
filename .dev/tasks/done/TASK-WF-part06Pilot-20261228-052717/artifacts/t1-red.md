argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot_cases.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=59 of=60 truncated=no
raw: .dev/evidence/TASK-WF-part06Pilot-20261228-052717/t1-red-20261228T053256Z-03866246.log sha256=038662465fe005f83e3db9bf5e69076d19290fe8f3faeac2b28845d14a159dd2 bytes=4805 lines=60 redactions=0
@@ raw 2-60 sha256=c1555c9196660272ddad7d01b60479c27553f2c14c14ac795bdd1db92aaf34cc
=================================== FAILURES ===================================
_____ test_the_pilot_set_is_one_clean_and_two_planted_cases_each_confirmed _____
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot_cases.py:23: in test_the_pilot_set_is_one_clean_and_two_planted_cases_each_confirmed
    found = pilots()
            ^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot_cases.py:18: in pilots
    records = case_list()[1]
              ^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot_cases.py:13: in case_list
    header, *records = formats.read_records(CASES / "case-list.jsonl", formats.CASE_LIST)
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:385: in read_records
    return [record for record, _ in read_records_raw(path, format)]
                                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:363: in read_records_raw
    with open(path, encoding="utf-8", newline="") as handle:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/cases/case-list.jsonl'
_____ test_no_planted_pilot_defect_is_matched_by_the_word_list_or_the_scan _____
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot_cases.py:33: in test_no_planted_pilot_defect_is_matched_by_the_word_list_or_the_scan
    for record in (r for r in pilots() if r["kind"] == "planted"):
                              ^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot_cases.py:18: in pilots
    records = case_list()[1]
              ^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot_cases.py:13: in case_list
    header, *records = formats.read_records(CASES / "case-list.jsonl", formats.CASE_LIST)
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:385: in read_records
    return [record for record, _ in read_records_raw(path, format)]
                                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:363: in read_records_raw
    with open(path, encoding="utf-8", newline="") as handle:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/cases/case-list.jsonl'
_________ test_the_draw_file_and_the_case_list_are_what_the_seed_draws _________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot_cases.py:47: in test_the_draw_file_and_the_case_list_are_what_the_seed_draws
    header, records = case_list()
                      ^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot_cases.py:13: in case_list
    header, *records = formats.read_records(CASES / "case-list.jsonl", formats.CASE_LIST)
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:385: in read_records
    return [record for record, _ in read_records_raw(path, format)]
                                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:363: in read_records_raw
    with open(path, encoding="utf-8", newline="") as handle:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/cases/case-list.jsonl'
_______________ test_no_file_of_the_review_folder_holds_a_secret _______________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot_cases.py:65: in test_no_file_of_the_review_folder_holds_a_secret
    assert files
E   assert []
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot_cases.py::test_the_pilot_set_is_one_clean_and_two_planted_cases_each_confirmed
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot_cases.py::test_no_planted_pilot_defect_is_matched_by_the_word_list_or_the_scan
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot_cases.py::test_the_draw_file_and_the_case_list_are_what_the_seed_draws
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot_cases.py::test_no_file_of_the_review_folder_holds_a_secret
4 failed in 0.97s
