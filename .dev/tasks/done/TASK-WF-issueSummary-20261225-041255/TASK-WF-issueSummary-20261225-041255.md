---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261225-041255
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Settle the right question when a background check overlaps a newer question (issue 1758)

Source: ./source.md
Goal: When a newer question is sent after a background message check was started but before that check reports it went to the background, the check's finished reply settles the older question and leaves the newer one open.

## Constraints

- This plan was made on 2026-12-25 against `origin/integration` at `46dd933c7`, before the change for issue 1685 (pull request 1761, open) landed. It touches only the files each task names; if that change merges first, the same edits apply to the merged code and the tests of `tests/sweep` and `tests/asks` are run with both changes in.
- Product code changes stay inside `_bash_answers` in `src/superclaude/cli/sweep/asks.py`. No other function, module, command, flag or report format changes.
- The rule that doubtful evidence leaves a question open stays: `_ask_result_answers` and `_exited_output` in `src/superclaude/cli/sweep/asks.py` are not edited.
- No existing test is deleted or weakened. The existing test `test_a_late_reply_never_closes_an_ask_sent_after_the_job_started` in `tests/sweep/test_asks.py` keeps passing unchanged.
- Run only the affected test files while building: `uv run pytest tests/sweep/test_asks.py` and `uv run pytest tests/asks/test_decision_cursor.py`.

## Phase 1: Reproduce the fault with a failing test

## Task 1: Add the regression test for a newer question sent between the check's start and its background result

Covers: REQ-1758001

In `tests/sweep/test_asks.py`, directly after `test_a_late_reply_never_closes_an_ask_sent_after_the_job_started` (the section "a late result read from a job's output (issue 1700)"), add one test named `test_a_late_reply_never_closes_an_ask_sent_before_the_job_reported_background`. Build its records from the helpers already in that file, in this order: the older question and its receipt (`_sent("toolu_1")`); the check's invocation alone (`_bash("toolu_C", CHECK)`); the newer question and its receipt (`_sent("toolu_2")`); the check's background result (`_says("toolu_C", BACKGROUND)`); the job notice (`_notice_of("toolu_C")`); a whole read of the finished reply (`_reads("toolu_R", _finished(REPLY))`). Assert `_open(tmp_path, records) == ["toolu_2"]`. Parametrize it over the two background results `BACKGROUND` and `MOVED`, as the neighbouring tests do. Add no new helper. Run the test before any product change and save the output.

Acceptance criteria:
- The new test exists in `tests/sweep/test_asks.py` and uses the event order: older question, check invocation, newer question's send receipt, the check's background result, then a whole read of the finished reply.
- Run against the unchanged `src/superclaude/cli/sweep/asks.py`, the new test fails for both parameters because the newer question is settled and the older one stays open; the failing output is saved in `./artifacts/t1-red.log`.
- Every other test of `tests/sweep/test_asks.py` still passes in that run.

## Phase 2: Save the waiting questions when the check starts

## Task 2: Take the waiting list at the command's invocation in `_bash_answers`

Depends on: Task 1

Covers: REQ-1758001

In `_bash_answers` (`src/superclaude/cli/sweep/asks.py`), the list of questions a late reply may answer is saved in `started[tid] = set(waiting)` when the tool result matches `_BACKGROUND`. Move that save to the assistant branch that records the tool use: when a Bash command is recorded as a question, a resume or a check (the branch that fills `asked`, `resumed` and `checks`), keep a copy of `waiting` for that tool use id. When the command's result later matches `_BACKGROUND`, set `started[tid]` from that kept copy and not from the current `waiting`. Keep the rest of the function as it is: the `judge` rule `then | (waiting & {tid})`, the `outputs` and `reading` maps and the task-notification handling. If the docstring sentence "can answer only the asks that were out when the command started" needs no change, leave it.

Acceptance criteria:
- `uv run pytest tests/sweep/test_asks.py` passes in full, including the test added by Task 1 for both parameters; the output is saved in `./artifacts/t2-green.log`.
- The existing tests `test_a_late_reply_never_closes_an_ask_sent_after_the_job_started`, `test_an_old_reply_above_the_receipt_in_late_text_leaves_the_own_ask_open`, `test_a_background_asks_own_finished_output_settles_it` and `test_a_background_resume_is_read_from_its_output` pass unchanged.
- The two dependents of `_bash_answers` keep working without an edit: `_dispatch_all` in `src/superclaude/cli/sweep/asks.py` and `_settled_by` in `src/superclaude/cli/asks/decision_ingest.py`; `uv run pytest tests/asks/test_decision_cursor.py` passes.
- The diff of `src/superclaude/cli/sweep/asks.py` touches only `_bash_answers`.

## Phase 3: Keep doubtful replies from settling anything in the overlapping order

## Task 3: Add the doubtful-reply cases for the overlapping order

Depends on: Task 2

In `tests/sweep/test_asks.py`, next to the test of Task 1, add one parametrized test named `test_a_doubtful_late_result_in_the_overlapping_order_keeps_both_asks_open`. It uses the same record order as Task 1 up to the job notice, then one of these late results: a whole read whose finished text holds only the receipt (`_finished(RECEIPT)`), a whole read of a job that exited with code 1 (`_finished(REPLY, code=1)`), and a read of output that has not finished (`'{"_keepalive":true}\n' + REPLY`). Assert that `_open(tmp_path, records)` lists both `toolu_1` and `toolu_2`, in that order.

Acceptance criteria:
- The new test exists with the three cases named above and passes: in each case both the older and the newer question stay open.
- `uv run pytest tests/sweep/test_asks.py` passes in full.

## Phase 4: Check the decision ledger names the right question

## Task 4: Add the overlapping-order case to the decision ledger reader tests

Depends on: Task 2

In `tests/asks/test_decision_cursor.py`, after `test_a_dispatch_ask_answered_by_a_later_check_is_settled_by_that_reply`, add one test named `test_a_background_check_reply_settles_the_ask_that_was_out_when_it_started`, marked `stand_in` like its neighbour. With `tape_path`, `put`, `tick`, `tm.uses` and `tm.returns`, write this tape: an older question and its send receipt; the check's invocation; a newer question (another tool use id and another message id) and its send receipt; the check's result saying it runs in the background and naming its output file; a whole `Read` of that output file whose numbered text holds the reply and ends with the exit-code-0 line. Assert that the older question's `settled_by` is the uuid of the read's result record and that the newer question's `settled_by` is `None`.

Acceptance criteria:
- The new test exists and passes; the decision ledger reader (`_settled_by` in `src/superclaude/cli/asks/decision_ingest.py`) reports the older question as settled by the read's result and the newer one as not settled.
- `uv run pytest tests/asks/test_decision_cursor.py` passes in full.
- No file under `src/` is changed by this task.

## Task 5: Check pull request 1761 before the commit

Depends on: Task 3, Task 4

Before the commit, check whether pull request 1761 (the fix for issue 1685) has merged (R1:F1). If it has, merge `origin/integration` in and run `uv run pytest tests/sweep tests/asks` with both changes in. If it has not, report that the work is ready and wait.

Acceptance criteria:
- (R1:F1) Pull request 1761 is checked before the commit: if merged, `uv run pytest tests/sweep tests/asks` passes with `origin/integration` merged in; if not merged, the work is reported ready and the executor waits.
