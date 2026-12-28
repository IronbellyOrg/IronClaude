# Settle reference: statuses, line shapes and fixed sentences

This is the one place that holds the status words, the closed sets of `how` and `why` tokens and the fixed sentences of the closeout. `scripts/settle.sh check` reads the escalation table below at run time, so keep the table format exact. It works with the adopted `scripts/branch-landed.sh`. The model never writes a status or an escalation sentence: every status comes from a table in a script, from the verdict word and the read-backs.

## 1. The four final status words

| Word | Meaning | Written by this run? |
|---|---|---|
| `settled` | The item is now in its final state because of this run. | yes |
| `already_final` | The item was already in its final state; nothing was written. | no |
| `none_found` | The surface was reachable and holds no record for this pull request, so there is nothing to settle. | no |
| `escalated` | The item could not be settled. A reason token and one sentence say why and give the one next step. | no |

`none_found` is a stated result, not a skip: it says the place was looked at. A surface that could not be looked at is `escalated`, never `none_found`. An issue that the done-check finds not done is `settled` with `how=left_open`, not `escalated`: it stays open with its one marked note, which is its final state for this run, and the result hands back to the orchestrator.

## 2. Line shapes and the closed sets of tokens

Each script step prints one stdout line: `<ITEM> <status> <key>=<value> ... how=<token>` or `... why=<token>`. No value holds a space. Details go to stderr. Exit 0 for `settled`, `already_final` and `none_found`; exit 1 for `escalated`; bad arguments print `SETTLE_FAIL <reason>` and exit 2.

| Line | Shape |
|---|---|
| `ISSUE` | `ISSUE <status> n=<N> links=<closing, refs or none> how=<token> note=<posted, already_there or none>`; `why=<token>` replaces `how=<token>` when escalated; a `settled` line with `how=left_open` ends with `remaining=<k>`; an `already_final` line may end with `reason=<state reason read as data>` |
| `TASK` | `TASK <status> id=<id> how=<token>` or `... why=<token>`; with `--dispatch` it carries `dispatch=<state read>` |
| `TERMINAL` | `TERMINAL <status> dispatch_id=<ID or none> terminal=<HANDLE or none> how=<token>` or `... why=<token>`; a `state=<terminalState>` ends the line once the worker's row was read; the status is `released`, `already_gone`, `not_applicable`, `kept` or `failed` (below) |
| `PRECEDENT` | `PRECEDENT <status> n=<N> pr=<P> how=<token>` or `... why=<token>`; the status is `recorded`, `already_present`, `conflict`, `not_written` or `failed`; exit 0 for every status (below) |
| `EVIDENCE` | `EVIDENCE ok prs=<k> comments=<c> events=<e> truncated=<yes or no> dir=<path>`, `EVIDENCE escalated why=<merge_differs or not_merged>` or `EVIDENCE fail why=gh_failed` |
| `CHECK` | `CHECK ok` or `CHECK_FAIL <item>` |

The audit step (`settle.sh audit`, step (d) of the skill) prints its own line, `AUDIT <status> n=<N> links=<closing, refs or none> how=<token> note=none`, with the status `clear` or `flagged`. A `flagged` line ends with `remaining=<k>`, and `why=<token>` replaces `how=<token>` when it is `escalated`. A lookup stop prints only what is known by then: `n=` is missing for `not_an_issue`, `no_issue_named`, `several_issues`, for `issue_lookup_failed` before the issue is found and for `merge_differs` and `not_merged` without `--issue`, and `links=` is missing for `merge_differs`, for `not_merged` (the pull request is refused before any link is read) and for `issue_lookup_failed` before the link is read. Exit 0 for `clear` and `flagged`, exit 1 for `escalated`. The `audit` field of the result block (`closeout.audit`) is `not_run` when the step did not run, else this line in its short form (`refs/result.md`). It is a report only: it writes nothing and never changes the `ISSUE` line or the issue, and the link word still decides no status of the issue item. Its `how` tokens are `not_closing` (the pull request does not name the issue with a closing word, so no verdict is read), `done` (the verdict says every criterion is delivered) and `remaining` (the verdict lists `<k>` criteria that are not delivered, so the closing word named an issue that still has items left). Its `why` tokens are the ones of the issue step: `issue_lookup_failed`, `no_verdict` and `unclear`, `merge_differs` when `--match differs` is passed, `not_merged` when the pull request has not merged, and `no_issue_named`, `several_issues` and `not_an_issue` from the issue lookup; their sentences are in section 3. The state of the issue (open, closed by the merge, or closed by this run) does not change the audit, so a still open or reopened issue is audited like a closed one.

