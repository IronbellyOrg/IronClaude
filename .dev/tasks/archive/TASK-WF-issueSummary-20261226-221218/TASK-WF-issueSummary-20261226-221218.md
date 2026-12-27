---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261226-221218
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Tell the approver, by an issue comment and through the coordinator, when a later comment or edit cancels an approval (issue 775)

Source: ./source.md
Goal: When the issue watcher (the scheduled job that starts work on approved issues) stops accepting an approval because the issue was commented on or edited afterwards, the approver is told in both places the owner agreed to on 2026-12-26 ("B3 - both"): one fixed notice comment on the issue, and one row in the listing the coordinator (the standing agent session that manages the workers) reads at each wake, which the coordinator tells the owner. Each is given once per cancelled approval, keyed by the approval's numeric event id, with fixed wording and no text from GitHub. The cancel rule itself, the watcher cycle and the wording merged by pull request 1797 do not change.

## Constraints

- The owner's agreement to the new GitHub write and to both places is on record: coordinator relay of 2026-12-26 22:08 UTC, quoted in ./source.md ("Owner, in chat, 2026-12-26 22:03 UTC, verbatim: "B3 - both""), given to a question that named the first-batch effect. The answers on one-step re-approval, the own-login exemption and the order of the parts are still answers of the Decide tool plus the coordinator's direction; the owner's own confirmation of them is not on record, and no text of this work may say otherwise.
- The plain wording is already merged (pull request 1797, commits `0683d0e4f` and `f27d78e63`). No task rewrites it. A task that touches the same guide places adds to them and keeps this merged sentence true: clearing the `Approved` field keeps the watcher from launching work it has not launched yet; it does not stop a session that was already started.
- The watcher cycle stays read-only. `src/superclaude/cli/issue_watch/cycle.py` and `src/superclaude/cli/issue_watch/github.py` gain no write to GitHub, the cycle runs no new command and imports nothing new, and the tests that check every command of a cycle (`tests/issue_watch/test_security_invariants.py`, `tests/issue_watch/test_no_text.py`) pass with their cycle checks unchanged. Both notices are made by one step that runs after the cycle has ended.
- The channel to the coordinator is the existing read-only listing `superclaude issue-pipeline pending-list`, which the coordinator already runs first at every wake (`src/superclaude/core/WORKER-CONTRACT.md`, "Wake order") and whose `report` rows it already tells the owner. No new transport is built, the watcher starts and messages no agent session, and nothing is sent anywhere: the watcher writes one small file in its own state directory and the listing reads it. The listing shows state, not an event; the coordinator tells the owner once per issue and event id.
- No entry for one single project is added to the issue watcher (owner, 2026-12-23: "under no circumstances are we adding individual projects to this specific project"). The notes file lives in each repository's own watcher state directory, which already exists per repository.
- No text taken from GitHub (title, body, comment text, logins) may reach the watcher's output, its audit log, the notes file, the listing or the notice. The only values that vary are the repository, the issue number, the approval's numeric event id and the watcher's own clock time.
- The cancel rule stays as it is: `unchanged_since` in `src/superclaude/cli/issue_watch/predicates.py` keeps its signature and return value, and its callers in `src/superclaude/cli/issue_watch/cycle.py` (`_examine` and the retry re-check) and `src/superclaude/cli/issue_pipeline/claim_status.py` keep working unchanged. Comments written by the watcher's own login stay exempt.
- Not built here: approving again in one step (waits for issue 776) and "only approvers' comments cancel" (waits for issue 722).
- The dispatch store keeps its schema (`SCHEMA_VERSION` in `src/superclaude/cli/issue_watch/record.py`); no store field is added.
- Tests use fake runners, fake responses and temporary directories only. No task writes to a live GitHub repository and no task runs `superclaude install`.
- Line numbers in this plan were read at commit `f27d78e63`. The work is built on a branch that contains the current `origin/integration`; where a line number and a symbol name disagree there, the symbol name decides. Resolved symbols and their dependents are in `./artifacts/codegraph-grounding.md`.
- A check that says "the changes of this task" compares the working tree with the tree the executor recorded when that task started, so the edits of earlier tasks are not counted (review finding M8).
- Each task runs only the tests it names. After the last task, and before any commit, `make sync-dev`, `make verify-sync`, `make lint` and `make test` run once and must pass (review finding M9 of the first plan); a test that fails in the full run is run again alone, and a failure caused by this change is repaired before the commit.
- The two adviser calls of the executor's retry ladder use the sonnet model alias, and each advice file records the model on its first line (owner, relayed 2026-12-26: "A6 -recomment sonnet").
- Base branch is `integration`.

