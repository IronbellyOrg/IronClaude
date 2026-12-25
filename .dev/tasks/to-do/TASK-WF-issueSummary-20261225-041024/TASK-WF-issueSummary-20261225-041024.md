---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261225-041024
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Tell the approver when a later comment or edit cancels an approval (issue 775)

Source: ./source.md
Goal: When the issue watcher (the scheduled job that starts work on approved issues) stops accepting an approval because the issue was commented on or edited afterwards, the approver is told once per cancelled approval (two runs that overlap can post twice, a limit the guide states: review finding M7), in the place the owner agreed, with the steps to approve again. The notice goes out on the first watcher run that reaches the cancel rule for that issue, which can be later than the cancellation. The guide and the issue forms say plainly what cancels an approval. The cancel rule itself does not change.

## Constraints

- Four questions were put to the coordinator as asks on 2026-12-25. Q1 (msg_41d5cc650075): where the approver is told. Q2 (msg_5f94554fafa9): whether approving again in one step is built now or later. Q3 (msg_0acc607ed0b4): whether comments from the watcher's own login stay exempt from cancelling. Q4 (msg_1c3a6748df52): whether the plain wording part is taken, in which order, and on which of the three issue forms.
- Answers on record when this plan was written (coordinator message msg_47f4152ee1cf, quoted in ./source.md): Q2 "Later, with issue 776" and Q3 "Keep exempt", both given by the Decide tool and labelled "not an owner decision". Q1 and Q4 had no answer. The coordinator's direction for Q1: "Wait for the owner and build no GitHub write. Prepare the wording and the guide text."
- An answer has one of two standings. "Owner" means the owner's own words, quoted. "Decide" means an answer from the Decide tool or the coordinator. Work that changes no behaviour and writes nothing to GitHub (Task 2) may proceed on a Decide answer. Any GitHub write (Tasks 3 to 5) needs an Owner answer to Q1 that names the issue comment and agrees to the write; nothing else counts. That answer counts only when it answers a message that states the first-batch effect: the first live runs post one notice on every issue whose approval is already cancelled. The Q1 message already sent (msg_41d5cc650075) does not state it, so a yes to that message does not count (review finding M5).
- This plan builds the notice for one Q1 answer only: the issue comment alone. If the Q1 answer includes the coordinator message (alone or together with the comment), no part of Tasks 3 to 5 starts: the executor stops after Task 2 and reports that the plan must be revised to add the coordinator message, because no channel from the watcher to the coordinator exists today and its design is not in this plan. If Q2 is answered "now" or Q3 "remove the exemption", the executor stops after Task 1 and reports the same.
- The watcher cycle stays read-only. `src/superclaude/cli/issue_watch/cycle.py` and `src/superclaude/cli/issue_watch/github.py` gain no write, the cycle runs no new command, and the tests that check every command of a cycle (`tests/issue_watch/test_security_invariants.py:292-308` and `:757-771`) pass unchanged. The one new write lives in its own module and runs after the cycle has ended.
- The cancel rule stays as it is: `unchanged_since` in `src/superclaude/cli/issue_watch/predicates.py` keeps its signature and return value, and its three call sites (`src/superclaude/cli/issue_watch/cycle.py:1745`, `:1915`, `src/superclaude/cli/issue_pipeline/claim_status.py:173`) keep working unchanged.
- The part "only approvers' comments cancel" waits for issue 722 and is not built here.
- No text taken from GitHub (title, body, comment text, logins) may reach the watcher's output, its audit log or the notice. The notice wording is a fixed constant; the only value from GitHub in the comment is the approval's numeric event id inside the hidden marker.
- No entry for one single project is added to the issue watcher (owner, 2026-12-23: "under no circumstances are we adding individual projects to this specific project").
- Tests use fake runners and fake responses only. No task writes to a live GitHub repository.
- Each task runs only the tests it names. After the last task that runs, and before any commit, `make test`, `make lint` and `make verify-sync` run once and must pass.
- Base branch is `integration`.

