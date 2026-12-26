# Codegraph run state (implement run 1)

index_state: fresh
access: mcp
checked_at: 2026-12-26T20:01:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1674
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1674

The one readiness check of this run reported 7147 files, 0 added, 0 modified, 0 removed since the index.

Note: the seven new files of this plan live under .dev/eval-workspaces/exp-finding-followups/ and have no caller yet. The existing symbols they use (schema.make_row, issues.quote_ok, issues.shortlist, answer.data_block, answer.code_window, answer._in_pool_file, drafts.join, drafts._key, drafts.recorded_count, drafts.run_scan, drafts.serious_words, redact) are read and not changed. Q1a read those files directly with the Read tool. The one changed file, pass-rule.json, has one reader, drafts.serious_words (drafts.py:25-27); Q2b confirms it by Grep.

## Additions the coordinator authorized at plan approval (19:58 UTC 2026-12-26)

Each may only make a check stricter and changes no counted code line beyond the plan.

- H2 (Task 8): checks for the lowest, middle and highest value per package, the two-by-two table of worth_filing, and a minimum of what result.json holds.
- H3 (Task 4): the packet check also asserts a known code line and the issue title inside their data blocks.
- H4 (Tasks 5 and 7): the check of an incomplete stage 2 asserts the status incomplete and the lines over both stages; a test case for the rule that a check reply entry must be an object.
- H1 (Task 8): the limits block of result.md names that a secret_text value other than empty or no is stored as yes; no behaviour changes.

## Additions as built (the ledger has fixed line forms, so they are named here, beside it)

- H3, built in Task 4: test_readers.py, test_packets_of_ten_in_number_order (the code line 30 and the title of issue 1 inside their data blocks and not outside them).
- H4, first half, built in Task 5: test_readers.py, test_a_check_row_keeps_a_quote_only_from_the_named_file (a text entry beside the object entry is passed over; a reply whose only entry is a text gives three empty fields).
- Built in Task 5 on two minor notes of the Task 4 review (F4.2, F4.3), tests only: the blocked-draft test now blocks the first item in hash order; test_the_source_of_an_item_is_its_first_rated_source is new.
- Stricter than the plan text, Task 5: readers.check_row takes the entry whose `item` is the number of the section, not just the one object entry.
- H4, second half, built in Task 7: test_score.py, test_only_a_complete_run_can_pass (a stage 2 that is incomplete after a complete stage 1 gives the status incomplete, the lines over both stages, all met, and FAIL).
- Built in Task 7 on the minor note of the Task 6 review (F6.1) and the two minor notes of the first Task 7 review (F1.2, F1.3), tests only: test_an_issue_number_on_any_source_takes_the_item_out_of_confirmed; the recorded-group cases in test_arm_a_counts_every_answer_row_once; the one-reader case in test_controls_count_errors_per_kind_and_warn.
- H2, built in Task 8: test_score.py. Lowest, middle and highest per package: test_result_files_of_a_complete_run (two packages) and test_a_joined_draft_counts_to_the_package_of_its_first_source (three packages, the middle one). The two-by-two table of worth_filing: test_result_files_of_a_complete_run. A minimum of result.json: the helper `result`, used by every result test, asserts the two keys, the outcome and that every printed line of result.md is in the blocks of result.json; test_result_files_of_a_complete_run asserts the eight block titles.
- H1, built in Task 8: score.LIMITS holds the sentence that a `secret_text` answer of a reader other than empty or `no` is stored as `yes` (readers.py:127); test_result_files_of_a_complete_run asserts it is printed. No behaviour changed.
- Stricter than the plan text, Task 8: score._write also removes the part file when the scanner itself raises; write_result removes all three result files when any of them fails, also one left by an earlier call; two tests run the repository's own comment scan (drafts.run_scan) over a rows file and the three result files.
- Departure in one word of the plan text, Task 8, after the first review (F1.1): score.read_rows reads the bytes of the file and decodes them, where the plan says files are read with `read_text`, because `read_text` changes a carriage return in a value. The rule of one `.write_text(`, no `.write_bytes(` and no `open(` holds unchanged.
- Extra key, Task 7: the outcome holds `reason` (why a run is incomplete or stopped) beside the keys the plan names.
