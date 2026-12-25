---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261225-050641
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Retry a failed folder sync of the ledger creation marker (issue 1641)

Source: ./source.md
Goal: When a folder sync fails after the creation marker of a Coordinator ledger became visible, the next call of the marker writer repeats every folder sync the first call owed, and a ledger append still succeeds while only the marker syncs fail.

## Constraints

- Only two delivery files change: `src/superclaude/cli/asks/decision_store.py` and `tests/asks/test_decision_store.py`. No other file under `src/superclaude/cli/asks/` is edited: issue 1685 (pull request 1761, open), issue 1758 and issue 1646 change that folder at the same time. None of the three was merged into `origin/integration` (commit 46dd933c7) when this plan was made on 2026-12-25.
- The shared atomic writer `write_atomic` in `src/superclaude/cli/engine/state.py` is not changed.
- The marker file keeps its path, its three keys (`v`, `ledger`, `created_at`) and its bytes: a call on an existing marker never rewrites it.
- The body of `_append_locked` is not changed: marker errors stay suppressed there, and the sync of the ledger's own file and folder still raises.
- A call of `mark_created` on a marker whose syncs all succeeded does no folder sync and writes nothing (no added cost on every append).
- The fault is confirmed by reading the code only; no crash experiment is part of this plan.
- `.dev/tasks/` is always staged.

## Phase 1: Reproduce the fault

## Task 1: Add a failing test for the retry of a failed folder sync

Covers: REQ-1641001

In `tests/asks/test_decision_store.py`, after `test_a_marker_in_an_existing_state_home_syncs_only_what_it_made`, add the test `test_a_failed_folder_sync_is_retried_by_the_next_mark`. It uses a state home that does not exist yet (`tmp_path / "own-home"`), replaces `ds._fsync_dir` with a stand-in that raises `OSError` on its first call and records the folder on every later call, and calls `mark_created(ledger, home)` three times. Change no source file in this task.

Acceptance criteria:
- The first call raises `OSError` and `was_created(ledger, home)` is true afterwards (the marker is visible although its folders were not synced).
- The second call returns and the recorded folders equal `[marker.parent, marker.parent.parent, home, tmp_path]`: the marker folder and the parent of every folder the first call made, not only the marker folder. The marker bytes are the same before and after the second call.
- The third call records no further folder.
- Run on the unchanged `mark_created` in `src/superclaude/cli/asks/decision_store.py`, the test fails at the second-call assertion (first folder sync fails, the next call does no sync); the failing output of `uv run pytest tests/asks/test_decision_store.py -k failed_folder_sync -q` is saved as `./artifacts/t1-red.log`.

## Phase 2: Repair the marker writer

## Task 2: Make mark_created keep and retry the folder syncs it owes

Depends on: Task 1

Covers: REQ-1641001

Change `mark_created` in `src/superclaude/cli/asks/decision_store.py` (lines 300-321) and nothing else in the source tree. The first call's list of folders to sync is kept in a small note file beside the marker, `created_marker(ledger, state_home).with_suffix(".unsynced")`, a JSON object `{"folders": [<path>, ...]}` written with `write_atomic` under `private_umask()` before the marker is written. The order becomes: return at once when the marker exists and no note exists; otherwise take the folder list from the note (F1), or compute it as today when there is no note (the marker folder plus the parent of every folder about to be made); write the note when none exists; write the marker only when it is absent; call `_fsync_dir` on every listed folder; remove the note last. A note that does not parse, or does not hold a non-empty list of strings each naming the marker folder or an ancestor of it, is bad content: the call then syncs the marker folder and every ancestor of it (F4). An `OSError` from reading an existing note, other than a missing file, is raised after the marker is written when it is absent, and the note stays for the next call (F1). Update the docstring of `mark_created` to say that a call repeats folder syncs an earlier call owed, and add one `shortcut:` comment that names the known limit: when writing the note itself fails after `write_atomic` made the folders, the list of made folders is lost and the next call syncs only the marker folder.

Dependents that must keep working, unchanged: `_append_locked` in the same file (call at line 346, under `contextlib.suppress(OSError)`), `_create_ledger` in `src/superclaude/cli/asks/decision_commands.py` (call at line 1309, where an `OSError` becomes the stop `io_error`), and `was_created` (reads only the marker path, never the note).

