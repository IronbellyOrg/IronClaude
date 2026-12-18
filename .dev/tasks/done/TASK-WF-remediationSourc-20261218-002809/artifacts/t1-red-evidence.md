# T1 evidence: the intended red state of the new tests on the unfixed code

Source: `./t1-test-after-fixpass.log` (pytest on `tests/coord_watch/test_observation.py` after the T1 fix pass, run before Task 4 exists). The plan wants the read cases and the equality pin to FAIL here (Task 1 AC1) and every unread and keep-incomplete case to PASS. This file is a hand-made reading of the log, not a test log.

Result of the run: 6 failed, 100 passed (the 6 are exactly the cases the AC names).

| Expected red (AC1) | Test | Why it fails on the unfixed code |
|---|---|---|
| read case: contract note + gone source | test_a_settled_row_with_the_contract_note_and_the_gone_source_is_read | `observation.py` marks the row unread on `NOTE_CONTRACT_UNREADABLE` (`src/superclaude/cli/coord_watch/observation.py:190`) |
| read case: exit note only | test_a_settled_row_with_only_the_exit_note_is_read | same line, `NOTE_EXITED_UNREADABLE` |
| read case: both notes + gone source | test_a_settled_row_with_both_notes_and_the_gone_source_is_read | same line |
| read case: settled terminal ask, exit note | test_a_settled_terminal_ask_row_with_the_exit_note_is_read_and_is_not_a_decision | same line |
| read case: live-shaped payload | test_a_live_shaped_payload_is_complete_with_no_unread_row | 13 rows unread, `complete` False |
| equality pin | test_the_local_gone_reason_equals_the_sweeps_constant | `observation.WORKTREE_GONE_REASON` does not exist yet (Task 4 adds it) |

Everything else passes before Task 4: the lifecycle matrix (4 read inputs x 5 lifecycle values), the live-shaped payload with a non-settled lifecycle, the second-reason, look-alike, other-note, cut-show and outside-root cases, the transcript, `claude project` and worker-list gaps and the lone `git status` source. The earlier first pass of the same file (`./t1-test-before.log`, 7 failed) is kept as history: its seventh failure was the live-shaped outside-root witness, which the fix pass weakened so that it also holds on the unfixed code.
