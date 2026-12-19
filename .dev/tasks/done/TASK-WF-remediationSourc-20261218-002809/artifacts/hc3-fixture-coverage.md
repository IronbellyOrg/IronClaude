# HC3 fixture coverage: the thirteen members of the unread rule

Source: the list in Task 7 of the plan; the tests are in `tests/coord_watch/test_observation.py` and `tests/coord_watch/test_module.py`; the run that holds them all green is `./t6-test.log` (1484 passed).

Members mapped: 13 of 13, each to at least one named test that passes in the final tree. No member needed a new test.

| # | Member | Test that covers it |
|---|---|---|
| 1 | exempted note: the exit note (`NOTE_EXITED_UNREADABLE`) | test_a_settled_row_with_only_the_exit_note_is_read (tests/coord_watch/test_observation.py:327) |
| 2 | exempted note: the contract note (`NOTE_CONTRACT_UNREADABLE`) | test_a_settled_row_with_the_contract_note_and_the_gone_source_is_read (tests/coord_watch/test_observation.py:318) |
| 3 | reason `worktree removed: contract gone` | the same two tests, and test_a_live_shaped_payload_is_complete_with_no_unread_row (tests/coord_watch/test_observation.py) |
| 4 | reason `outside root` | test_a_second_reason_for_the_same_dispatch_keeps_the_row_unread[outside root] (:447), test_a_reason_other_than_the_exact_gone_text_keeps_the_row_unread[outside root] (:468), test_a_live_shaped_scan_with_one_outside_root_row_is_not_seeded (tests/coord_watch/test_module.py:433) |
| 5 | reason `absent` (no `contract <dispatch>` source at all) | test_a_settled_row_with_the_contract_note_and_no_source_stays_unread (tests/coord_watch/test_observation.py:495) |
| 6 | reason `contract not readable` | test_a_second_reason_for_the_same_dispatch_keeps_the_row_unread[contract not readable] (:447) and test_a_reason_other_than_the_exact_gone_text_keeps_the_row_unread[contract not readable] (:468) |
| 7 | reason `kept copy refused: <phrase>` | the same two tests, parameter `kept copy refused: hash mismatch` (:447, :468) |
| 8 | note that must stay unread: `NOTE_INCONSISTENT` | test_the_exit_note_exemption_never_clears_another_unread_note (:528) |
| 9 | note that must stay unread: `NOTE_ORCA_NOT_OBSERVED` | the same test (:528) |
| 10 | note that must stay unread: `NOTE_ORIGIN_*` (the case uses `NOTE_ORIGIN_UNAVAILABLE`) | the same test (:528) |
| 11 | note that must stay unread: `NOTE_TRANSCRIPT_UNREADABLE` | the same test (:528) |
| 12 | a cut worker-show | test_a_cut_worker_show_keeps_a_settled_gone_row_unread (:546) and the `cut worker-show` case of test_only_the_removed_worktree_exemption_marks_a_row_cleaned (tests/coord_watch/test_observation.py) |
| 13 | the transcript rule | test_an_unscanned_transcript_or_worker_list_source_still_makes_the_scan_incomplete[transcript /x/y.jsonl] (:564) and the existing test_one_unscanned_transcript_source_marks_every_transcript_row_unread (:223) |

Real-payload witnesses for the same rule: `./hc1-positive-witness.txt` (the reduced live payload now seeds), `./hc1-negative-outside-root.txt` (the same payload with one `outside root` source still does not), `./hc1-negative-witness-unfixed.txt` (the unfixed code did not seed).