## Phase 1: Decisions on record

## Task 1: Carry the record of the answers forward and add the owner's answer

Write `./artifacts/t1-owner-decisions.md` in this package. Start from the record of the replaced package (`.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041024/artifacts/t1-owner-decisions.md`, or the same file under `.dev/tasks/archive/` or `.dev/tasks/done/` when that package has moved) and keep its four questions with their ask message ids, quoted answers, standing (Owner, Decide or none), author, date and channel.

Change only what the owner's answer changes. For the question where the approver is told: answer "B3 - both", standing Owner, date 2026-12-26 22:03 UTC, channel "owner in chat, relayed by the coordinator on 2026-12-26 22:08 UTC under task record task_8d10dc7b0435", and the coordinator's sentence that says what the question offered and that it named the first-batch effect, both quoted word for word from ./source.md. In the list of parts: plain wording, delivered by pull request 1797; notice to the approver, taken, both places, built by this plan; one-step re-approval, not built here, later with issue 776; own-login exemption, stays; "only approvers' comments cancel", not built here, waits for issue 722. The last line `Owner confirmation:` lists the three questions whose standing is still Decide, followed by one sentence that the owner's recording of those choices is still open and that the pull request text must say so.

This task asks nothing: a question that is still open is recorded as open, never guessed.

Covers: REQ-775001, REQ-775004, REQ-775005

Acceptance criteria:
- `./artifacts/t1-owner-decisions.md` exists and holds, for each of the four questions, the ask message id, the quoted answer or the word "none", its standing, its author, its date and its channel. No answer is marked assumed.
- The question where the approver is told has standing Owner with the quote "B3 - both", its date, and the quoted sentence showing that the question named the first-batch effect.
- The record states that one-step re-approval and "only approvers' comments cancel" are not built here, each with the issue it waits for and the manual steps that apply meanwhile (clear the `Approved` field, wait a few seconds, set it to `Yes`), and that the follow-up rows for both already exist in `docs/designs/issue-watcher-setup.md` (rows FU-13 and FU-14); neither is described as delivered.
- The `Owner confirmation:` line names the three questions not answered by the owner himself.
- The changes of this task touch no file outside this package.

## Phase 2: One narrow notice module

## Task 2: Add the module that posts the notice comment and keeps the note for the coordinator

Depends on: Task 1

Create `src/superclaude/cli/issue_watch/notice.py`. It imports only the standard library and the siblings `runner`, `github`, `predicates`, `record` and `audit`. It holds two independent halves.

The comment half:
- a marker builder: a hidden HTML comment in the style of `ADVANCE_MARKER_PREFIX` (`src/superclaude/cli/issue_watch/predicates.py:17`) that carries the approval's numeric event id (`approval_event_id` of `ApprovalResult`, `src/superclaude/cli/issue_watch/predicates.py:198-204`), so each approval has its own marker;
- the fixed notice text as one constant. It says: the approval of this issue no longer counts for the automation, because the issue was edited or commented on at or after the approval time; the automation will not start work on this approval; if the issue should still be worked on, finish all edits, then clear the `Approved` field, wait a few seconds and set it to `Yes` as one of the approvers; an approval given after this comment appeared counts. It carries no title, body, comment text or login;
- a read that answers "has the watcher's own login already posted the marker of this approval on this issue", built on `argv_comments` (`src/superclaude/cli/issue_watch/github.py:336`) through the same paged read `advance_marker_comments` uses (`src/superclaude/cli/issue_watch/github.py:1485`), with its own `CallBudget`. A comment counts only when its `marker` flag is set and its `login` equals the own login passed in;
- a post: one `gh api --method POST repos/<owner>/<name>/issues/<n>/comments` call with an argument list (no shell), the body field holding the constant plus the marker, and `--jq .id` so the reply carries no text. It follows the existing comment write in `src/superclaude/cli/issue_pipeline/complete.py`. It returns one of three plain values, sent, failed or rate-limited, and never raises. It tells a rate-limit reply from another failure with the classification `github.py` applies to a REST reply; if that code is private to `github.py`, expose it by the smallest change there instead of copying it.