## Phase 1: Decisions on record

## Task 1: Record the answers to the four questions, with who gave each

Write `./artifacts/t1-owner-decisions.md`. For each of Q1 to Q4 (see Constraints) it holds: the question, the ask message id, the answer quoted word for word, its standing (Owner, Decide, or none), who gave it, the date and the channel. Below that, one line per part of the issue saying whether it is taken and in which order: plain wording (per Q4), notice (per Q1), one-step re-approval (per Q2), approver-only cancel (waits for issue 722). A last line, `Owner confirmation:`, lists the questions whose standing is not Owner.

Stop-and-ask point: read the replies with the session's own message check. A question with no reply is never guessed; ask again only by resuming the same message id. The one exception is Q1: when no message stating the first-batch effect (see Constraints) has been sent, send one new Q1 message that states it, and resume that one afterwards (review finding M5). Then apply these rules:
- Q4 with no answer, or answered "No wording change": Task 2 changes neither the guide's rule text nor the issue forms; it adds only the two follow-up rows.
- Q1 with no Owner answer, or an Owner answer without agreement to the GitHub write, or one given to a message that does not state the first-batch effect (review finding M5): Tasks 3 to 5 do not start. The run reports them as waiting for the owner.
- An answer outside the branch this plan builds (see Constraints): stop as stated there.

Covers: REQ-775001

Acceptance criteria:
- `./artifacts/t1-owner-decisions.md` exists and holds, for each of the four questions, the ask message id, the quoted answer or the word "none", its standing, its author, its date and its channel. No answer is marked assumed.
- The record states which parts are taken, in which order, whether the own-login exemption stays, and who is told where, each with its standing.
- The `Owner confirmation:` line names every question not answered by the owner himself. While it names any, the record says in one sentence that the owner's recording of the choices is still open, and the pull request text must say the same.
- When Q1 names the issue comment with standing Owner, the record quotes the owner's own words agreeing to the write. It also holds the id of the message those words answer and, when that message states the first-batch effect, quotes the sentence stating it; otherwise it says that the message does not state it and that Q1 does not count yet (review finding M5) (re-review finding N1).
- `git status --short` shows no entry outside this package that was not already there when this task started (review finding M1).

## Phase 2: Plain wording of the rule

## Task 2: State in the guide and the issue forms what cancels an approval and how to approve again

Depends on: Task 1

Change wording only; no behaviour changes. Runs on an Owner or Decide answer to Q3 and Q4; the rules of Task 1 say what is left out when Q4 has no answer or declines the wording.