The terminal step (`settle.sh terminal`, step (e) of the skill) prints one `TERMINAL` line and ends the finished worker's terminal only after a done closeout, or keeps it and says why. The key is `dispatch_id=` because `dispatch=` on the `TASK` line already means the Dispatch status. The status is one of five words: `released` (this run released the terminal and the read-back shows it released), `already_gone` (the terminal was already released, so nothing was called), `not_applicable` (no Dispatch was passed), `kept` (the terminal was left as it is, and the `why` token says why) and `failed` (the release was tried and did not end as released). Exit 0 for `released`, `already_gone`, `not_applicable` and `kept`; exit 1 for `failed`; bad arguments print `SETTLE_FAIL <reason>` and exit 2. The step reads the `ISSUE`, `TASK` and `AUDIT` lines on standard input, so a flag value cannot forge a receipt, and it releases only when all of these hold: the final `ISSUE` line proves the issue is done (`settled` with `how=closed_now`, or `already_final` with `how=already_closed` and `note=posted` or `note=already_there`, or `already_final` with `how=already_closed` and an `AUDIT clear` line with `how=done`, and never with `reason=NOT_PLANNED`); no hand-back is pending; the `TASK` line shows `dispatch=completed`; the caller passed `--handback-clear`; the pull request and the issue read again as merged and closed; and the worker's row is the only row of that Dispatch and offers the release. It calls Orca's release operation once, never retries it and never parses its answer: the read-back of the worker list decides. The closed `how` tokens are `released` and `already_released`. The closed `why` tokens are `no_dispatch` for `not_applicable`; for `kept` the 19 tokens the script prints (`merge_differs`, `receipt_invalid`, `not_done`, `unclear`, `done_unproven`, `handback_pending`, `audit_escalated`, `audit_missing`, `task_open`, `dispatch_not_completed`, `handback_unknown`, `not_merged`, `issue_changed`, `lookup_failed`, `no_orca`, `no_orca_run`, `identity_uncertain`, `shared_handle`, `not_releasable`) and `not_reached`, which only the skill sets and the script never prints; and for `failed` `release_unknown`, `release_failed` and `readback_failed`. Their meanings are in the terminal table of section 3. The `check` of `settle.sh` reads only the `ISSUE` and `TASK` lines and ignores a `TERMINAL` line.