Acceptance criteria:
- `test_a_failed_folder_sync_is_retried_by_the_next_mark` from Task 1 passes: the next call does the missing syncs for the marker folder and every parent folder the first call had to make.
- After a call whose syncs all succeed, no `.unsynced` file is left in the marker folder, and the test of Task 1 asserts that after its second call.
- A new test after the one of Task 1, `test_an_unreadable_note_is_kept_until_a_later_mark_syncs_every_folder`, passes: after a first call whose folder sync fails, a call whose note read raises `OSError` raises it and leaves the note in place, and a later call syncs every owed folder and removes the note (F1).
- A new test after that one, `test_a_junk_note_never_fails_the_append`, passes: with junk bytes in the note file, an append to a new Coordinator ledger has status `appended` (F2).
- The existing marker tests in `tests/asks/test_decision_store.py` pass without an edit to their assertions: `test_a_marker_syncs_its_folder_and_the_folders_above_it_after_the_rename` (sync order after the rename, and no sync on a second call after a clean first call), `test_a_marker_in_an_existing_state_home_syncs_only_what_it_made`, `test_a_marker_is_private_and_a_second_mark_leaves_it_unchanged`, `test_a_marker_that_cannot_be_written_never_fails_the_append` and `test_every_writer_marks_a_coordinator_ledger_and_not_a_worker_ledger`.
- `git diff --stat` shows no source file other than `src/superclaude/cli/asks/decision_store.py`, and the diff of that file touches only `mark_created`.
- `uv run pytest tests/asks/test_decision_store.py tests/asks/test_decision_view.py -q` passes; its output is saved as `./artifacts/t2-store-view.log`.

## Phase 3: Protect the append path

## Task 3: Add a test that an append succeeds while the marker's folder sync fails

Depends on: Task 2

Covers: REQ-1641002

In `tests/asks/test_decision_store.py`, after `test_a_marker_that_cannot_be_written_never_fails_the_append`, add the test `test_a_marker_folder_sync_failure_never_fails_the_append_and_the_next_append_retries`. Inside a `monkeypatch.context()`, replace `ds._fsync_dir` with a stand-in that raises `OSError` for a folder at or below the state home of the fixture in `tests/asks/conftest.py` (`tmp_path / "state-home"`) and for the parent of that state home, and calls the real function for every other folder, so the sync of the ledger's own folder really runs. Append one event to a new Coordinator ledger with `append(ledger, marker_event(0), by="engine:asks")`. Outside the context, record folder syncs with a stand-in that also calls the real function, and append a second event.

Acceptance criteria:
- The first append still succeeds when the sync fails: its status is `appended`, `result.ok` is true, `read_source(ledger).events` holds one event, and `was_created(ledger)` is true.
- The second append has status `appended`, and the recorded folders include the marker folder `created_marker(ledger).parent` and the parent of the state home, which shows the retry ran through the append path.
- A third append records no folder under the state home.
- The stand-in fails only marker-side folders, so the test does not hide a failure to save the ledger itself; `_append_locked` is unchanged in `git diff`.
- `uv run pytest tests/asks/test_decision_store.py -q` passes; its output is saved as `./artifacts/t3-store.log`.

## Phase 4: Hand over the result

## Task 4: Record the asks test run and write the review-thread reply for the coordinator

Depends on: Task 3

Covers: REQ-1641003

Run the asks tests and write the text the coordinator posts on the original review thread, because a worker posts no comment itself. Write `./artifacts/t4-review-thread-reply.md`: the thread address `https://github.com/IronbellyOrg/IronClaude/pull/1624#discussion_r5023481874` taken from `./source.md`, two or three plain sentences that say what `mark_created` now does on a call after a failed folder sync, the names of the new tests (F1), and one line `Fix: pull request <number, filled in by the coordinator>`. Change no delivery file in this task. Posting the reply stays owed after this plan ends: the reply file ends with the line `Owed closeout: the coordinator posts this reply on the thread above`, the worker's final result repeats that line, and the worker does not post it (F3).

Acceptance criteria:
- `uv run pytest tests/asks -q` passes with the changes of Tasks 1 to 3 in the working tree; the full output is saved as `./artifacts/t4-asks.log` and its last line shows no failure and no error.
- `./artifacts/t4-review-thread-reply.md` exists, names the review thread address above and every new test name (F1), and holds the line for the pull request number so the review thread links the fix once the coordinator posts it, and it ends with the `Owed closeout:` line (F3).
- `git status --short` shows changes only in `src/superclaude/cli/asks/decision_store.py`, `tests/asks/test_decision_store.py` and under `.dev/`.
