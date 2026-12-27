argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=216 of=217 truncated=no
raw: .dev/evidence/TASK-WF-part04Score-20261227-130854/t3-red-20261227T132303Z-de750e00.log sha256=de750e0023014e368addca0c1a29140301721380685c96b5fc97d2af6522c223 bytes=17760 lines=217 redactions=0
@@ raw 2-217 sha256=90554b0fc7cbeb47693c57cc1fd66c13861e29277b3a412bd6eae82d166c892b
=================================== FAILURES ===================================
_____________ test_every_miss_and_false_block_is_listed_per_method _____________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:156: in test_every_miss_and_false_block_is_listed_per_method
    assert items(made, "Misses") == ["- A: p1, p2", "- B: p2"]
           ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:137: in items
    return section(render(made, **options), title)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:16: in section
    return text.split(f"## {title}\n", 1)[1].split("\n## ", 1)[0].strip().split("\n")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   IndexError: list index out of range
_ test_a_protected_finding_that_did_not_block_is_listed_and_the_tagged_one_again _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:164: in test_a_protected_finding_that_did_not_block_is_listed_and_the_tagged_one_again
    assert items(made, "Protected findings that did not block") == [
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:137: in items
    return section(render(made, **options), title)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:16: in section
    return text.split(f"## {title}\n", 1)[1].split("\n## ", 1)[0].strip().split("\n")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   IndexError: list index out of range
_________ test_protection_escapes_and_confirmed_dismissals_are_listed __________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:176: in test_protection_escapes_and_confirmed_dismissals_are_listed
    assert items(made, "Protection escapes") == ["- p1, repeat 2, finding F1", "- p1, repeat 3, finding F1"]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:137: in items
    return section(render(made, **options), title)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:16: in section
    return text.split(f"## {title}\n", 1)[1].split("\n## ", 1)[0].strip().split("\n")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   IndexError: list index out of range
____________ test_cannot_verify_repeats_and_failed_runs_are_listed _____________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:186: in test_cannot_verify_repeats_and_failed_runs_are_listed
    assert items(made, "Cannot-verify repeats") == ["- p1, method A, repeat 1"]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:137: in items
    return section(render(made, **options), title)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:16: in section
    return text.split(f"## {title}\n", 1)[1].split("\n## ", 1)[0].strip().split("\n")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   IndexError: list index out of range
_____ test_left_out_cases_with_an_outside_fault_in_each_method_are_listed ______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:197: in test_left_out_cases_with_an_outside_fault_in_each_method_are_listed
    assert items(made, "Left-out cases") == ["- c1: outside fault", "- p2: outside fault"]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:137: in items
    return section(render(made, **options), title)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:16: in section
    return text.split(f"## {title}\n", 1)[1].split("\n## ", 1)[0].strip().split("\n")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   IndexError: list index out of range
_____________ test_stand_ins_and_defective_clean_cases_are_listed ______________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:205: in test_stand_ins_and_defective_clean_cases_are_listed
    assert items(made, "Stand-ins") == ["- p2, method A, repeat 2, step review, ask 1, attempt 1: 10 tokens"]
           ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:137: in items
    return section(render(made, **options), title)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:16: in section
    return text.split(f"## {title}\n", 1)[1].split("\n## ", 1)[0].strip().split("\n")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   IndexError: list index out of range
__________________________ test_empty_lists_say_none ___________________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:216: in test_empty_lists_say_none
    assert items(made, title) == ["none"], title
           ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:137: in items
    return section(render(made, **options), title)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:16: in section
    return text.split(f"## {title}\n", 1)[1].split("\n## ", 1)[0].strip().split("\n")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   IndexError: list index out of range
______________ test_the_outside_fault_tokens_give_a_second_ratio _______________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:223: in test_the_outside_fault_tokens_give_a_second_ratio
    assert items(made, "Tokens of attempts lost to an outside fault") == [
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:137: in items
    return section(render(made, **options), title)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:16: in section
    return text.split(f"## {title}\n", 1)[1].split("\n## ", 1)[0].strip().split("\n")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   IndexError: list index out of range
________________ test_a_first_total_of_zero_fails_with_no_ratio ________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:239: in test_a_first_total_of_zero_fails_with_no_ratio
    assert "ratio cannot be computed" in text and text.endswith("\nFAIL\n")
E   AssertionError: assert ('ratio cannot be computed' in '# Result of study s1\n\nroot hash: h1\n\n## Runs\n\n| case | method | repeat | blocked | caught | tokens in | tokens ...es by place only\n\n| method | planted caught |\n| --- | --- |\n| A | 0 of 2 |\n| B | 0 of 2 |\n| B-today | 0 of 2 |\n')
________ test_all_markers_are_listed_and_the_own_one_takes_this_verdict ________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:245: in test_all_markers_are_listed_and_the_own_one_takes_this_verdict
    assert items(baseline(), "Markers", markers=markers) == ["- s0: no result", f"- {STUDY}: PASS"]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:137: in items
    return section(render(made, **options), title)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:16: in section
    return text.split(f"## {title}\n", 1)[1].split("\n## ", 1)[0].strip().split("\n")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   IndexError: list index out of range
__________________ test_the_limits_of_the_method_are_written ___________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:249: in test_the_limits_of_the_method_are_written
    text = "\n".join(items(three(), "Limits of the method"))
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:137: in items
    return section(render(made, **options), title)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:16: in section
    return text.split(f"## {title}\n", 1)[1].split("\n## ", 1)[0].strip().split("\n")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   IndexError: list index out of range
_____ test_every_pass_rule_line_of_all_five_computations_shows_its_numbers _____
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:255: in test_every_pass_rule_line_of_all_five_computations_shows_its_numbers
    rows = table(render(baseline()), "Pass rule", "computation", "line")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:21: in table
    lines = [line for line in section(text, title) if line.startswith("|")][2:]
                              ^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:16: in section
    return text.split(f"## {title}\n", 1)[1].split("\n## ", 1)[0].strip().split("\n")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   IndexError: list index out of range
______ test_the_pass_rule_numbers_are_printed_and_a_changed_one_is_named _______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:264: in test_the_pass_rule_numbers_are_printed_and_a_changed_one_is_named
    assert "- catch_margin: 3" in items(baseline(), "Pass rule numbers")
                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:137: in items
    return section(render(made, **options), title)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:16: in section
    return text.split(f"## {title}\n", 1)[1].split("\n## ", 1)[0].strip().split("\n")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   IndexError: list index out of range
_____ test_the_case_list_warning_and_the_warnings_only_sentence[15-False] ______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:273: in test_the_case_list_warning_and_the_warnings_only_sentence
    lines = items(made, "Warnings")
            ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:137: in items
    return section(render(made, **options), title)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:16: in section
    return text.split(f"## {title}\n", 1)[1].split("\n## ", 1)[0].strip().split("\n")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   IndexError: list index out of range
______ test_the_case_list_warning_and_the_warnings_only_sentence[14-True] ______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:273: in test_the_case_list_warning_and_the_warnings_only_sentence
    lines = items(made, "Warnings")
            ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:137: in items
    return section(render(made, **options), title)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:16: in section
    return text.split(f"## {title}\n", 1)[1].split("\n## ", 1)[0].strip().split("\n")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   IndexError: list index out of range
______________________ test_line_1a_out_of_reach_is_said _______________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:280: in test_line_1a_out_of_reach_is_said
    assert "Line 1a could not be met: CA 4 plus the catch margin 3 is more than the 4 planted" in render(
E   AssertionError: assert 'Line 1a could not be met: CA 4 plus the catch margin 3 is more than the 4 planted' in '# Result of study s1\n\nroot hash: h1\n\n## Runs\n\n| case | method | repeat | blocked | caught | tokens in | tokens ...es by place only\n\n| method | planted caught |\n| --- | --- |\n| A | 4 of 4 |\n| B | 4 of 4 |\n| B-today | 4 of 4 |\n'
E    +  where '# Result of study s1\n\nroot hash: h1\n\n## Runs\n\n| case | method | repeat | blocked | caught | tokens in | tokens ...es by place only\n\n| method | planted caught |\n| --- | --- |\n| A | 4 of 4 |\n| B | 4 of 4 |\n| B-today | 4 of 4 |\n' = render(<test_counts.Made object at 0x76ef81fb5c50>)
E    +    where <test_counts.Made object at 0x76ef81fb5c50> = baseline(a_catches=True)
______________ test_weaker_agreement_and_a_miss_of_both_are_named ______________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:289: in test_weaker_agreement_and_a_miss_of_both_are_named
    assert items(made, "Security cases") == [
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:137: in items
    return section(render(made, **options), title)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:16: in section
    return text.split(f"## {title}\n", 1)[1].split("\n## ", 1)[0].strip().split("\n")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   IndexError: list index out of range
____________ test_the_last_two_lines_are_the_reason_and_the_verdict ____________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:295: in test_the_last_two_lines_are_the_reason_and_the_verdict
    assert render(baseline()).endswith("\nReason: every line met in all five computations\nPASS\n")
E   AssertionError: assert False
E    +  where False = <built-in method endswith of str object at 0x5fd2952e8400>('\nReason: every line met in all five computations\nPASS\n')
E    +    where <built-in method endswith of str object at 0x5fd2952e8400> = '# Result of study s1\n\nroot hash: h1\n\n## Runs\n\n| case | method | repeat | blocked | caught | tokens in | tokens ...es by place only\n\n| method | planted caught |\n| --- | --- |\n| A | 0 of 4 |\n| B | 4 of 4 |\n| B-today | 4 of 4 |\n'.endswith
E    +      where '# Result of study s1\n\nroot hash: h1\n\n## Runs\n\n| case | method | repeat | blocked | caught | tokens in | tokens ...es by place only\n\n| method | planted caught |\n| --- | --- |\n| A | 0 of 4 |\n| B | 4 of 4 |\n| B-today | 4 of 4 |\n' = render(<test_counts.Made object at 0x76ef81d938d0>)
E    +        where <test_counts.Made object at 0x76ef81d938d0> = baseline()
_____ test_a_failed_check_record_gives_the_integrity_form_without_a_table ______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py:304: in test_a_failed_check_record_gives_the_integrity_form_without_a_table
    text = result.render([], [], [], failed, None, markers, STUDY, ROOT)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/ftd/result.py:25: in render
    out += _totals(counted, kept, outcome)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/ftd/result.py:96: in _totals
    numbers = outcome["computations"]["main"]["numbers"]
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'main'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py::test_every_miss_and_false_block_is_listed_per_method
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py::test_a_protected_finding_that_did_not_block_is_listed_and_the_tagged_one_again
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py::test_protection_escapes_and_confirmed_dismissals_are_listed
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py::test_cannot_verify_repeats_and_failed_runs_are_listed
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py::test_left_out_cases_with_an_outside_fault_in_each_method_are_listed
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py::test_stand_ins_and_defective_clean_cases_are_listed
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py::test_empty_lists_say_none
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py::test_the_outside_fault_tokens_give_a_second_ratio
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py::test_a_first_total_of_zero_fails_with_no_ratio
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py::test_all_markers_are_listed_and_the_own_one_takes_this_verdict
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py::test_the_limits_of_the_method_are_written
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py::test_every_pass_rule_line_of_all_five_computations_shows_its_numbers
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py::test_the_pass_rule_numbers_are_printed_and_a_changed_one_is_named
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py::test_the_case_list_warning_and_the_warnings_only_sentence[15-False]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py::test_the_case_list_warning_and_the_warnings_only_sentence[14-True]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py::test_line_1a_out_of_reach_is_said
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py::test_weaker_agreement_and_a_miss_of_both_are_named
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py::test_the_last_two_lines_are_the_reason_and_the_verdict
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_result.py::test_a_failed_check_record_gives_the_integrity_form_without_a_table
19 failed, 11 passed in 0.42s
