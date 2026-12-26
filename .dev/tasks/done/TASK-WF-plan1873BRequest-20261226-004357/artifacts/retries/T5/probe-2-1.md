e934c7a0a655b09f6b3965ce35645570738b0ef6
family: missing-red-record
defect form: a test added after the saved failing run of the task, so that no saved run shows it failing
command: grep -n -e 'def test_' -e '": (' -- .dev/eval-workspaces/exp-find-then-disprove/tests/test_check_cases_command.py
before (the same search over the file of the reviewed tree r2-1):
17:def test_small_set_passes_and_prints_the_count_of_its_cases(tmp_path):
23:def test_small_set_is_refused_as_a_full_set(tmp_path):
30:def test_full_set_passes_as_a_full_set(tmp_path):
35:def test_changed_byte_gives_one_line_that_starts_with_the_code_and_the_case(tmp_path):
70:    "no case-list.jsonl": (no_list, []),
71:    "a list with a broken line": (broken_line, []),
72:    "a list that is not valid UTF-8": (not_utf8, []),
73:    "a case-list.jsonl that is a folder": (list_is_a_folder, []),
74:    "a list line nested too deeply": (nested_too_deeply, []),
75:    "an unknown option": (lambda root: None, ["--fast"]),
80:def test_what_cannot_be_checked_exits_2_with_one_error_line(tmp_path, name):
92:def test_no_part_of_an_invalid_id_is_printed(tmp_path):
coupled sites: the row 'a list line nested too deeply' is the only test or row added after t5-red.txt was saved; the five tests that are no table rows failed in t5-red.txt; the five older rows of the table passed without the script, which finding F1.2 of review r1-1 named and the fix pass answered by asserting words only the script prints (with the script missing those rows now fail). The repair adds one saved record, ./artifacts/t5-red-nested.txt; no code and no test changes.
after:
17:def test_small_set_passes_and_prints_the_count_of_its_cases(tmp_path):
23:def test_small_set_is_refused_as_a_full_set(tmp_path):
30:def test_full_set_passes_as_a_full_set(tmp_path):
35:def test_changed_byte_gives_one_line_that_starts_with_the_code_and_the_case(tmp_path):
70:    "no case-list.jsonl": (no_list, []),
71:    "a list with a broken line": (broken_line, []),
72:    "a list that is not valid UTF-8": (not_utf8, []),
73:    "a case-list.jsonl that is a folder": (list_is_a_folder, []),
74:    "a list line nested too deeply": (nested_too_deeply, []),
75:    "an unknown option": (lambda root: None, ["--fast"]),
80:def test_what_cannot_be_checked_exits_2_with_one_error_line(tmp_path, name):
92:def test_no_part_of_an_invalid_id_is_printed(tmp_path):
