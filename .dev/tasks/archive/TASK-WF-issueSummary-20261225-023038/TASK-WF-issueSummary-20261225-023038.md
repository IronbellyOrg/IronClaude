---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261225-023038
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Tell the approver when a later comment or edit cancels an approval (issue 775)

Source: ./source.md
Goal: When the issue watcher (the scheduled job that starts work on approved issues) stops accepting an approval because the issue was commented on or edited afterwards, the approver is told once, in the place the owner agreed, with the steps to approve again; the runbook and the issue templates say plainly what cancels an approval. The cancel rule itself does not change.

## Constraints

- Three questions belong to the owner and had no answer when this plan was written: (Q1) where the notice appears; (Q2) whether approving again in one step is built in this issue now or later; (Q3) whether comments from the watcher's own login stay exempt from cancelling an approval. Each was sent to the coordinator as an ask on 2026-12-25 (message ids msg_41d5cc650075, msg_5f94554fafa9, msg_0acc607ed0b4). Task 1 is the stop-and-ask point for all three. No task after Task 1 may start, and no file outside this package may change, until Task 1 has recorded all three answers.
- This plan details one branch only: Q1 answered with a comment on the issue (alone or together with a coordinator message), Q2 answered "later", Q3 answered "stay exempt". That is the branch the worker recommended in the asks; it is not an answer. If a recorded answer differs (Q1 coordinator message only, Q2 "now", or Q3 "remove the exemption"), the executor stops after Task 1, changes nothing else and reports that the plan must be revised for that answer.
- The watcher makes no GitHub write without the owner's own yes. An answer from the Decide tool, the coordinator's own word or an agent's recommendation is not that yes. Tasks 3 and 4 need a recorded quote of the owner's own words agreeing to the comment write.
- The cancel rule stays as it is: `unchanged_since` in `src/superclaude/cli/issue_watch/predicates.py` keeps its signature and return value, and its three call sites (`src/superclaude/cli/issue_watch/cycle.py:1745`, `:1915`, `src/superclaude/cli/issue_pipeline/claim_status.py:173`) keep working unchanged.
- The part "only approvers' comments cancel" waits for issue 722 and is not built here.
- No text taken from GitHub (title, body, comment text, logins) may reach the watcher's output, its audit log or the notice. The notice wording is a fixed constant.
- No entry for one single project is added to the issue watcher (owner, 2026-12-23: "under no circumstances are we adding individual projects to this specific project").
- Tests use fake runners and fake responses only. No task writes to a live GitHub repository.
- Base branch is `integration`.

## Phase 1: Owner decisions recorded

## Task 1: Record the owner's three answers and stop if any is missing

