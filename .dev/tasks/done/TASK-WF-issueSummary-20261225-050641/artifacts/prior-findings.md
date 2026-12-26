review: 2 of 4

Verdict: PASS, with one Medium note. The earlier blocking finding F1 (an unreadable note file loses the folder saves still owed) is resolved.

## Step 1: evidence block

The `diff -w` output is the coordinator's, since I run no commands. I read both files and saw no other differences.

### BEFORE (baseline)

```
< slug: TASK-WF-issueSummary-20261225-042423
< Change `mark_created` in `src/superclaude/cli/asks/decision_store.py` (lines 300-321) and nothing else in the source tree. The first call's list of folders to sync is kept in a small note file beside the marker, `created_marker(ledger, state_home).with_suffix(".unsynced")`, a JSON object `{"folders": [<path>, ...]}` written with `write_atomic` under `private_umask()` before the marker is written. The order becomes: return at once when the marker exists and no note exists; otherwise take the folder list from a readable note, or compute it as today (the marker folder plus the parent of every folder about to be made); write the note when none exists; write the marker only when it is absent; call `_fsync_dir` on every listed folder; remove the note last. A note that cannot be read or does not hold a list of strings falls back to the computed list. Update the docstring of `mark_created` to say that a call repeats folder syncs an earlier call owed, and add one `shortcut:` comment that names the known limit: when writing the note itself fails after `write_atomic` made the folders, the list of made folders is lost and the next call syncs only the marker folder.
< Run the asks tests and write the text the coordinator posts on the original review thread, because a worker posts no comment itself. Write `./artifacts/t4-review-thread-reply.md`: the thread address `https://github.com/IronbellyOrg/IronClaude/pull/1624#discussion_r5023481874` taken from `./source.md`, two or three plain sentences that say what `mark_created` now does on a call after a failed folder sync, the names of the two new tests, and one line `Fix: pull request <number, filled in by the coordinator>`. Change no delivery file in this task.
< - `./artifacts/t4-review-thread-reply.md` exists, names the review thread address above and both new test names, and holds the line for the pull request number so the review thread links the fix once the coordinator posts it.
```

### AFTER (candidate)

```
> slug: TASK-WF-issueSummary-20261225-050108
> Change `mark_created` in `src/superclaude/cli/asks/decision_store.py` (lines 300-321) and nothing else in the source tree. The first call's list of folders to sync is kept in a small note file beside the marker, `created_marker(ledger, state_home).with_suffix(".unsynced")`, a JSON object `{"folders": [<path>, ...]}` written with `write_atomic` under `private_umask()` before the marker is written. The order becomes: return at once when the marker exists and no note exists; otherwise take the folder list from the note (F1), or compute it as today when there is no note (the marker folder plus the parent of every folder about to be made); write the note when none exists; write the marker only when it is absent; call `_fsync_dir` on every listed folder; remove the note last. A note that does not hold a list of strings falls back to the computed list. An `OSError` from reading an existing note, other than a missing file, is raised after the marker is written when it is absent, and the note stays for the next call (F1). Update the docstring of `mark_created` to say that a call repeats folder syncs an earlier call owed, and add one `shortcut:` comment that names the known limit: when writing the note itself fails after `write_atomic` made the folders, the list of made folders is lost and the next call syncs only the marker folder.
> - A new test after the one of Task 1, `test_an_unreadable_note_is_kept_until_a_later_mark_syncs_every_folder`, passes: after a first call whose folder sync fails, a call whose note read raises `OSError` raises it and leaves the note in place, and a later call syncs every owed folder and removes the note (F1).
> Run the asks tests and write the text the coordinator posts on the original review thread, because a worker posts no comment itself. Write `./artifacts/t4-review-thread-reply.md`: the thread address `https://github.com/IronbellyOrg/IronClaude/pull/1624#discussion_r5023481874` taken from `./source.md`, two or three plain sentences that say what `mark_created` now does on a call after a failed folder sync, the names of the new tests (F1), and one line `Fix: pull request <number, filled in by the coordinator>`. Change no delivery file in this task.
> - `./artifacts/t4-review-thread-reply.md` exists, names the review thread address above and every new test name (F1), and holds the line for the pull request number so the review thread links the fix once the coordinator posts it.
```

## Earlier blocker F1: resolved (origin=changed)

The defect was that when the note could not be read on a retry, the code saved only the marker folder and then deleted the note. The parent folders were never saved.

The four repair parts, judged on the AFTER text:

- **Missing note:** the list is computed as the code does today ("or compute it as today when there is no note"). Done.
- **Read failure:** any other operating-system error is passed up and the note stays. The ledger append still succeeds, because it already ignores that error from the marker writer (`/home/coder/workspaces/worktrees/IronClaude/issue-1641/src/superclaude/cli/asks/decision_store.py:345-346`), and the plan leaves that code unchanged.
- **Missing marker:** it is written before the error is raised ("raised after the marker is written when it is absent"). Done.
- **Named check:** the new test in Task 2 (candidate line 56) covers the read error. It can pass as written, because the marker and note both exist after the failed first call. Code that silently falls back to the short list fails it, since nothing is raised.

## Dependencies touched by the changed lines

- The command that creates the ledger (`asks create-ledger`) turns the raised error into its existing `io_error` stop (`/home/coder/workspaces/worktrees/IronClaude/issue-1641/src/superclaude/cli/asks/decision_commands.py:1309-1311`). This matches candidate line 51.
- Both callers of the marker writer hold the ledger lock, so two writers of one ledger cannot race on the note.
- The new test name does not match `-k failed_folder_sync`, so Task 1's expected failing run is unchanged.
- Task 4 now covers all the new tests, with no leftover "two".

## New findings

### N1. Medium, not blocking, origin=changed: no check covers writing the missing marker before raising

- **Location:** candidate lines 49 and 56.
- **Gap:** the new test starts from a failed folder save, so the marker already exists when the note read fails. The "written when it is absent" clause is never exercised.
- **Wrong outcome:** code that raises before writing the marker passes every named check. While the note stays unreadable, appends succeed with no creation marker, so a ledger deleted in that window looks as if it never existed.
- **Why not blocking:** an implementer who follows the text as written builds the right order. Only code that departs from the text gets through.
- **Smallest fix:** in the new test, delete the marker before the call whose note read fails, then assert that the marker exists after the error.

## Follow-up candidates

- N1 (Medium).
- The earlier Medium findings F2, F3 and F4 were left unrepaired on purpose. I did not re-check or regrade them.

## Self-check

Done by reading. Each BEFORE line is in the baseline (lines 6, 49, 85, 89). Each AFTER line is in the candidate (lines 6, 49, 56, 86, 90). The roles are not swapped.

## What I covered

- **Read:** the candidate, the baseline, the earlier report and `source.md`; `decision_store.py` lines 1-480; `engine/state.py` lines 55-129; `decision_commands.py` lines 1255-1324; and the marker tests at `tests/asks/test_decision_store.py:1310-1437`.
- **Searched:** `src` and `tests` for users of the marker writer.
- **Not done:** I ran no tests or commands and did not verify the three sha256 values. Unchanged plan lines were read only as context.
- **Delivery:** the launch-level guard blocked my message to `team-lead`, so this final reply is the only copy of the report.

verdict: PASS

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id":"N1","severity":"MINOR","blocking":false,"category":"other","anchor":"is raised after the marker is written when it is absent, and the note stays for the next call (F1).","anchor2":"after a first call whose folder sync fails, a call whose note read raises `OSError` raises it and leaves the note in place","refs":["REQ-1641001"],"claim":"Code that raises the note read error before writing an absent marker passes every named check, yet appends then succeed with no creation marker, so a ledger deleted in that window looks never created."}
{"prior":"F1","status":"resolved"}
```
