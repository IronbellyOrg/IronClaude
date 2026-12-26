argv: uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=132 of=135 truncated=no
raw: .dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/t7-red-20261226T130956Z-e55ed9b0.log sha256=e55ed9b0342ea947a746095b41deac59e131de9502fdb819a5c592cf10f31cc3 bytes=11205 lines=135 redactions=0
@@ raw 4-135 sha256=32b76666aca5aaa71686e8ea8549b230351aff5fa8099e74966a09951bb88bbd
=================================== FAILURES ===================================
_______________________ test_one_draft_file_per_problem ________________________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:270: in test_one_draft_file_per_problem
    made, stats, _ = wrote(out, first, second, apart)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:252: in wrote
    return (*drafts.write_drafts(groups, rows, findings, out, scan=scan), groups)
             ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'write_drafts'
________________ test_a_later_stage_row_does_not_change_a_draft ________________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:293: in test_a_later_stage_row_does_not_change_a_draft
    alone, _, _ = wrote(tmp_path / "a", base())
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:252: in wrote
    return (*drafts.write_drafts(groups, rows, findings, out, scan=scan), groups)
             ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'write_drafts'
______________ test_a_token_is_masked_in_the_file_and_in_the_row _______________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:302: in test_a_token_is_masked_in_the_file_and_in_the_row
    made, _, _ = wrote(tmp_path, note(1, "alpha bravo", problem="P", consequence="C", quote=f"key = {TOKEN}"))
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:252: in wrote
    return (*drafts.write_drafts(groups, rows, findings, out, scan=scan), groups)
             ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'write_drafts'
___________ test_a_key_header_in_the_title_does_not_swallow_the_rest ___________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:309: in test_a_key_header_in_the_title_does_not_swallow_the_rest
    made, _, _ = wrote(tmp_path, note(1, "alpha bravo", problem=f"{KEY_HEADER} was pasted", consequence="C", quote=QUOTE))
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:252: in wrote
    return (*drafts.write_drafts(groups, rows, findings, out, scan=scan), groups)
             ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'write_drafts'
_____________ test_a_token_is_masked_before_the_title_is_cut[True] _____________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:323: in test_a_token_is_masked_before_the_title_is_cut
    made, _, _ = wrote(tmp_path, found)
                 ^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:252: in wrote
    return (*drafts.write_drafts(groups, rows, findings, out, scan=scan), groups)
             ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'write_drafts'
____________ test_a_token_is_masked_before_the_title_is_cut[False] _____________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:323: in test_a_token_is_masked_before_the_title_is_cut
    made, _, _ = wrote(tmp_path, found)
                 ^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:252: in wrote
    return (*drafts.write_drafts(groups, rows, findings, out, scan=scan), groups)
             ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'write_drafts'
_ test_a_first_scan_hit_gives_a_pointer_instead_of_the_quote[src/a.py-return compute(the_value, with_care)-see src/a.py] _
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:337: in test_a_first_scan_hit_gives_a_pointer_instead_of_the_quote
    made, stats, _ = wrote(tmp_path, found, scan=scanner(hit, (0, "comment scan: ok")))
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:252: in wrote
    return (*drafts.write_drafts(groups, rows, findings, out, scan=scan), groups)
             ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'write_drafts'
_ test_a_first_scan_hit_gives_a_pointer_instead_of_the_quote[src/other.py-return compute(the_value, with_care)-see src/other.py] _
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:337: in test_a_first_scan_hit_gives_a_pointer_instead_of_the_quote
    made, stats, _ = wrote(tmp_path, found, scan=scanner(hit, (0, "comment scan: ok")))
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:252: in wrote
    return (*drafts.write_drafts(groups, rows, findings, out, scan=scan), groups)
             ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'write_drafts'
