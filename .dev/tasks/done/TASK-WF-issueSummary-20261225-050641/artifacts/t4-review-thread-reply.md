# Reply for the review thread

Thread: https://github.com/IronbellyOrg/IronClaude/pull/1624#discussion_r5023481874

`mark_created` now writes a small note beside the creation marker that lists every folder it still has to save to disk (the marker folder and the parent of each folder it had to make), and removes the note only after all of those saves succeeded. A later call that finds the note repeats every listed save, so a folder save that failed on the first call is retried instead of being skipped because the marker file already exists. A ledger append still succeeds while only the marker's folder saves fail, and the next append retries them.

New tests in `tests/asks/test_decision_store.py`:

- `test_a_failed_folder_sync_is_retried_by_the_next_mark`
- `test_an_unreadable_note_is_kept_until_a_later_mark_syncs_every_folder`
- `test_a_junk_note_never_fails_the_append`
- `test_a_marker_folder_sync_failure_never_fails_the_append_and_the_next_append_retries`

Fix: pull request <number, filled in by the coordinator>

Owed closeout: the coordinator posts this reply on the thread above