Write `./artifacts/t1-owner-decisions.md`. For each of Q1, Q2 and Q3 (see Constraints) it holds: the question, the ask message id, the answer quoted word for word, who gave it, the date and the channel (the reply to the ask, or the owner's own chat message). It also states, for each part of the issue, whether it is taken now: plain wording (taken), notice (taken, in the place Q1 names), one-step re-approval (per Q2), approver-only cancel (waits for issue 722).

Stop-and-ask point: read the replies to the three asks with the session's own message check. If any of the three has no reply, do not guess and do not continue: ask again only by resuming the same message id, wait, and report blocked if no answer arrives. If Q1 names a comment on the issue, the record must also quote the owner's own words agreeing to that GitHub write; a reply that carries only a recommendation or the Decide tool's answer does not count, and the task then stops and asks for the owner's yes.

Covers: REQ-775001

Acceptance criteria:
- `./artifacts/t1-owner-decisions.md` exists and holds, for each of the three questions, the ask message id, the quoted answer, its author, its date and its channel; none of the three is empty or marked assumed.
- The record states which options are taken, in which order, whether the own-login exemption stays, and who is told where.
- When Q1 names a comment on the issue, the record quotes the owner's own words agreeing to the write; without that quote the task ends blocked and no later task starts.
- When an answer differs from the branch this plan details (see Constraints), the task ends by reporting that the plan must be revised, and `git status --short` shows no change outside this package.

## Phase 2: Plain wording of the rule

## Task 2: State in the runbook and the issue templates what cancels an approval and how to approve again

Depends on: Task 1

Change wording only; no behaviour changes.

In `docs/designs/issue-watcher-setup.md`, make the three existing places agree and read plainly: the approval rule near line 360, the reason table row for `edited_after_approval` near line 575, and the "Leave an approved issue alone" bullet near line 894. Each says the same three things in everyday words: what cancels an approval (an edit to the title or body, or a comment created or edited by anyone other than the watcher's own login, at or after the approval time), that comments from the watcher's own login do not cancel it (per the recorded Q3 answer), and how to approve again (clear the `Approved` field, wait a few seconds, set it to `Yes` as one of the approvers).

In `.github/ISSUE_TEMPLATE/feature_request.yml` and `.github/ISSUE_TEMPLATE/other.yml`, add to the existing opening `markdown` block one short paragraph for people who approve issues: after an issue is approved, an edit or a new comment cancels the approval, and it must be approved again. Keep each file valid YAML and keep every existing field id.

Covers: REQ-775002

Acceptance criteria:
- The three runbook places name the same cancel triggers, the own-login exception and the same steps to approve again, with no contradiction between them.
- Both template files parse as YAML, keep their existing `id` values, and their opening text says that an edit or comment after approval cancels it and that the issue must be approved again.
- `git diff --stat` for this task lists only those three files; no file under `src/` or `tests/` changes.
- `uv run pytest tests/issue_watch/test_predicates.py -q` passes unchanged, showing the rule's behaviour is the same.

## Phase 3: One narrow notice writer

## Task 3: Add the single function that posts the approval-cancelled notice comment

Depends on: Task 1

Runs only when `./artifacts/t1-owner-decisions.md` records Q1 as a comment on the issue and quotes the owner's yes to the write.

Create `src/superclaude/cli/issue_watch/notice.py`. It holds:
- a fixed marker prefix constant for the notice comment, in the style of `ADVANCE_MARKER_PREFIX` (`src/superclaude/cli/issue_watch/predicates.py:17`);
- the fixed notice text as one constant: the approval no longer counts because the issue was edited or commented on at or after the approval time; the watcher will not start work; to continue, finish all edits, then clear the `Approved` field, wait a few seconds and set it to `Yes` as one of the approvers. It carries no title, body, comment text or login;
- one function that posts that comment to one issue through the injected runner, following the existing comment write in `src/superclaude/cli/issue_pipeline/complete.py:446-459` (a `gh api --method POST repos/<owner>/<name>/issues/<n>/comments` call with an argument list, no shell), counting against the call budget the way the reads in `src/superclaude/cli/issue_watch/github.py` do, and returning a plain success or failure value without raising.

Add `tests/issue_watch/test_notice.py` with a fake runner: the argument list is exactly the one POST to the issue's comments path for the configured repository; the body equals the constant plus the marker; a failed or timed-out call returns failure and raises nothing; an exhausted budget makes no call.

In `tests/issue_watch/test_security_invariants.py:1179-1196`, add `notice.py` to `_WRITER_MODULES` and assert that `notice.py` contains exactly one write sign; keep the assertions that `github.py` and `cycle.py` stay read-only. If `tests/issue_watch/test_module_boundaries.py`, `tests/issue_watch/test_no_shell.py` or `tests/issue_watch/test_no_text.py` list the package's modules by name, add `notice.py` there under the same rules as its neighbours.

Covers: REQ-775003

Acceptance criteria:
- `src/superclaude/cli/issue_watch/notice.py` is the only new place in `issue_watch` or `issue_pipeline` that can write to GitHub; `github.py` and `cycle.py` still contain no write sign, proven by `uv run pytest tests/issue_watch/test_security_invariants.py -q`.
- The notice text is a constant with no interpolated GitHub text; the only variable parts of the call are the repository, the issue number and the marker.
- `uv run pytest tests/issue_watch/test_notice.py tests/issue_watch/test_no_text.py tests/issue_watch/test_no_shell.py tests/issue_watch/test_module_boundaries.py -q` passes.
- A failed post returns a failure value and never raises into the caller (covered by a test).
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:137

## Phase 4: The watcher sends the notice once

## Task 4: Post the notice once per cancelled approval at the two skip sites of the cycle

Depends on: Task 3

In `src/superclaude/cli/issue_watch/cycle.py`, add one private method on the cycle class and call it at the two places where the cancel rule fires: the candidate skip site (`:1742-1752`, just before `raise _Skip(why)` when `why` is `edited_after_approval`) and the retry re-check (`:1914-1923`, where it returns `edited_after_approval`). The method:
- does nothing in a dry run;
- reads the watcher's own notice-marker comments on the issue with a read built like `advance_marker_comments` (`src/superclaude/cli/issue_watch/github.py:1485-1508`, `argv_comments` with the notice marker prefix), and treats the approval as already notified when an own-login notice comment was created at or after that approval's `approved_at`. GitHub itself is the record, so a crash between the post and any local save cannot cause a second notice, and a fresh approval (later than the old notice) gets its own notice if it is cancelled again;
- when that read fails or the budget is exhausted, posts nothing this cycle (a later cycle tries again);
- otherwise calls the function from Task 3 once;
- records the outcome on the audit log with two new reasons added to `REASON_TABLE` in `src/superclaude/cli/issue_watch/audit.py` (one for sent, one for failed), both with exit code 0, carrying only the issue number and no GitHub text. Update every test or data file that pins the reason table (search `tests/issue_watch/` and `src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json` for `edited_after_approval`).

The skip itself is unchanged: the same `edited_after_approval` decision line, the same exit code, and a failed notice never changes either.

Add to `tests/issue_watch/test_cycle.py`: first cycle with a cancelled approval posts exactly one notice; a second cycle with the notice marker present posts none; a dry run posts none and reads no extra comment page; a failed post leaves the cycle's exit code and decision line as before and a later cycle posts; a fresh approval cancelled again after an older notice posts one new notice; the retry re-check path posts under the same once-only rule. Extend `tests/issue_watch/test_audit.py` for the two new reasons.

Covers: REQ-775003

Acceptance criteria:
- With a fake runner, an approved issue that got a comment from another login after approval produces exactly one POST to that issue's comments across three consecutive cycles, and the decision line of each cycle is still `edited_after_approval` with exit code 0.
- A dry-run cycle makes no POST.
- A failed post does not change the cycle's exit code or the decision line; the audit log holds the failed-notice reason with the issue number only.
- `unchanged_since` and its call in `src/superclaude/cli/issue_pipeline/claim_status.py:173` are untouched; `uv run pytest tests/issue_watch/test_predicates.py tests/issue_pipeline -q` passes.
- `uv run pytest tests/issue_watch/test_cycle.py tests/issue_watch/test_audit.py tests/issue_watch/test_security_invariants.py tests/issue_watch/test_no_text.py -q` passes; `cycle.py` and `github.py` still contain no write sign.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:137

## Phase 5: Runbook for the notice and the parts left for later

## Task 5: Describe the notice in the runbook and record the two parts that wait

Depends on: Task 4

In `docs/designs/issue-watcher-setup.md`:
- next to the approval rule near line 360, state that the watcher cycle makes exactly one kind of GitHub write: the approval-cancelled notice comment, posted once per cancelled approval, with fixed wording, never in a dry run, agreed by the owner (quote and date from `./artifacts/t1-owner-decisions.md`);
- in the reason table near line 575, add the two new audit reasons from Task 4 and say on the `edited_after_approval` row that the approver is told by a comment on the issue;
- in the bullet near line 894 and the risk row R17 near line 1006, say that the issue now carries a notice with the steps to approve again, and that a comment posted under the approver's own account may not send that person a GitHub notification;
- in the follow-up table near line 1034, add two rows: approving again in one step (not built here, per the recorded Q2 answer; issue 776 covers the approval skill) and "only approvers' comments cancel" (waits for issue 722). Each row says what stays true until then: the approver clears and sets the `Approved` field by hand, and any comment from another login still cancels an approval, while body and title edits always do.

Covers: REQ-775003, REQ-775004, REQ-775005

Acceptance criteria:
- The runbook names the notice comment as the watcher cycle's only GitHub write, with the owner's quoted agreement and its date.
- The reason table lists both new audit reasons with the same names as `REASON_TABLE` in `src/superclaude/cli/issue_watch/audit.py`.
- The follow-up table holds one row for one-step re-approval and one row for approver-only cancel, each naming the issue it waits for and the manual step that applies meanwhile; neither is described as delivered.
- `git diff --stat` for this task lists only `docs/designs/issue-watcher-setup.md`.