_ test_a_first_scan_hit_gives_a_pointer_instead_of_the_quote[src/a.py-src/a.py:30 alpha bravo-see finding pA/T1:1] _
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:337: in test_a_first_scan_hit_gives_a_pointer_instead_of_the_quote
    made, stats, _ = wrote(tmp_path, found, scan=scanner(hit, (0, "comment scan: ok")))
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:252: in wrote
    return (*drafts.write_drafts(groups, rows, findings, out, scan=scan), groups)
             ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'write_drafts'
___________________ test_a_second_scan_hit_blocks_the_draft ____________________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:347: in test_a_second_scan_hit_blocks_the_draft
    made, stats, _ = wrote(tmp_path, found, scan=scanner(*hits))
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:252: in wrote
    return (*drafts.write_drafts(groups, rows, findings, out, scan=scan), groups)
             ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'write_drafts'
_____________ test_a_scan_that_cannot_run_stops_everything[codes0] _____________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:362: in test_a_scan_that_cannot_run_stops_everything
    wrote(tmp_path, found, scan=scanner(*((code, "comment scan: a line") for code in codes)))
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:252: in wrote
    return (*drafts.write_drafts(groups, rows, findings, out, scan=scan), groups)
             ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'write_drafts'
_____________ test_a_scan_that_cannot_run_stops_everything[codes1] _____________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:362: in test_a_scan_that_cannot_run_stops_everything
    wrote(tmp_path, found, scan=scanner(*((code, "comment scan: a line") for code in codes)))
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:252: in wrote
    return (*drafts.write_drafts(groups, rows, findings, out, scan=scan), groups)
             ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'write_drafts'
_____________ test_a_scan_that_cannot_run_stops_everything[codes2] _____________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:362: in test_a_scan_that_cannot_run_stops_everything
    wrote(tmp_path, found, scan=scanner(*((code, "comment scan: a line") for code in codes)))
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:252: in wrote
    return (*drafts.write_drafts(groups, rows, findings, out, scan=scan), groups)
             ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'write_drafts'
__________________ test_the_real_scan_passes_a_harmless_draft __________________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:367: in test_the_real_scan_passes_a_harmless_draft
    made, stats, _ = wrote(tmp_path, note(1, "alpha bravo", problem="P", consequence="C", quote=QUOTE), scan=drafts.run_scan)
                                                                                                             ^^^^^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'run_scan'
____________ test_a_problem_without_a_put_off_source_gets_no_draft _____________
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:375: in test_a_problem_without_a_put_off_source_gets_no_draft
    made, stats, groups = wrote(tmp_path, waiting, late)
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_drafts.py:252: in wrote
    return (*drafts.write_drafts(groups, rows, findings, out, scan=scan), groups)
             ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'drafts' has no attribute 'write_drafts'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_one_draft_file_per_problem
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_a_later_stage_row_does_not_change_a_draft
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_a_token_is_masked_in_the_file_and_in_the_row
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_a_key_header_in_the_title_does_not_swallow_the_rest
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_a_token_is_masked_before_the_title_is_cut[True]
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_a_token_is_masked_before_the_title_is_cut[False]
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_a_first_scan_hit_gives_a_pointer_instead_of_the_quote[src/a.py-return compute(the_value, with_care)-see src/a.py]
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_a_first_scan_hit_gives_a_pointer_instead_of_the_quote[src/other.py-return compute(the_value, with_care)-see src/other.py]
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_a_first_scan_hit_gives_a_pointer_instead_of_the_quote[src/a.py-src/a.py:30 alpha bravo-see finding pA/T1:1]
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_a_second_scan_hit_blocks_the_draft
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_a_scan_that_cannot_run_stops_everything[codes0]
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_a_scan_that_cannot_run_stops_everything[codes1]
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_a_scan_that_cannot_run_stops_everything[codes2]
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_the_real_scan_passes_a_harmless_draft
FAILED .dev/eval-workspaces/exp-finding-followups/test_drafts.py::test_a_problem_without_a_put_off_source_gets_no_draft
15 failed, 163 passed in 12.10s