In `docs/designs/issue-watcher-setup.md`, make the three existing places agree and read plainly: the approval rule near line 360, the reason table row for `edited_after_approval` near line 575, and the "Leave an approved issue alone" bullet near line 894. Each says the same three things in everyday words: what cancels an approval (an edit to the title or body, or a new comment, or a later edit to a comment, where the comment was written by an account other than the watcher's own login, in each case at or after the approval time; who wrote the comment decides, not who edited it (review finding M2)); that a comment from the watcher's own login does not cancel it and does not stop the work, while clearing the `Approved` field does (Q3 answer); and how to approve again (finish all edits, clear the `Approved` field, wait a few seconds, set it to `Yes` as one of the approvers).

In the issue forms Q4 names (`.github/ISSUE_TEMPLATE/feature_request.yml`, `.github/ISSUE_TEMPLATE/other.yml` and, when Q4 says all three, `.github/ISSUE_TEMPLATE/bug_report.yml`), add to the opening `markdown` block one short paragraph for people who approve issues. It says (cancel rule as in review finding M2): after an issue is approved, an edit to its title or body cancels the approval, and so does a new comment, or a later edit to a comment, where the comment was written by an account other than the one the automation runs as; comments written by that account do not, whoever edits them later; to approve again, clear the `Approved` field, wait a few seconds and set it to `Yes`. Keep each file valid YAML and keep every existing field id.

In the follow-up table of `docs/designs/issue-watcher-setup.md` near line 1034, add two rows whatever Q4 says: approving again in one step (not built here, Q2 answer; issue 776 covers the approval skill) and "only approvers' comments cancel" (waits for issue 722). Each row says what stays true until then: the approver clears and sets the `Approved` field by hand, and any comment from another login still cancels an approval, while body and title edits always do.

Covers: REQ-775002, REQ-775004, REQ-775005

Acceptance criteria:
- When Q4 takes the wording: the three guide places name the same cancel triggers, the own-login exception and the same steps to approve again, with no contradiction between them; and each issue form Q4 names parses as YAML (`uv run python -c "import yaml,sys; [yaml.safe_load(open(p)) for p in sys.argv[1:]]" <the files>`), keeps its existing `id` values, and its opening text holds all three statements: what cancels, the own-account exception, and the steps to approve again. Each guide place and each form also says that a new comment, or a later edit to a comment, cancels only when the comment was written by an account other than the watcher's, whoever makes the edit (`src/superclaude/cli/issue_watch/predicates.py:442-444`) (review finding M2).
- When Q4 has no answer or declines the wording: the guide's three rule places and all issue forms are unchanged (`git diff --stat` shows no form file).
- The follow-up table holds one row for one-step re-approval and one row for approver-only cancel, each naming the issue it waits for and the manual step that applies meanwhile; neither is described as delivered.
- `git diff --stat` for this task lists only `docs/designs/issue-watcher-setup.md` and the issue forms Q4 names; no file under `src/` or `tests/` changes.
- `uv run pytest tests/issue_watch/test_predicates.py -q` passes unchanged, showing the rule's behaviour is the same.

## Phase 3: One narrow notice module

## Task 3: Add the module that reads for an existing notice and posts one

Depends on: Task 1

Runs only when `./artifacts/t1-owner-decisions.md` records Q1 as the issue comment alone, standing Owner, with the owner's quoted yes to the write, given to a message that states the first-batch effect (review finding M5).

Create `src/superclaude/cli/issue_watch/notice.py`. It imports only the siblings `runner`, `github`, `predicates`, `record` and `audit`. It holds:
- a marker builder: a hidden HTML comment in the style of `ADVANCE_MARKER_PREFIX` (`src/superclaude/cli/issue_watch/predicates.py:17`) that carries the approval's numeric event id (`approval_event_id` of `ApprovalResult`, `src/superclaude/cli/issue_watch/predicates.py:198-207`), so each approval has its own marker;
- the fixed notice text as one constant: the approval no longer counts because the issue was edited or commented on at or after the approval time; the watcher will not start work; to continue, finish all edits, then clear the `Approved` field, wait a few seconds and set it to `Yes` as one of the approvers; an approval given after this comment appeared counts. It carries no title, body, comment text or login;
- a read that answers "has the watcher's own login already posted the marker of this approval on this issue", built on `argv_comments` with that marker (`src/superclaude/cli/issue_watch/github.py:336-341`) through the same paged read `advance_marker_comments` uses (`src/superclaude/cli/issue_watch/github.py:1485-1508`), with its own `CallBudget`. A comment counts only when its `marker` flag is set and its `login` equals the own login passed in;
- a post: one `gh api --method POST repos/<owner>/<name>/issues/<n>/comments` call with an argument list (no shell), the body field holding the constant plus the marker, and `--jq .id` so the reply carries no text (`tests/issue_watch/test_no_text.py:157-181` reports a REST path without `--jq`). It follows the existing comment write at `src/superclaude/cli/issue_pipeline/complete.py:446-457`. It returns one of three plain values, sent, failed or rate-limited, and never raises. It tells a rate-limit reply from another failure with the same classification `github.py` applies to a REST reply; if that code is private to `github.py`, expose it by the smallest change there instead of copying it.

Add `tests/issue_watch/test_notice.py` with a fake runner: the read's argument list is a GET of the issue's comments with the marker projection and passes `text_requests` of `tests/issue_watch/test_no_text.py` with no finding; a marker comment from another login does not count; the post's argument list is exactly the one POST described above for the configured repository and also passes `text_requests`; the body equals the constant plus the marker of the given event id; a failed or timed-out post returns failed; a rate-limit reply returns rate-limited; nothing raises.

In `tests/issue_watch/test_security_invariants.py:1179-1196`, add `notice.py` to `_WRITER_MODULES`, assert that `notice.py` contains exactly one write sign, and keep the assertions that `github.py` and `cycle.py` are not writers; add `cli.py` to those read-only names. In `tests/issue_watch/test_module_boundaries.py:57-71`, add a rule for `notice` with exactly the five siblings above, and leave the rule for `cycle` unchanged.

Covers: REQ-775003

Acceptance criteria:
- `src/superclaude/cli/issue_watch/notice.py` is the only new place in `issue_watch` or `issue_pipeline` that can write to GitHub; `github.py`, `cycle.py` and `cli.py` contain no write sign, proven by `uv run pytest tests/issue_watch/test_security_invariants.py -q`.
- The notice text is a constant with no interpolated GitHub text; the only variable parts of the post are the repository, the issue number and the approval event id in the marker.
- `uv run pytest tests/issue_watch/test_notice.py tests/issue_watch/test_no_text.py tests/issue_watch/test_no_shell.py tests/issue_watch/test_module_boundaries.py -q` passes, and the rule for `cycle` in `tests/issue_watch/test_module_boundaries.py` is unchanged in `git diff`.
- A failed post returns failed and a rate-limit reply returns rate-limited; neither raises (each covered by a test).
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:137

## Phase 4: The notice step after the cycle

## Task 4: Report cancelled approvals from the cycle and send the notice after it ends

Depends on: Task 3

In `src/superclaude/cli/issue_watch/cycle.py`: give `CycleResult` (`:916-927`) one new field with an empty default, the cancelled approvals of this cycle, each an issue number with its approval event id, and one field for the own login the cycle already holds. Fill the first at the candidate skip site only (`:1745-1752`, when `why` is `edited_after_approval`, just before `raise _Skip(why)`). The cycle runs no new command and imports nothing new. The retry re-check (`:1914-1923`) reports nothing: there the dispatch entry is closed for good (`:2168-2170`), so the steps in the notice would restart nothing, and that path is off while `launch.AUTO_RETRY_ALLOWED` is False (`src/superclaude/cli/issue_watch/launch.py:135`). The own login is never printed and never written to the audit log.

In `src/superclaude/cli/issue_watch/notice.py`, add the step `send_due`. It takes a `timeout_for`, and every GitHub call of the step (each page of a read, and the post) takes its timeout from it; when it returns None (a typed read then answers `budget_exhausted`), no further call starts and the step ends with no line, so a later run tries again (review finding M4). For each cancelled approval of the result, in order:
- re-check the watcher's off switch (`store.disabled()`, as the launch path does at `src/superclaude/cli/issue_watch/cycle.py:1928-1929`) and end the step when it is set;
- run the read of Task 3; when the marker of this approval is already there, do nothing for it;
- when the read fails for a reason other than a rate limit, write a failed line and go on to the next approval;
- otherwise read the `Approved` field events again (`github.approval_events`, `src/superclaude/cli/issue_watch/github.py:1565-1591`) and go on only when the newest set event (by time, then id) still has the cancelled event id; a newer one is a fresh approval, so nothing is posted. Only ids are compared, so the step needs no approver list and imports nothing from `cycle`. When this read fails for a reason other than a rate limit, post nothing, write a failed line and go on; a later run tries again (review finding M6);
- otherwise post once and write a sent or failed line;
- when either read or the post answers rate-limited (review finding M6): record the hour's wait in the store with `record.set_next_permitted` (`src/superclaude/cli/issue_watch/record.py:1269`) under the store's lock, the same wait `_rate_stop` records (`src/superclaude/cli/issue_watch/cycle.py:1189-1194`), write a rate-limited line and end the step with no further call. When the lock cannot be taken, write the line only.

The lines are audit lines of kind "warning", which may carry an issue number (`src/superclaude/cli/issue_watch/audit.py:396-400`), with three new reasons added to `REASON_TABLE` in `src/superclaude/cli/issue_watch/audit.py` (sent, failed, rate-limited), each with exit code 0 and no GitHub text. Update every test or data file that pins the reason table (search `tests/issue_watch/` and `src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json` for `edited_after_approval`).

In `src/superclaude/cli/issue_watch/cli.py`, `once_command` (`:133-150`) calls `send_due` after `cycle.run_cycle` returns, only when the run is not a dry run, the result's exit code is 0 and the result holds a cancelled approval. It creates one `cycle.Deadline` (240 s, `src/superclaude/cli/issue_watch/cycle.py:868-893`) before `cycle.run_cycle` and gives the step a `timeout_for` that returns `deadline.timeout_for(cycle.GH_TIMEOUT_S)`, so cycle and notices together end by 240 s, inside the 255 s after which the sweep over all repositories kills the command (`src/superclaude/cli/issue_watch/dispatch.py:55`, `:333`) (review finding M4). A failure inside the step never changes the command's printed reason or exit code: any exception is caught there and reported like the crash line of the cycle, by class name only. Add `notice` to the siblings of `cli` in `tests/issue_watch/test_module_boundaries.py:105-118`.

The skip itself is unchanged: the same `edited_after_approval` decision line, the same "examined" stamp and the same exit code, all written by the cycle before the step starts.

Tests. In `tests/issue_watch/test_cycle.py`: a cycle with a cancelled approval returns that issue and event id in the result and runs exactly the commands it ran before this change; the retry re-check returns none. In `tests/issue_watch/test_notice.py`: first run posts exactly one notice; a second run with the marker present posts none; a fresh approval (a new event id) cancelled again after an older notice gets one new notice; a set off switch posts none; a newer `Approved` set event than the cancelled one posts none, a failed approval read posts none and writes the failed line, and a rate-limited one sets the wait (review finding M6); a failed post writes the failed line and a later run posts; a rate-limit reply sets the wait in the store, writes the rate-limited line and makes no further call for the remaining approvals. In `tests/issue_watch/test_cli.py`: `once --dry-run` never calls the step; `once` with a cancelled approval calls it once and prints the same `cycle:` and `exit:` lines as before; an exception in the step leaves those lines and the exit code unchanged. Teach `tests/issue_watch/conftest.py` the notice read and post only for the tests that run the step, so its rule that an unexpected GitHub call fails the test (`:1216-1220`) stays in force for cycles. Extend `tests/issue_watch/test_audit.py` for the three new reasons.

Covers: REQ-775003

Acceptance criteria:
- With a fake runner, an approved issue that got a comment from another login after approval produces exactly one POST to that issue's comments across three consecutive `once` runs, and the decision line of each cycle is still `edited_after_approval` with exit code 0.
- No cycle runs a write: `uv run pytest tests/issue_watch/test_security_invariants.py -q` passes with `test_every_argv_of_the_cycle_is_an_allowed_form` and `classify_argv` unchanged in `git diff`, and `cycle.py`, `github.py` and `cli.py` contain no write sign.
- A dry run makes no POST and no notice read.
- An approval given again before the step reads the field events gets no POST (covered by a test) (review finding M6).
- A rate-limit reply to the notice read or post leaves `next_permitted_at` set one hour ahead in the store, and the step makes no further call (covered by a test).
- A set off switch means no POST (covered by a test).
- Every call of the step gets a timeout no longer than the time left, and with no time left none is made (covered by a test) (review finding M4).
- A failed post or an exception in the step does not change the command's exit code, its printed lines or the cycle's decision line; the audit log holds the failed reason with the issue number only.
- `unchanged_since` and its call in `src/superclaude/cli/issue_pipeline/claim_status.py:173` are untouched; `uv run pytest tests/issue_watch/test_predicates.py tests/issue_pipeline -q` passes.
- `uv run pytest tests/issue_watch/test_cycle.py tests/issue_watch/test_notice.py tests/issue_watch/test_cli.py tests/issue_watch/test_audit.py tests/issue_watch/test_module_boundaries.py tests/issue_watch/test_no_text.py tests/issue_watch/test_no_shell.py -q` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/issue_watch/cli.py:137

## Phase 5: Guide and design text for the notice

## Task 5: Describe the notice and its limits in the guide and the design

Depends on: Task 4

In `docs/designs/issue-watcher-setup.md`:
- next to the approval rule near line 360, state that the watcher makes exactly one kind of GitHub write besides the label its setup creates: the approval-cancelled notice comment, posted by a separate step after the cycle, once per cancelled approval, with fixed wording, never in a dry run and never while the watcher is switched off, agreed by the owner (quote and date from `./artifacts/t1-owner-decisions.md`);
- in the reason table near line 575, add the three new audit reasons from Task 4 and say on the `edited_after_approval` row that the approver is told by a comment on the issue;
- in the bullet near line 894 and the risk row R17 near line 1006, say that the issue now carries a notice with the steps to approve again, and state its limits plainly: a comment posted under the approver's own account may not send that person a GitHub notification; the notice goes out on the first run that reaches the cancel rule for the issue, which waits while the daily launch limit is reached; a run with too little time left, for example after a slow launch, sends nothing and leaves it to a later run (review finding M4); a failed notice is tried again on each later run that reaches the rule, with one failed line per try; two machines running the watcher under one login can both post; so can two runs that overlap on one machine (for example a manual `once` beside a scheduled one), because `once` takes no all-repository lock and the store lock is released when the cycle returns (review finding M7); a new approval given in the seconds between the last approval read and the post still gets the notice (review finding M6); no notice is sent at the retry re-check;
- in the same place, tell the operator that the first runs after this change post one notice on every issue whose approval is already cancelled.
- correct the sentence near line 310 that says the watcher never writes to GitHub at all, so that it no longer denies the notice comment (review finding M3).

In `docs/designs/issue-watcher.md`: correct the statement at line 76 that the watcher makes no GitHub write (the cycle makes none; the notice step makes the one write named above) and add `notice` to the import table at lines 246-257 with the siblings from Task 3 and as a sibling of `cli`. Also correct the sentence near line 1002 that only two modules may write to GitHub, naming `issue_watch/notice.py` as the third (review finding M3).

Covers: REQ-775003

Acceptance criteria:
- The guide names the notice comment as the only GitHub write besides the setup's label, made after the cycle, with the owner's quoted agreement and its date.
- The reason table lists the three new audit reasons with the same names as `REASON_TABLE` in `src/superclaude/cli/issue_watch/audit.py`.
- The guide states each limit listed above and the first-runs effect.
- `docs/designs/issue-watcher.md` no longer says the watcher makes no GitHub write, and its import table matches the rules in `tests/issue_watch/test_module_boundaries.py` for `notice` and `cli`.
- The guide no longer says the watcher never writes to GitHub at all, and `docs/designs/issue-watcher.md` no longer says only two modules may write to GitHub (review finding M3).
- `git diff --stat` for this task lists only `docs/designs/issue-watcher-setup.md` and `docs/designs/issue-watcher.md`.