The note half, which calls no command and never touches GitHub:
- the file name constant `approval-cancelled.json`, kept in the watcher's state directory beside `dispatch.json`, in the pattern of `PROMPTS_FILE` (`src/superclaude/cli/issue_watch/cycle.py:2395-2426`);
- `read_cancelled(state_dir, now)`: returns the notes as issue number, approval event id and the time the watcher noted it. An unreadable or malformed file reads as none. A row is kept only when its key is a plain issue number, its event id is a positive integer and its time parses in the store's UTC format; every other row is dropped. Rows noted more than 14 days before `now` are left out. The function opens the file for reading only;
- `remember_cancelled(state_dir, issue, event_id, now)`: adds or replaces the row of that issue (one row per issue, holding the newest cancelled event id; a row that already holds the same event id keeps its first time), drops rows older than 14 days and, above 500 rows, the oldest, then writes the file with mode 0600 through a temporary file and a rename. It returns True or False and never raises.

Correct the two module headers that go false with this module (review finding M10): `src/superclaude/cli/issue_watch/repo_init.py:3` and `src/superclaude/cli/issue_pipeline/complete.py:5-6` each say that two modules are the only code that writes to GitHub; name `issue_watch/notice.py` as the third in both.

Add `tests/issue_watch/test_notice.py` with a fake runner and a temporary directory: the read's argument list is a GET of the issue's comments with the marker projection and passes `text_requests` of `tests/issue_watch/test_no_text.py` with no finding; a marker comment from another login does not count; the post's argument list is exactly the one POST described above for the configured repository and also passes `text_requests`; the body equals the constant plus the marker of the given event id; a failed or timed-out post returns failed; a rate-limit reply returns rate-limited; nothing raises. For the note half: a remembered row is read back; the same event id twice keeps the first time; a new event id for the same issue replaces the row; a row older than 14 days is not returned; a malformed file, a non-numeric key, a non-integer event id and a bad time each read as no row; the file has mode 0600; a state directory that cannot be written makes `remember_cancelled` return False without raising.

In `tests/issue_watch/test_security_invariants.py` (`_WRITER_MODULES`, `:1179-1195`), add `notice.py` to the writer modules, assert that `notice.py` contains exactly one write sign, and keep the assertions that `github.py` and `cycle.py` are not writers; add `cli.py` to those read-only names. In `tests/issue_watch/test_module_boundaries.py` (`RULES`, `:51-120`), add a rule for `notice` with exactly the five siblings above, and leave the rule for `cycle` unchanged.

Covers: REQ-775003

Acceptance criteria:
- `src/superclaude/cli/issue_watch/notice.py` is the only new place in `issue_watch` or `issue_pipeline` that can write to GitHub; `github.py`, `cycle.py` and `cli.py` contain no write sign, proven by `uv run pytest tests/issue_watch/test_security_invariants.py -q`.
- The notice text is a constant with no interpolated GitHub text; the only variable parts of the post are the repository, the issue number and the approval event id in the marker.
- The notes file holds only issue numbers, event ids and times, and `read_cancelled` returns no value it has not checked for type and range (covered by the tests above).
- A failed post returns failed, a rate-limit reply returns rate-limited, and a failed file write returns False; none raises (each covered by a test).
- `uv run pytest tests/issue_watch/test_notice.py tests/issue_watch/test_no_text.py tests/issue_watch/test_no_shell.py tests/issue_watch/test_module_boundaries.py tests/issue_watch/test_security_invariants.py -q` passes, and the rule for `cycle` in `tests/issue_watch/test_module_boundaries.py` is unchanged in the changes of this task.
- The two module headers name three writer modules, and `docs/designs/` is untouched by this task (Task 5 owns it).
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:137

## Phase 3: The notice step after the cycle

## Task 3: Report cancelled approvals from the cycle and make both notices after it ends

Depends on: Task 2

In `src/superclaude/cli/issue_watch/cycle.py`: give `CycleResult` (`:915-927`) one new field with an empty default, the cancelled approvals of this cycle, each an issue number with its approval event id, and one field with a None default for the own login the cycle already holds. Fill the first in `_examine` at the candidate skip site only (`:1745-1752`: when `why` is `edited_after_approval` and the approval has an event id, just before `raise _Skip(why)`). The cycle runs no new command and imports nothing new. The retry re-check (the second `unchanged_since` call of `cycle.py`) reports nothing: there the dispatch entry is closed for good, so the steps in the notice would restart nothing. The own login is never printed and never written to the audit log or the notes file.

