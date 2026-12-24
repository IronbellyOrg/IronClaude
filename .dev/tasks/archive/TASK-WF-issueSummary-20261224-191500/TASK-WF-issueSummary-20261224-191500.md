---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261224-191500
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Keep one worker question across a background job notice, and see answers that arrive late

Source: ./source.md
Goal: A background job notice never turns one worker question into two, and an answer read from a background job's output file or returned by `ask --resume` settles its question. Each of the three cases has a free test that fails before the change.

## Constraints

- Change only question splitting, question-file joining and reply reading. No change to the record format, ask ids, payload hashes, delivery, or the Decide code (issue 1685 works there).
- `MACHINE_PREFIXES` and `_is_human_reply` in `src/superclaude/cli/sweep/asks.py` stay as they are: a marker ask and a selection ask are settled exactly as today.
- A Bash `orchestration ask` found answered in a transcript is never recorded as `answered` in the decision ledger (existing test `test_a_dispatch_result_is_reported_as_settled_but_never_answers`).
- When in doubt whether a text is an answer, the question stays open: a receipt, a failure, a background notice, a timeout or an Orca notice answers nothing.
- No paid run and no `--paid-run`. Never run `superclaude install` or copy files into `~/.claude`.

## Phase 1: A late question file joins its announcement

## Task 1: Join a question file written after a background notice with the ask that names it

In `src/superclaude/cli/sweep/asks.py`, add one predicate beside `_is_human_reply`: a person's reply that ends an exchange is a record `_is_human_reply` accepts whose stripped text does not start with `<task-notification>`. Use it for the `humans` positions of `_dedupe_announcements`, and in place of the same inline test inside `is_copy` in `detect_asks`.

Covers: REQ-1700001, REQ-1700002

Acceptance criteria:
- A test in `tests/sweep/test_asks.py` with a Bash ask whose `Evidence:` line names a file, then a `<task-notification>` record, then a `Write` of that file with the same block, lists one ask under the write id. It fails on the unchanged code; that output is saved in `./artifacts/t1-before.log`.
- With a person's reply between the two records, or with a differing block, both asks stay listed.
- The existing test `test_a_background_task_notice_does_not_split_a_question_in_two`, the reference-loop test of `_dedupe_announcements` and the golden baseline of `detect_asks` pass unchanged; the only caller outside the file, `src/superclaude/cli/sweep/probes.py`, needs no change.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/probes.py:1110

## Phase 2: The saved record keeps one question

## Task 2: Stop the decision ledger splitting a question at a background notice

Depends on: Task 1

In `src/superclaude/cli/asks/decision_ingest.py`, `_all_asks` starts a new piece at every `_is_human_reply` record. A record starting `<task-notification>` must neither start a piece nor be kept in one (kept in a piece, `_marker_asks` would treat it as the reply that settles a marker ask and lose the question). Use the predicate of Task 1 for the split, and use it also in the person-reply check of `_repeats_pending`, so a notice before a repeated marker does not make it a new question. `_settle` and `_settled_by` stay as they are.

Covers: REQ-1700001, REQ-1700002

Acceptance criteria:
- A test in `tests/asks/test_decision_cursor.py` with a Bash ask and its receipt, a `<task-notification>` record and the printed `DECISION NEEDED:` copy records exactly one `asked` event, the Bash ask's. It fails on the unchanged code; that output is saved in `./artifacts/t2-before.log`.
- A marker ask before a notice, with nothing repeating it, is still recorded once. A person's reply between the two copies still records two asks.
- A marker repeated after a notice in a later read, while the first is pending, adds no second `asked` event.
- The existing tests of `tests/asks` pass; `ForwardReader` in the same file and its caller `src/superclaude/cli/asks/module.py` need no change.
- Start state: none, launch path unchanged: src/superclaude/cli/asks/module.py:306

## Phase 3: A reply read from a background job's output file

