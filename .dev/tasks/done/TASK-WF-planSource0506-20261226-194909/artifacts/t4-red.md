argv: uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=57 of=61 truncated=no
raw: .dev/evidence/TASK-WF-planSource0506-20261226-194909/t4-red-20261226T202725Z-380212e1.log sha256=380212e1e7f6bd041d48432fb44b83400ae27b375ed3e8e8920941a41bbad7a2 bytes=4471 lines=61 redactions=0
@@ raw 5-61 sha256=c77c05975cf321ff50b2532d5fdb17089d8681b9fcfeced6d411fdc35b3e7704
=================================== FAILURES ===================================
_____________________ test_packets_of_ten_in_number_order ______________________
.dev/eval-workspaces/exp-finding-followups/test_readers.py:231: in test_packets_of_ten_in_number_order
    items, sections, _ = sent(world, *many)
                         ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_readers.py:214: in sent
    return items, readers.sections(items, rows, findings, made, ISSUES, repo, pool), made
                  ^^^^^^^^^^^^^^^^
E   AttributeError: module 'readers' has no attribute 'sections'
_______ test_no_packet_holds_a_hidden_fact_and_the_five_kinds_look_alike _______
.dev/eval-workspaces/exp-finding-followups/test_readers.py:258: in test_no_packet_holds_a_hidden_fact_and_the_five_kinds_look_alike
    items, sections, made = sent(world, *five)
                            ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_readers.py:214: in sent
    return items, readers.sections(items, rows, findings, made, ISSUES, repo, pool), made
                  ^^^^^^^^^^^^^^^^
E   AttributeError: module 'readers' has no attribute 'sections'
______________ test_the_quote_field_of_a_draft_row_is_never_shown ______________
.dev/eval-workspaces/exp-finding-followups/test_readers.py:272: in test_the_quote_field_of_a_draft_row_is_never_shown
    _, sections, made = sent(world, clean)
                        ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_readers.py:214: in sent
    return items, readers.sections(items, rows, findings, made, ISSUES, repo, pool), made
                  ^^^^^^^^^^^^^^^^
E   AttributeError: module 'readers' has no attribute 'sections'
______________ test_a_line_break_stays_data_and_a_token_is_masked ______________
.dev/eval-workspaces/exp-finding-followups/test_readers.py:285: in test_a_line_break_stays_data_and_a_token_is_masked
    text = only(sent(world, found)[1])
                ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_readers.py:214: in sent
    return items, readers.sections(items, rows, findings, made, ISSUES, repo, pool), made
                  ^^^^^^^^^^^^^^^^
E   AttributeError: module 'readers' has no attribute 'sections'
___________ test_an_unresolved_path_and_an_instruction_in_a_finding ____________
.dev/eval-workspaces/exp-finding-followups/test_readers.py:295: in test_an_unresolved_path_and_an_instruction_in_a_finding
    _, sections, _ = sent(world, found)
                     ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_readers.py:214: in sent
    return items, readers.sections(items, rows, findings, made, ISSUES, repo, pool), made
                  ^^^^^^^^^^^^^^^^
E   AttributeError: module 'readers' has no attribute 'sections'
_____________________ test_a_blocked_draft_is_in_no_packet _____________________
.dev/eval-workspaces/exp-finding-followups/test_readers.py:309: in test_a_blocked_draft_is_in_no_packet
    items, free, _ = sent(world, *three)
                     ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_readers.py:214: in sent
    return items, readers.sections(items, rows, findings, made, ISSUES, repo, pool), made
                  ^^^^^^^^^^^^^^^^
E   AttributeError: module 'readers' has no attribute 'sections'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-finding-followups/test_readers.py::test_packets_of_ten_in_number_order
FAILED .dev/eval-workspaces/exp-finding-followups/test_readers.py::test_no_packet_holds_a_hidden_fact_and_the_five_kinds_look_alike
FAILED .dev/eval-workspaces/exp-finding-followups/test_readers.py::test_the_quote_field_of_a_draft_row_is_never_shown
FAILED .dev/eval-workspaces/exp-finding-followups/test_readers.py::test_a_line_break_stays_data_and_a_token_is_masked
FAILED .dev/eval-workspaces/exp-finding-followups/test_readers.py::test_an_unresolved_path_and_an_instruction_in_a_finding
FAILED .dev/eval-workspaces/exp-finding-followups/test_readers.py::test_a_blocked_draft_is_in_no_packet
6 failed, 249 passed in 11.08s