In `src/superclaude/cli/issue_watch/notice.py`, add the step `send_due`. It takes the result's cancelled approvals and own login, the configured repository, the state directory, the store, the audit log, the runner, the clock and a `timeout_for`. For each cancelled approval, in order, it does the two halves separately, and the outcome of one never decides the other:
- Note for the coordinator, first, with no GitHub call: `remember_cancelled`. When it returns False, write a failed line for the note with the issue number and go on.
- Comment on the issue, only while all of these hold, checked in this order: the watcher's off switch is not set (`store.disabled()`, as the launch path of the cycle checks it); the store's stored wait (`next_permitted_at` of the store document) is not in the future, so no GitHub call is made during a rate-limit wait; `timeout_for` still returns a timeout (when it returns None the comment half ends for this run with no line, and a later run tries again). Then: run the marker read of Task 2, and do nothing more for this approval when the marker is already there. Read the `Approved` field events again (`approval_events`, `src/superclaude/cli/issue_watch/github.py:1565`) and go on only when the newest field event of either kind, set or cleared (by time, then id), is the set event with the cancelled event id; a newer set event is a fresh approval and a newer clearing means the approver is already acting, so nothing is posted in either case (re-review finding N2). Only ids, kinds and times are compared, so the step needs no approver list and imports nothing from `cycle`. Otherwise post once and write a sent or failed line.
- When a read fails for a reason other than a rate limit: post nothing, write a failed line and go on to the next approval; a later run tries again.
- When either read or the post answers rate-limited: record the hour's wait in the store with `record.set_next_permitted` (`src/superclaude/cli/issue_watch/record.py:1269`) under the store's lock, the same wait `_rate_stop` records (`src/superclaude/cli/issue_watch/cycle.py:1189`), write a rate-limited line and make no further GitHub call in this run; the notes for the remaining approvals are still written. When the lock cannot be taken, write the line only.
- The body of the loop for one approval is wrapped so that any exception there becomes one failed line with that issue number and the loop goes on (review finding M9). Nothing of the exception but its class name is ever printed, and no crash record of the cycle (`audit.stderr_fallback` with `cycle_crashed`) is written for it, because the process still ends with the cycle's own exit code.

Every GitHub call of the step (each page of a read, and the post) takes its timeout from `timeout_for`.

The lines are audit lines of kind "warning", which may carry an issue number, with four new reasons added to `REASON_TABLE` in `src/superclaude/cli/issue_watch/audit.py` (`:28`, "warning" rows near `:121-127`): notice sent, notice failed, notice rate-limited and note failed, each with exit code 0 and no GitHub text. Update every test or data file that pins the reason table (search `tests/issue_watch/` and `src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json` for `edited_after_approval`).

In `src/superclaude/cli/issue_watch/cli.py`, `once_command` (`:133-157`) calls `send_due` after `cycle.run_cycle` has returned and before the `cycle:` and `exit:` lines are printed, only when the run is not a dry run and the result holds a cancelled approval. The cycle's exit code does not gate the step (finding of the Augment review of pull request 1797): a cycle that found a cancelled approval and ended nonzero for another issue, for example after a failed launch, still makes both notices; after a rate-limit stop the stored wait keeps the comment half silent and only the note is written. `once_command` creates one `cycle.Deadline` (240 s, `src/superclaude/cli/issue_watch/cycle.py:868`) before `cycle.run_cycle` and gives the step a `timeout_for` that returns `deadline.timeout_for(cycle.GH_TIMEOUT_S)`, so cycle and notices together end by 240 s, inside the 255 s after which the sweep over all repositories kills the command (`CHILD_TIMEOUT_S`, `src/superclaude/cli/issue_watch/dispatch.py:55`). If `run_cycle` creates its own deadline today, pass the one deadline in by the smallest change that keeps its other callers and tests working. A failure of the step never changes the command's printed lines or exit code: the call is wrapped, and an exception that escapes the loop prints one line with the exception's class name to the error stream and nothing else. Add `notice` to the siblings of `cli` in `tests/issue_watch/test_module_boundaries.py` (`:105-119`).

The skip itself is unchanged: the same `edited_after_approval` decision line, the same "examined" stamp and the same exit code, all written by the cycle before the step starts.

