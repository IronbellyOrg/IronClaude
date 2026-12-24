---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261224-200100
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Keep one worker question across a background job notice, and see answers that arrive late

Source: ./source.md
Goal: In the three reported cases a background job notice no longer turns one worker question into two, and an answer read from a background job's output file or returned by `ask --resume` settles its question. Each case has a free test that fails before the change.

## Constraints

- Change only question splitting, question-file joining and reply reading. No change to the decision ledger's record format, ask ids, payload hashes, delivery, or the Decide code (issue 1685 works there). The reader's own cursor file may hold one more field.
- `MACHINE_PREFIXES` and `_is_human_reply` in `src/superclaude/cli/sweep/asks.py` stay as they are.
- Known limit, left for a follow-up issue and not one of the three cases: a printed `DECISION NEEDED:` question and a selection ask are settled exactly as today, so a later background notice still drops a printed one.
- A Bash `orchestration ask` found answered in a transcript is never recorded as `answered` in the decision ledger (existing test `test_a_dispatch_result_is_reported_as_settled_but_never_answers`).
- When in doubt whether a text is an answer, the question stays open: a receipt, a failure, a background notice, a timeout, empty text or an Orca notice answers nothing.
- No paid run and no `--paid-run`. Never run `superclaude install` or copy files into `~/.claude`.

## Phase 1: A late question file joins its announcement

## Task 1: Join a question file written around a background notice with the ask that names it

In `src/superclaude/cli/sweep/asks.py`, add `_ends_exchange(record)` beside `_is_human_reply`: true for a record `_is_human_reply` accepts whose stripped text does not start with `<task-notification>`. Use it in four places: the `humans` positions of `_dedupe_announcements`; the later-reply check of `_file_asks` (so a notice does not drop a question file written before it); `is_copy` inside `detect_asks`, in place of its inline test; and `has_human_reply`, so a job notice neither ends the backward read of a long transcript nor makes its coverage known (S-07).

Covers: REQ-1700001, REQ-1700002

Acceptance criteria:
- A test in `tests/sweep/test_asks.py`: a Bash ask whose `Evidence:` line names a file, a `<task-notification>` record, then a `Write` of that file with the same block, lists one ask under the write id. It fails on the unchanged code; that output is saved in `./artifacts/t1-before.log`.
- The other order also lists one ask under the write id: the `Write`, the Bash ask that names the file, then the notice. This test fails on the unchanged code too.
- With a person's reply between the two records (the ask first), or with a differing block, both asks stay listed. In the order `Write`, reply, ask only the Bash ask is listed (S-01).
- A test in `tests/sweep/test_asks.py`: in a long transcript with an open question-file `Write`, then a `<task-notification>` record in a later chunk, the backward read goes past the notice and lists the file ask (S-07).
- `test_a_background_task_notice_does_not_split_a_question_in_two`, the reference-loop test of `_dedupe_announcements` and the golden baseline of `detect_asks` pass unchanged; the only caller outside the file, `src/superclaude/cli/sweep/probes.py`, needs no change.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/probes.py:1110

## Phase 2: The saved record keeps one question

## Task 2: Stop the decision ledger recording one question twice around a background notice

Depends on: Task 1

In `src/superclaude/cli/asks/decision_ingest.py`:

- `_all_asks` starts a new piece at every `_is_human_reply` record. Split with `_ends_exchange` instead, and leave a `<task-notification>` record out of every piece (kept in a piece, `_marker_asks` would treat it as the reply that settles a marker ask and lose the question).
- `_repeats_pending` compares a marker only with pending marker views. Compare it with pending dispatch views too, so a printed copy read after its shell ask was recorded adds nothing. Use the sweep's own copy rule: move the test inside `is_copy` (whole normalised block when the marker has field lines, else the first line key) into one function in `sweep/asks.py` that both call. A dispatch ask whose question could not be read exactly (quality `unparsed`) never hides a marker; keep that flag in its pending view in the cursor. Its person-reply check uses `_ends_exchange`.

`_settle` and `_settled_by` stay as they are.

Covers: REQ-1700001, REQ-1700002

Acceptance criteria:
- A test in `tests/asks/test_decision_cursor.py`: a Bash ask and its receipt, a `<task-notification>` record and the printed `DECISION NEEDED:` copy in one read record exactly one `asked` event, the Bash ask's. It fails on the unchanged code; that output is saved in `./artifacts/t2-before.log`.
- The same records with the ask in one read and the notice and copy in the next also record one event; this fails on the unchanged code too.
- A person's reply between the two copies, a copy with different words, and an `unparsed` dispatch ask each still give two events. A marker ask before a notice with nothing repeating it is recorded once.
- The existing tests of `tests/asks` pass; the caller `src/superclaude/cli/asks/module.py` needs no change.
- Start state: none, launch path unchanged: src/superclaude/cli/asks/module.py:306

## Phase 3: One rule for what an ask result answers

## Task 3: Judge every Bash ask result with one function

In `_bash_answers` in `src/superclaude/cli/sweep/asks.py`, move the decision whether an ask result answers into one function of the result block and its text:

- An error result never answers. A text holding one of `_ORCA_NOTICES` never answers. Empty or blank text never answers; the exact text `(Bash completed with no output)` counts as empty (S-04).
- After dropping the `{"_keepalive"` lines, a text that parses as a JSON object holding a `result` object answers only when `result.answer` is a non-empty string and `result.timedOut` and `result.cancelled` are not true (today the word `timeoutMs` makes such an answer look pending).
- Every other text, a bare `1` or `true` included, answers when it matches neither `_PENDING_RESULT` nor `_SENT`, as today.