The precedent step (`settle.sh precedent`, step (d2) of the skill) is not an item and writes no status of the issue. After a done closeout it posts one comment on the closed issue: a plain-words section, the marker `<!-- sc:precedent v1 pr=<P> issue=<N> -->`, one fenced JSON block (the entry: the merged pull request's files and tests, its kind, area and mode, a one-line summary) and the closing marker. It prints one `PRECEDENT` line and always exits 0 (exit 2 only for bad arguments and for the failures every step shares, `SETTLE_FAIL no_jq`, `no_origin`, `mktemp_failed` and `deny_names_unreadable`), because a registry failure never changes the `ISSUE`, `TASK` or `TERMINAL` result. The status is one of five words: `recorded` (this run posted the comment and read it back with the same payload), `already_present` (a comment of the same key from a trusted author holds the same payload, so nothing was posted), `conflict` (such a comment holds another payload, so nothing was posted and nobody edits it), `not_written` (a check refused the entry before any post) and `failed` (a read or the post did not work, so the entry may be missing). A trusted author is one who passes the marker rule of the issue step (association `OWNER`, `MEMBER` or `COLLABORATOR`, then a permission of `admin`, `maintain`, `write` or `triage`). The repeat check leaves out the summary and the closing date, which a later run words again; the read-back after a post compares the whole payload. The step never edits or deletes a comment, never retries a post, and runs no `git` command. `check` reads only the `ISSUE` and `TASK` lines and `terminal` reads only the `ISSUE`, `TASK` and `AUDIT` lines, so the `PRECEDENT` line is never passed to either. The `precedent` field of the result block is `not_run` or this line in its short form `<status> how=<token>` or `<status> why=<token>`. The closed `how` and `why` tokens, each with its status word, are in the table of section 3.

Closed sets of `how` tokens: issue `closed_now`, `already_closed`, `left_open`; task `completed`, `already_completed`, `already_failed`.

Closed sets of `why` tokens: issue `no_issue_named`, `several_issues`, `not_an_issue`, `issue_lookup_failed`, `no_verdict`, `unclear`, `reopened`, `note_failed`, `close_failed`; task `no_orca`, `no_orca_run`, `task_lookup_failed`, `write_failed`; for both items `merge_differs` and `not_merged`; for any item `not_reached` (the skill sets it when the check fails an item). The evidence step alone also prints `gh_failed`.

The `note=` rule: it describes this run. `posted` means this run posted the note, `already_there` means a note with the marker was already on the issue when this run read it, `none` means no note was written or found. It is on every `ISSUE` line.

`--match differs` is checked first in every step, before any read or write: the step prints `escalated why=merge_differs` and writes nothing, also when a `done` verdict is passed. After it, every step that reads the pull request refuses one that has not merged (its `mergedAt` is empty, whatever its state): the step prints `escalated why=not_merged` and writes nothing to an issue, a task or any other outside system. The order inside the steps differs in four places. `issue` and `audit` make their private temporary work folder before they read the pull request. `evidence` makes its private evidence folder and reads the issue first, and on a pull request that has not merged it removes the folder and keeps no evidence. `task` without `--dispatch` and without `--issue-done` prints `escalated why=not_reached` before it reads the pull request. An eligible `task` reads the pull request before any Orca call. The other steps read the pull request next. A pull request that cannot be read keeps the step's own lookup token (`issue_lookup_failed`, `gh_failed` or `task_lookup_failed`) and is never reported as `not_merged`.

The task title uses the issue number `<N>` (the title is `<owner>/<repo>#<N>`); the task result text uses the pull request number `<PR>` (`merged <owner>/<repo>#<PR>`).

## 3. The escalation sentences

Each `why` token has one fixed sentence, so the same words come out whoever calls the scripts. The result lists it as `<item>: <sentence>`. For `unclear` the printing step follows the fixed sentence with the verdict's `unsettled` and `question` lines, so the one question for a person is named; those two lines are written by the model, the sentence is not.

| Item | `why` | Sentence |
|---|---|---|
| issue | `no_issue_named` | The pull request names no issue and none was passed. Run closeout again with `--issue <N>`. |
| issue | `several_issues` | The pull request names more than one issue. Run closeout again with `--issue <N>` for each. |
| issue | `not_an_issue` | The number given is a pull request. Run closeout again with the issue's number. |
| issue | `issue_lookup_failed` | The issue could not be read, so it was not checked and not changed. Run closeout again, or pass `--issue <N>` for a different issue. |
| issue | `no_verdict` | No usable done-check verdict was given, so the issue was not judged and not changed. Run closeout again (the skill writes the verdict). |
| issue | `unclear` | The done-check investigated and still could not tell whether the issue is done; the verdict lists what it checked and what could not be settled. The one question for a person follows. |
| issue | `reopened` | A person reopened the issue after the closeout's note. Closeout did not close it again. A person decides. |
| issue | `note_failed` | Posting the closing note failed, so the issue was not closed. Run closeout again. |
| issue | `close_failed` | The closing note is on the issue but closing the issue failed. Run closeout again (it closes the issue and posts no second note), or close it by hand: `gh issue close <N> --repo <owner>/<repo> --reason completed`. |
| task | `no_orca` | Orca is not available here, so the worker's task was not looked at. Settle it from a session that has the Run. |
| task | `no_orca_run` | No Orca Run is bound to this session, so the worker's task was not looked at. Settle it from the coordinator's session. |
| task | `task_lookup_failed` | The task could not be looked up, and the pull request may not have merged. Check that the pull request merged first; only if it did, run `orca orchestration task-list` in the coordinator's session and set the task by hand. |
| task | `write_failed` | Setting the task failed. Set it by hand with `orca orchestration task-update --status completed`. |
| both | `merge_differs` | The merge changed different files than the pull request held. Check it, then run closeout again. |
| any | `not_merged` | The pull request has not merged, so nothing was checked and nothing was changed. Run closeout again after it merges. |
| any | `not_reached` | Closeout did not reach this item. Run closeout again. |

### The terminal tokens

No terminal token is an escalation, so none has an escalation sentence and none is read by `settle.sh check`. Each row says in plain words what the token means; the first cell is `terminal`. A `kept` terminal stays as it is, and the coordinator releases it only after any hand-back round has ended or on the person's own order.

| Item | Token | Meaning |
|---|---|---|
| terminal | `released` | This run released the terminal, and the read-back shows it released (status `released`). |
| terminal | `already_released` | The terminal was already released before this run, so nothing was called (status `already_gone`). |
| terminal | `no_dispatch` | No Dispatch was passed, so there is no terminal to look at (status `not_applicable`). |
| terminal | `merge_differs` | The merge changed different files than the pull request held, so the terminal was kept. |
| terminal | `receipt_invalid` | The lines handed to the step were not in the expected shape, so the terminal was kept. |
| terminal | `not_done` | The issue is not done and stays open, so the terminal was kept. |
| terminal | `unclear` | The done-check could not tell whether the issue is done, so the terminal was kept. |
| terminal | `done_unproven` | The issue is closed but this run holds no proof that it was closed as done, so the terminal was kept. |
| terminal | `handback_pending` | The audit lists criteria that are not delivered, so a hand-back is pending and the terminal was kept. |
| terminal | `audit_escalated` | The audit could not run to its end, so the terminal was kept. |
| terminal | `audit_missing` | The pull request names the issue with a closing word but no audit line was given, so the terminal was kept. |
| terminal | `task_open` | The worker's task is not completed by this run (not found, not settled or already failed), so the terminal was kept. |
| terminal | `dispatch_not_completed` | The worker's Dispatch does not read completed, so the terminal was kept. |
| terminal | `handback_unknown` | The caller did not pass `--handback-clear`, so nobody has said that no hand-back is open, and the terminal was kept. |
| terminal | `not_merged` | The pull request has not merged, so the terminal was kept. |
| terminal | `issue_changed` | The issue read again is not closed as done, so the terminal was kept. |
| terminal | `lookup_failed` | A read of GitHub or Orca failed or came back incomplete, so the terminal was kept. |
| terminal | `no_orca` | Orca is not available here, so the terminal was kept. |
| terminal | `no_orca_run` | No Orca Run is bound to this session, so the terminal was kept. |
| terminal | `identity_uncertain` | The Dispatch did not match exactly one worker row with a terminal handle, so the terminal was kept. |
| terminal | `shared_handle` | Another worker row uses the same terminal and is not released, so the terminal was kept. |
| terminal | `not_releasable` | Orca does not offer the release of this terminal now, so the terminal was kept; the `state=` value on the line says what Orca shows. |
| terminal | `not_reached` | Closeout did not reach the terminal step, so the terminal was kept; only the skill sets this token. |
| terminal | `release_unknown` | The release call ended with the code that means Orca did not say whether it happened, and the read-back does not show the terminal released, so the status is `failed`. Look at the worker list before doing anything else. |
| terminal | `release_failed` | The release call failed, or the read-back shows the terminal is not released, so the status is `failed`. |
| terminal | `readback_failed` | The release call returned but the worker list could not be read afterwards, so the status is `failed` and nobody knows if the terminal is released. |

### The precedent tokens

No precedent token is an escalation, so none has an escalation sentence and none is read by `settle.sh check`. Each row says in plain words what the token means and gives the status word of the `PRECEDENT` line that carries it; the first cell is `precedent`. `bad_merge_commit`, `read_failed`, `timeline_unavailable`, `note_failed` and `read_back_mismatch` print the status `failed`, and the other refusals print `not_written`. A test reads the status word of each row against `scripts/settle.sh`.

| Item | Token | Status | Meaning |
|---|---|---|---|
| precedent | `posted` | `recorded` | This run posted the comment and read it back with the same payload. |
| precedent | `already_there` | `already_present` | A comment of the same key from a trusted author already holds the same payload, so nothing was posted. |
| precedent | `differing_payload` | `conflict` | A comment of the same key from a trusted author holds another payload, so nothing was posted and nobody edits it. |
| precedent | `merge_differs` | `not_written` | The merge changed different files than the pull request held. |
| precedent | `not_merged` | `not_written` | The pull request has not merged. |
| precedent | `not_closed` | `not_written` | The issue is not closed. |
| precedent | `not_completed` | `not_written` | The issue was closed for another reason than completed. |
| precedent | `no_issue` | `not_written` | No issue number was passed, or it is the pull request's own number. |
| precedent | `no_proof` | `not_written` | Neither a done verdict of this run nor a done note that counts proves the issue is done. |
| precedent | `not_done` | `not_written` | The verdict of this run says the issue is not done or unclear, whatever an older done note says. |
| precedent | `stale_evidence` | `not_written` | The evidence file is not newer than the merge, so the verdict may describe an older state. |
| precedent | `reopened` | `not_written` | A person reopened the issue at or after the proof of done. |
| precedent | `too_large` | `not_written` | The comment would be over 48 KiB. |
| precedent | `refused_text` | `not_written` | The comment holds text the name, dash or token checks refuse. |
| precedent | `bad_merge_commit` | `failed` | The merge commit is not 40 lower-case hexadecimal characters. |
| precedent | `read_failed` | `failed` | A read of the pull request, its files, the issue, a permission or the comments failed. |
| precedent | `timeline_unavailable` | `failed` | The timeline of the issue could not be read for the reopen check. |
| precedent | `note_failed` | `failed` | The post failed, or the comments could not be read back to confirm it. |
| precedent | `read_back_mismatch` | `failed` | The comment is on the issue but its payload differs from the one posted. |

### Suggested kind and area words

These two lists are documentation, not a data file: the script accepts any `--kind` of the shape `^[a-z][a-z0-9-]{1,39}$` and replaces any other value, or none, with `uncategorized`; it accepts only the eleven area words and replaces any other value, or none, with `other`. The kind says what sort of change the pull request was, so a later request of the same sort can find it.

- Kind words: `model-swap` (one agent or skill moved to another model setting), `rename`, `dependency-bump`, `config-change`, `doc-fix`, `test-fix`, `hook-change`, `ci-change`, `skill-change`, `command-change`, `uncategorized`.
- Area words: `cicd`, `command`, `skill`, `agent`, `hook`, `cli`, `core`, `docs`, `tests`, `install`, `other`.

### The hand-back sentence

A `not_done` run is not an escalation, so its sentence has no `why` token and is not in the table. When `issue.handback` is `remaining`, `issue.handback_text` holds exactly this sentence, with the issue's number filled in by the printing step and nothing else changed:

The issue is not done and stays open with one note of what remains. The orchestrator takes the rest from here; by hand, plan the remaining work and start a worker on what remains.

`settle.sh check` does not read this sentence (it checks the two item lines); a test does.

### The audit sentence

When the `audit` field of the result is `flagged` and the issue item did not itself end with the hand-back above (`issue.handback` would be `none`: in practice an issue that was already closed when this run read it), `issue.handback_text` holds exactly this sentence, with the issue's number and the count filled in by the printing step and nothing else changed:

This pull request names the issue with a closing word, but the done-check lists <k> criteria that are not delivered. Closeout reopened nothing and edited nothing; the orchestrator takes the rest from here; by hand, plan the remaining work and start a worker on what remains.

The count is the `remaining=<k>` value of the `AUDIT` line. A test reads this sentence too.

## 4. The note's one sentence

The closing note carries one sentence, `--what`, written by the model: one plain sentence from the pull request's files, at most 25 words. Without `--what`, or when the sentence fails the title, name, dash or token checks of section 6, the script writes "`<n>` files changed." in its place.

## 5. Completed and deployed

- Completed means merged. It is the only status word this version writes for the issue and the task.
- Deployed means verified in the place it runs. This version never writes the word: no output of the skill or its scripts contains it. This file defines it so that nobody writes it by habit.
- What will count as a recorded check, for a later change the owner decides: a record that names what was checked (a health check or an installed version), where it runs, the result and the time in UTC, written by whoever ran it, in a file or comment the caller points to. The closeout would copy it and name its source. This version has no input for it.

## 6. The name rule and the matching rule

No output names the agent or the model, and the pull request title is never quoted when it is long enough to be a quotation: 12 characters or 3 words. A shorter title, such as one word, is an ordinary word and may appear in a sentence. People are credited by name: the name on the merger's public profile, else the login; a merger that GitHub does not report is written "someone GitHub does not name". A profile name that fails the name, dash, marker or token checks below is not written, and the login is used in its place.

`scripts/deny-names.txt` holds the names (it is the one accepted place that lists them). The script refuses a verdict file, and replaces a `--what` sentence, whose text holds a listed name, the target pull request's title (any letter case; only a title of 12 characters or 3 words or more), an em dash or an en dash, or the text of a closeout marker (`sc:closeout pr=`) or a precedent marker (`sc:precedent`), which only this script writes, so a criterion copied from an issue can never plant one in a posted note. The precedent step applies the same rule to its `--what` sentence, which is cut to 25 words and falls back to "`<k>` files changed." when refused. Matching rule for a name: case-insensitive, as a whole word; a name inside a path or file-name token (a run of letters, digits, underscore, dot, slash and hyphen that holds a slash, or a dot followed by a letter or digit, such as `skills/x.md` or `.config/settings.json`) is not a match, so a criterion that cites a repository path passes.

The same refusal covers a token-shaped string: a key, token or password written the way the credential scanner of the audit command looks for them (an access key, a GitHub or Slack or Stripe token, a private key header, or a password, token or API key written as a name, a colon or equals sign and a long value). The script reads the text with `grep`, prints only the fixed line "the text holds a token-shaped string", and never prints or copies the match. If the check itself cannot run (`grep` fails), the text is refused with the fixed line "the text could not be checked for token-shaped strings"; nothing is sent. The scanner's placeholder exclusion is not applied, so a token-shaped string is refused even when its line holds a placeholder word.

## 7. Known limits

These state what the scripts do today and change no behaviour.

- The issue lookup (`repos/<R>/issues/<N>` and the state read) depends on the REST request budget of the account that runs the closeout; when that budget is used up the item is `escalated why=issue_lookup_failed`.
- A merger's profile name may read like an organisation's name; the note uses it as GitHub gives it.
- The word for "released to production" has no runtime guard beyond the title, name, dash and token checks; the templates never write it and the model is told not to.
- The generic password and token patterns can refuse an ordinary sentence that holds the word password or token, a colon or equals sign and a long word; reword the text. The shell patterns use plain spaces and ASCII character classes, so a value behind a non-breaking space is not seen the way the scanner sees it.
- `note=` describes this run only (section 2).
- A repeated run may add one more note when the account that runs the closeout does not pass the marker tests (its own note is then not read back as the marker); the approved sentence for that case is unchanged.
- The caps of the evidence step cut what they cut: `--limit 10` on the two pull request searches cannot show `truncated=yes` by itself.

## 8. Facts this file relies on

Verified on 2026-12-11 by read-only calls from a worker session (field names and value sets only; no release was run):

- F1: `worker-list --json` answers `{id, ok, result:{workers[], counts, page{limit,total,hasMore,nextCursor}, warnings[], scope{source}}}`; the rows are `.result.workers[]`.
- F2: a row holds `dispatchId`, `taskId`, `runId`, `workerState`, `dispatchStatus`, `agentTerminalHandle`, `terminalState`, `resource{...}` and `projection{outcome, nextAction{kind,argv}, ...}`.
- F3: `terminalState` is `reclaimable`, `released` or `retained`; `dispatchStatus` is `completed`, `failed` or, for a Dispatch in flight, `dispatched`; `nextAction.kind` is `none` or `release`.
- F4: for a `reclaimable` row the next action names Orca's release operation with the one flag `--dispatch <dispatchId>`.
- F5: `page.total` is present and equal on every page, and `--cursor <page.nextCursor>` returns the next page.
- F6: `agentTerminalHandle` equals `resource.terminalHandle`; a few handles are shared by several rows, and every row of such a group is `retained` with `nextAction.kind` `none`.
- F7: a `released` row stays in the list and keeps its handle, so a read-back by Dispatch id works and a late rerun finds `released`.
- F8: `scope.source` is `flag`, `bound` or `all`; a caller bound to a Run gets `bound`.
- F9: `run-current --json` in a worker session answers `{result:{run:null}}`, so `no_orca_run` is a real path.
- F10: the release operation takes `--dispatch <id> [--retry-request <id>] [--json]`; only `release_unknown` exits 1; `retained`, `release_pending` and `already_released` exit 0.

Still open:

- U3: the JSON field names of a task's title and status in `orca orchestration task-list --json` are not read from a real Run. A lookup that does not fit is `escalated why=task_lookup_failed`.
- U4: what the release does to the worker's task and to the Dispatch status (live check V-1).
- U5: whether the release removes `.claude/scheduled_tasks.lock` (live check V-2).
- U6: whether the worker's session is idle at the moment of the release.
- U7: the Run id field of a bound `run-current` answer.