Tests. In `tests/issue_watch/test_cycle.py`: a cycle with a cancelled approval returns that issue and event id in the result and runs exactly the commands it ran before this change; the retry re-check returns none. In `tests/issue_watch/test_notice.py`: the first run posts exactly one notice and writes one note row; a second run with the marker present posts none and leaves the row's time unchanged; a fresh approval (a new event id) cancelled again after an older notice gets one new notice and replaces the row; a set off switch posts none and still writes the note; a stored wait in the future makes no GitHub call and still writes the note; a newer `Approved` set event than the cancelled one posts none; a clearing of the field newer than the cancelled set event posts none (re-review finding N2); a failed approval read posts none and writes the failed line; a rate-limited read sets the wait, makes no further GitHub call and still writes the notes of the remaining approvals; a failed post writes the failed line and a later run posts; a failed note write writes the note failed line and the comment is still posted; an exception raised for the first of two approvals writes one failed line with the first issue number and the second approval still gets both notices (review finding M9). In `tests/issue_watch/test_cli.py`: `once --dry-run` never calls the step; `once` with a cancelled approval calls it once and prints the same `cycle:` and `exit:` lines as before; `once` whose cycle ends with a nonzero exit code and a cancelled approval still calls the step and exits with the cycle's code; an exception in the step leaves those lines and the exit code unchanged and writes no `cycle_crashed` record; with a fake clock that the fake cycle advances by 230 s, the step is given a timeout of at most 10 s, and with 240 s no call is made, which fails if the 240 s limit were started after the cycle (re-review finding N3). Teach `tests/issue_watch/conftest.py` the notice read and post only for the tests that run the step, so its rule that an unexpected GitHub call fails the test stays in force for cycles. Extend `tests/issue_watch/test_audit.py` for the four new reasons.

Covers: REQ-775003

Acceptance criteria:
- With a fake runner, an approved issue that got a comment from another login after approval produces exactly one POST to that issue's comments and exactly one row in `approval-cancelled.json` across three consecutive `once` runs, and the decision line of each cycle is still `edited_after_approval` with exit code 0.
- No cycle runs a write: `uv run pytest tests/issue_watch/test_security_invariants.py -q` passes with `test_every_argv_of_the_cycle_is_an_allowed_form` and `classify_argv` unchanged in the changes of this task, and `cycle.py`, `github.py` and `cli.py` contain no write sign.
- A dry run makes no POST, no notice read and no note write.
- A cycle that ends nonzero with a cancelled approval still makes both notices, and the command exits with the cycle's code (covered by a test).
- An approval given again, or an `Approved` field cleared, before the step reads the field events gets no POST (each covered by a test).
- A rate-limit reply to a notice read or post leaves `next_permitted_at` set one hour ahead in the store, and the step makes no further GitHub call; during a stored wait no GitHub call is made at all (each covered by a test).
- A set off switch means no POST (covered by a test).
- Every GitHub call of the step gets a timeout no longer than the time left of the one 240 s limit that started before the cycle, and with no time left none is made (covered by the fake-clock test).
- A failure of one half does not stop the other: a failed post still leaves the note, and a failed note write still lets the comment go out (each covered by a test).
- A failed post, a failed note write or an exception in the step does not change the command's exit code, its printed lines or the cycle's decision line; the audit log holds the failed reason with the issue number only.
- `unchanged_since` and its call in `src/superclaude/cli/issue_pipeline/claim_status.py` are untouched; `uv run pytest tests/issue_watch/test_predicates.py tests/issue_pipeline/test_claim_status.py -q` passes.
- `uv run pytest tests/issue_watch/test_cycle.py tests/issue_watch/test_notice.py tests/issue_watch/test_cli.py tests/issue_watch/test_audit.py tests/issue_watch/test_module_boundaries.py tests/issue_watch/test_no_text.py tests/issue_watch/test_no_shell.py -q` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/issue_watch/cli.py:137

## Phase 4: The row the coordinator reads

## Task 4: List each noted cancelled approval as a report row of the pending list and tell the coordinator what to do with it

Depends on: Task 2