The waiting rule (`sent` or `_RESUMABLE`) is unchanged.

Covers: REQ-1700001, REQ-1700002

Acceptance criteria:
- Tests in `tests/sweep/test_asks.py`: an ask whose own result is an answered JSON object (with `timeoutMs`, keep-alive lines before it) is gone; this fails on the unchanged code, saved in `./artifacts/t3-before.log`.
- The ask is gone for a plain `1`; it stays listed for empty text, `(Bash completed with no output)` (S-04), a JSON result with `"answer": null` and `"timedOut": true`, a `"pending": true` receipt and an Orca give-up text. The existing tests of what answers a Bash ask pass unchanged.
- The callers `_dispatch_all` and `_settled_by` (`src/superclaude/cli/asks/decision_ingest.py`) need no change.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/probes.py:1110

## Phase 4: An answer read from a background job's output file

## Task 4: Count a whole read of a finished job's output file as that command's late result

Depends on: Task 3

In `_bash_answers`, remember the output file of each Bash `orchestration check` and `orchestration ask` that went to the background: from the command's own result (`Output is being written to: <path>.`) and from its `<task-notification>` user record (`<tool-use-id>`, `<output-file>`).

A later result is a late result of that command only when all of these hold: it is a `Read` of exactly that path with no `offset` and no `limit`, or a Bash command that is `cat` of that path alone (quoted or not); it is not an error; and, after removing Read line numbers, `<system-reminder>` blocks and `{"_keepalive"` lines, its last non-blank line is `[exited with code 0]` (S-03). Anything else (`tail`, `grep`, `wc`, `ls`, a partial read, a running or failed job, a placeholder for an empty file) is ignored. Remove the trailer, then handle the text exactly as the original command's own result: the same receipt split for a command that both checks and asks, the same reply rules (`--all` and `--peek` never answer, one reply id answers once) and the Task 3 function for an ask. A reply printed above a send receipt never answers the ask of that same command.

A reply first seen in a late result may answer only asks that were waiting when the job's own start result arrived. A question asked after that is never closed by it (S-05).

Covers: REQ-1700001, REQ-1700002

Acceptance criteria:
- Tests in `tests/sweep/test_asks.py` use the record shapes listed under `## Run state` and `## Resolved symbols` of `./artifacts/codegraph-grounding.md`, the `Read` result ending in an empty numbered line after the trailer (S-03): a sent ask, a background `check --wait`, its notice and a whole `Read` of the output holding a `Re: Question` reply (plain, and pretty-printed JSON) leaves no ask; a `cat` of the file does the same; so does a background `ask` whose finished output holds the answer. They fail on the unchanged code; that output is saved in `./artifacts/t4-before.log`.
- The ask stays listed after: `tail -n 2`, `ls -l`, `wc -l` and a `Read` with an offset of a finished receipt-only file; a whole read of a receipt-only file; output with only keep-alive lines and the trailer; a trailer with exit code 1; a `--peek` check; another file.
- With two asks, one sent after the job's notice, the late reply settles only the earlier one; the same holds with no notice. A check-then-ask command's late text with an old reply above its receipt leaves its own ask open.
- A test in `tests/asks/test_decision_cursor.py` shows `settled_by` of the dispatch ask is the uuid of the reading result.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/probes.py:1110

## Phase 5: An answer returned by `ask --resume`

## Task 5: Let a resumed ask's result settle the question it resumes

Depends on: Task 4

In `_bash_answers`, note the message id each Bash ask reports in its own or late result (`Question msg_<id> sent.`, `"messageId"`, or `--resume msg_<id>` in a timeout text). The id is also taken from any whole `Read` or `cat` of that ask's output file that ends in an exit trailer, whatever the exit code; a non-zero one gives only the id and answers nothing (S-08). A Bash `orchestration ask` with `--resume msg_<id>` and no question belongs to the ask that reported that id; its result, own or late, answers that ask by the Task 3 function. An id no ask reported answers nothing. A resume never becomes a new ask.

Known limit (S-06): a later `check` reply is not compared with an answer a resume returned; a local scan (66 asks that returned an answer, 46 later check results with a reply) found none delivered twice. If one were, it would close another open question (R1:F1).

Update the module's opening description to say what now settles a Bash ask.

Covers: REQ-1700001, REQ-1700002

Acceptance criteria:
- Tests in `tests/sweep/test_asks.py`: a sent ask followed by `ask --resume` with its id is gone when the result is the plain answer text or an answered JSON result, including a resume run in the background and read from its output file. They fail on the unchanged code; that output is saved in `./artifacts/t5-before.log`.
- The ask stays listed after a resume that returns a timeout, an error, a receipt, a background notice, an Orca give-up text or `(Bash completed with no output)` (S-04), and after a resume of another id. With two open asks only the resumed one is settled.
- A background ask that timed out (its output read with exit code 1), then a successful `ask --resume` with its id, leaves no ask (S-08).
- `test_other_bash_commands_and_resume_waits_are_not_asks` and the two cases fixed by pull request 1690 pass unchanged, and `uv run pytest tests/sweep tests/asks` passes; its output is saved in `./artifacts/t5-after.log`.
- `./artifacts/t5-combined.md` records the tested commit (`git rev-parse HEAD`) and whether that commit's own history holds issue 1685's merged change (`git log <tested commit>`) (S-02). If it does not, the note and the pull request say that whichever change merges second runs `tests/sweep` and `tests/asks` with both.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/probes.py:1110