## Task 3: Count the output file of a background Orca command as that command's late result

In `_bash_answers` in `src/superclaude/cli/sweep/asks.py`, remember the output file of each Bash `orchestration check` and `orchestration ask` that went to the background: from the command's own result (`Output is being written to: <path>.`) and from its `<task-notification>` record (`<tool-use-id>`, `<output-file>`, `<status>`). A later `Read` of exactly that path, or a Bash command that names it, is read as a late result of the original command. Clean the text first: strip the Read line numbers, the `{"_keepalive"...}` lines and the `[exited with code N]` trailer, so that `_reply_ids` can parse a JSON result.

For a `check`, the replies found answer by the existing rules (an `--all` or `--peek` check never answers, one reply id answers once). A reply first seen in a late read may answer only asks that were already waiting when the job's completion notice arrived, so a question asked after the job ended is never closed by it.

For an `ask`, the late text is judged like its own result, and only when the job is finished with success (trailer code 0, or a notice with status `completed`): a running job's partial output answers nothing.

Covers: REQ-1700001, REQ-1700002

Acceptance criteria:
- Tests in `tests/sweep/test_asks.py`: a sent ask, a background `check --wait`, its notice and a line-numbered `Read` of the output holding a `Re: Question` reply (plain and pretty-printed JSON) leaves no ask listed; a Bash `cat` of the file does the same. They fail on the unchanged code; that output is saved in `./artifacts/t3-before.log`.
- The ask stays listed when the output holds no reply, only Orca's give-up notice, or comes from a `--peek` check, and when another file is read. An ask sent after the job's notice stays listed after the read.
- A background `ask` whose finished output holds the answer is settled; one whose output holds only keep-alive lines, a receipt or a failure exit code stays listed.
- A test in `tests/asks/test_decision_cursor.py` shows `settled_by` of the dispatch ask is the uuid of the reading result (`_settled_by` in `src/superclaude/cli/asks/decision_ingest.py` calls `_bash_answers` and needs no change), and the other caller `_dispatch_all` keeps its existing tests green.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/probes.py:1110

## Phase 4: A reply returned by `ask --resume`

## Task 4: Let a resumed ask's result settle the question it resumes

Depends on: Task 3

In `_bash_answers` in `src/superclaude/cli/sweep/asks.py`, note the message id each Bash ask reports in its own or late result (`Question msg_<id> sent.`, `"messageId"`, or `--resume msg_<id>` in a timeout text). A Bash `orchestration ask` with `--resume msg_<id>` and no question belongs to the ask that reported that id; its result, own or late, answers that ask under the same rule as the ask's own result. An id no ask reported answers nothing (no guess by order). A resume never becomes a new ask.

Judge every ask and resume result with one function. A JSON result answers when `result.answer` is a non-empty string and it is not timed out or cancelled (today the word `timeoutMs` in such a result makes it look pending). Any other result answers when it is not an error and matches neither `_PENDING_RESULT` nor `_SENT`. A text holding one of `_ORCA_NOTICES` never answers.

Update the module's opening description to say what now settles a Bash ask.

Covers: REQ-1700001, REQ-1700002

Acceptance criteria:
- Tests in `tests/sweep/test_asks.py`: a sent ask followed by `ask --resume` with its id is gone when the result is the plain answer text or an answered JSON result, including a resume run in the background and read from its output file. They fail on the unchanged code; that output is saved in `./artifacts/t4-before.log`.
- The ask stays listed after a resume result that is a timeout (JSON with `"answer": null`), an error, a receipt, a background notice or an Orca give-up text, and after a resume of another message id. With two open asks, only the one whose id was resumed is settled.
- The existing tests `test_other_bash_commands_and_resume_waits_are_not_asks` and the two cases fixed by pull request 1690 pass unchanged, and `uv run pytest tests/sweep/test_asks.py tests/asks` passes; its output is saved in `./artifacts/t4-after.log`.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/probes.py:1110