In `src/superclaude/cli/issue_pipeline/discover.py`: add the closed word `approval-cancelled` to `REPORT_WORDS` (`:48-56`, eight words afterwards) and update the comment under it. In `build` (`:443`), after the store was read, call `notice.read_cancelled` (import `notice` beside the watcher modules already imported at `:35`) with the state directory and the current UTC time, and add one `report` row per note: `{"issue": <n>, "word": "approval-cancelled", "approval_event_id": <id>, "noted_at": "<UTC time in the store's format>"}`. A note is left out when the store holds an entry for that issue in state `pending`, `launched` or `claimed` whose `approval_event_id` differs from the note's: work was started on a newer approval, so the cancelled one no longer matters. The rows join the existing `report` list, sorted by `_report_key` (`:439`), and count in `counts.report`. A failure to read the notes file adds no row and never refuses the listing. `discover.py` still only reads: it calls no writer and passes no write flag (`tests/issue_pipeline/test_discover.py:873-927`).

`pending_list_command` (`src/superclaude/cli/issue_pipeline/cli.py:1059-1123`) needs no new option; its help text and docstring gain one sentence that the `report` rows also name approvals the watcher found cancelled.

In `src/superclaude/core/WORKER-CONTRACT.md`, in the "Issue pipeline duties" section next to the Wake order (`:498`), add the duty for this row in plain sentences: a `report` row with the word `approval-cancelled` means the watcher found that the approval with that event id no longer counts because the issue was edited or commented on afterwards; the coordinator tells the owner once per issue and event id, records in the run note that it did, and never repeats it for the same pair; the message to the owner holds the issue number, the fixed sentence that the approval no longer counts and the watcher will not start work on it, and the fixed steps (finish all edits, clear the `Approved` field, wait a few seconds, set it to `Yes` as one of the approvers), plus the remark that the approval may have been given again since `noted_at`; it holds no issue text; the row starts nothing, authorizes nothing and needs no grant; the coordinator writes nothing to the issue for it (the watcher's own comment is the notice on the issue). Use installed paths only in that text; add no path under `src/superclaude/`.

Tests. In `tests/issue_pipeline/test_discover.py`: update `test_the_closed_report_words_are_seven_and_every_row_uses_one` to eight words and the new set, keeping its second half true; a notes file with one row gives one `approval-cancelled` row with the event id and time; an issue with no store entry is listed (a cancelled approval usually never launched); an entry in state `claimed` with a different event id hides the row and one with the same event id does not; a malformed notes file, a row older than 14 days and a non-numeric key give no row and no refusal; `build` changes nothing on disk. In `tests/issue_pipeline/test_pending_list_cli.py`: the row shape check (`:38-48`) allows the two extra keys only for the word `approval-cancelled`, and one case prints such a row and exits 0. In `tests/skills/test_worker_contract.py`: add one check that the contract names `approval-cancelled`, "once per issue and event id" and the steps, and update any pinned text this edit changes.

Covers: REQ-775003

Acceptance criteria:
- With a notes file written by `notice.remember_cancelled` for issue 7 and event id 42, `superclaude issue-pipeline pending-list` (run through the test runner of `tests/issue_pipeline/test_pending_list_cli.py`) prints a `report` row for issue 7 with the word `approval-cancelled`, `approval_event_id` 42 and a `noted_at` time, and exits 0.
- The listing works when no coordinator runs and when the notes file is missing: the row waits in the file until a listing is read, and a missing file gives the same output as before this change (covered by a test that compares two builds).
- `REPORT_WORDS` holds eight words, every `report` row still uses one of them, and no row carries text from GitHub or from a file body: the three values are checked integers and a re-formatted time.
- `discover.py` passes its own read-only test unchanged in what it forbids (`test_the_module_imports_no_process_or_network_and_calls_no_writer`).
- `src/superclaude/core/WORKER-CONTRACT.md` states the duty as described, and `grep -n 'src/superclaude' src/superclaude/core/WORKER-CONTRACT.md` shows no new hit from this task.
- `uv run pytest tests/issue_pipeline/test_discover.py tests/issue_pipeline/test_pending_list_cli.py tests/skills/test_worker_contract.py -q` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/issue_pipeline/cli.py:1092

## Phase 5: Guide and design text for both notices

## Task 5: Describe both notices and their limits in the guide and the design

Depends on: Task 3, Task 4

In `docs/designs/issue-watcher-setup.md`, adding to the wording merged by pull request 1797 without contradicting it:
- next to the approval rule near line 360, state that the watcher makes exactly one kind of GitHub write besides the label its setup creates: the approval-cancelled notice comment, posted by a separate step after the cycle, once per cancelled approval, with fixed wording, never in a dry run, never while the watcher is switched off and never during a rate-limit wait, agreed by the owner (quote and date from `./artifacts/t1-owner-decisions.md`). State next to it that the same step writes a note in the state directory (`approval-cancelled.json`) which `superclaude issue-pipeline pending-list` shows as a `report` row with the word `approval-cancelled`, and that the coordinator tells the owner once per issue and event id;
- in the reason table near line 575, add the four new audit reasons from Task 3 with the names `REASON_TABLE` uses, and say on the `edited_after_approval` row that the approver is told by a comment on the issue and through the coordinator;
- in the bullet near line 894 and the risk row R17 near line 1006, say that the issue now carries a notice with the steps to approve again, and state the limits plainly, one sentence each: a comment posted under the approver's own account may not send that person a GitHub notification, which is why the coordinator is told too; the coordinator row is read only when a coordinator wakes, so with no coordinator running it waits in the file; the row is state, kept for 14 days, and the coordinator tells the owner once, so an approval given again since the note still appears in that one telling; both notices are made on the first run that reaches the cancel rule for the issue, which waits while the daily launch limit is reached; the notice is also made on an issue where approving again starts nothing by itself (an issue in Backlog, In progress, In review or Done, off the board, or Ready with no Pipeline level), because the cancel rule runs before those checks, and its wording says "if the issue should still be worked on" for that reason (review finding M11); a run with too little time left, for example after a slow launch, posts nothing and leaves the comment to a later run; during a rate-limit wait only the note is written; a failed comment is tried again on each later run that reaches the rule, with one failed line per try; two machines running the watcher under one login can both post, and so can two runs that overlap on one machine (for example a manual `once` beside a scheduled one), because `once` takes no all-repository lock and the store lock is released when the cycle returns; an approval given in the seconds between the last approval read and the post still gets the comment; nothing is sent at the retry re-check;
- in the same place, tell the operator that the first runs after this change post one notice comment, and list one coordinator row, for every issue whose approval is already cancelled, in every repository the watcher serves, and that a posted comment cannot be taken back;
- correct the sentence near line 310 that says the watcher never writes to GitHub at all, so that it no longer denies the notice comment;
- correct the call count for a busy run near line 893 so that it includes the notice step's calls per cancelled approval (one or more pages of the marker read, one read of the field events, at most one post), all inside the same 240 s (review finding M10).

In `docs/designs/issue-watcher.md`: correct the statement at line 76 that the watcher makes no GitHub write (the cycle makes none; the notice step makes the one write named above); add `notice` to the import table near lines 246-257 with the siblings from Task 2 and as a sibling of `cli`; correct the sentence near line 1002 that only two modules may write to GitHub, naming `issue_watch/notice.py` as the third; and correct the worst-case sentence near line 676 so that it says the notice step uses what is left of the same 240 s and makes no call when nothing is left (review finding M10). Where a design file that describes `pending-list` lists its closed `report` words (search `docs/designs/` and `docs/user-guide/cli-groups.md` for `worktree-too-large`), add `approval-cancelled` there.

Covers: REQ-775003, REQ-775002

Acceptance criteria:
- The guide names the notice comment as the only GitHub write besides the setup's label, made after the cycle, with the owner's quoted agreement and its date, and names the coordinator row and who tells the owner.
- The three guide places merged by pull request 1797 (near lines 360, 575 and 894) still state what cancels an approval, the own-login exception and the steps to approve again, word for word as merged except for the added sentences, and still say that clearing the `Approved` field does not stop a session that was already started.
- The reason table lists the four new audit reasons with the same names as `REASON_TABLE` in `src/superclaude/cli/issue_watch/audit.py`.
- The guide states each limit listed above and the first-runs effect in every repository the watcher serves.
- `docs/designs/issue-watcher.md` no longer says the watcher makes no GitHub write or that only two modules may write to GitHub, its import table matches the rules in `tests/issue_watch/test_module_boundaries.py` for `notice` and `cli`, and its worst-case sentence and the guide's call count include the notice step.
- Every place found by the search for `worktree-too-large` in `docs/designs/` and `docs/user-guide/cli-groups.md` that lists the closed `report` words also lists `approval-cancelled`.
- The changes of this task touch only files under `docs/`; `uv run pytest tests/docs -q` passes.
