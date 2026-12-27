---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part10C2Request-20261227-181649
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Part 10, change 2: the repeat rows of both review methods

Source: ./source.md
Goal: one function per review method takes a saved case, runs its steps through the call layer and returns a repeat row that the scorer accepts, with each finding's claim and fix text saved under the private folder.

## Constraints

- F is `.dev/eval-workspaces/exp-find-then-disprove/`. Only files under F and `.dev/tasks/` change. Nothing under `.claude/` or `.dev/issues/` is staged. No change under `src/`.
- Fewer than 1,500 counted changed lines, without `.dev/tasks/`; the estimate is about 750 (code 220, tests 480, documents 50). At 1,500, stop and tell the coordinator before anything is published.
- Each task writes its tests first and saves the failing run under `./artifacts/` before it writes the code.
- No real or paid model call and no network connection. Tests use the fake process and proxy of `F/tests/test_run_call.py`. No model name in code, tests or documents; the model is an argument with no default.
- `F/SPEC.md` wins over `F/DESIGN.md`. No module under `F/ftd/` changes, except `F/ftd/reply.py` as P11 says (F1); the only new module is `F/ftd/rows.py`. Prompts, reply readers, grading, protection, disprove and catch logic are imported, never written again.
- Not in this change: commands, resume or order of a run, freeze checks, check records, the label sheet, the size report.

Plan decisions, for the coordinator to confirm or change:

- P1, interface: `ftd/rows.py` takes the case as loaded data (its case-list record, the text of `task.md`, the text of `change.diff`), the three prompt templates and the word list as texts, the model, the effort, the study, the root hash, the scored flag, the private folder, the supervisor and the set of reply identifiers already seen. It reads no case, prompt or word file itself.
- P2, which attempts a row lists (D4 of part 04, SPEC.md 5.1): `calls` holds, for each ask, the attempt the repeat used: its last attempt, when the ask was valid, or unparseable, or lost to `time_limit`. Every other attempt is discarded: the retried ones, and the last attempt of an ask lost to an outside fault. `invalid_attempt_tokens` is the sum of the four counters of the discarded attempts, 0 when there is none, and null when any counter of any of them is unknown. A discarded attempt stays on disk in its attempt folder.
- P3, outside fault in a repeat: the calls of the steps that ended well stay in `calls`, so a row lost in its disprove step lists its find call. every result is null. `findings` is empty, except when arm B's find reply was read and its disprove step then failed for any reason: the row keeps those short findings, `outcome` null (F1). A program that does not start gives such a row with reason `program_not_started`.
- P4, start time: `started` is the `started_at` of `eval/timing.json` of the repeat's first unit, so a row built again from finished calls is the same row.
- P5, two findings of one id (only today's review can give them; the find reader refuses them): both are kept, each graded on its own. In reply order the first keeps the id and each later one gets `F<k>.<j>` with the same k and the lowest j that no finding of the reply uses.
- P6, claim hash: `claim_sha256` is the sha256 of the finding's text, a newline and its place, where the place is `file:line`, `file:first-last`, `file`, or `none`.
- P7, private text: `<private folder>/findings/<case>-<arm>-r<repeat>.json` (F2) holds, per row finding id, the claim text, the place and the proposed fix. It holds no safety tag, signal or ruling. It is written for every row that has findings (F1).
- P8, criteria for the disprove step: the lines of the brief from `Acceptance criteria:` to its end, as `split_task` numbers them.
- P9, a refused disprove prompt: `build_prompt` raises `DisproveError` when the findings section would hold an answer or a safety tag. It is not turned into a class and stops the run, as an error of the reader does.
- P10, seen identifiers: each row function takes `seen`, never changes it, and returns the reply identifiers of the row's listed and discarded attempts, without null ones. The disprove step gets `seen` plus those of the find step. The caller of change 3 adds the returned set after each row.
- P11, claim on later lines (F1): today's review saves an empty claim when the claim follows the finding line, so it loses a catch and empty claims share a label. `parse_review` in `F/ftd/reply.py` adds to a finding's text the lines after its finding line, as `parse_find` does (joined by one space; blank lines and bare code fences skipped). It stops at the next line that starts with a finding id, with or without answers (G1), a line on which `_marks` finds a mark (F1), or a line of wrapped finding ids of an unmet mark. Only the text field changes; errors, marks and grades do not.
- P12, safety tags (F2): a tag on a later line stays in the claim and tells the blind reader the method. `ftd/rows.py` removes `safety` followed by `=` or `:`, then `y`, `n`, `yes` or `no` as a whole word (any letter case, with optional spaces and bold or code marks) (G2) from the claim text and fix text of every finding, before the claim is hashed and before either is saved to the private file.

## Phase 1: Records from findings and calls

## Task 1: Turn findings and attempt entries into the parts of a row

Create `F/ftd/rows.py` with pure functions for: the renumbering of P5; the short finding of `_SHORT_FINDING` in `F/ftd/formats.py` from a finding record, its grade, its protection signals and its disprove result (`claim_sha256` by P6, `protected` is true when the signals are not empty, `find_tag` is true only when the record's `safety_tag` is true, `cites_added_line` through `_touches` of `F/ftd/grade.py` with `added`); and the split of the call entries of one `StepResult` of `F/ftd/calls.py` into listed and discarded attempts with `invalid_attempt_tokens` (P2). Create `F/tests/test_rows.py`. Make the P11 change and its test (F1). Do the tag removal of P12 (F2).

Acceptance criteria:
- A two-step finding whose second line ends in `safety=y` gives a claim without it and the same `claim_sha256` as the finding without the tag, and the claim and fix text given for the private file hold no `safety=` (F2); the forms `Safety: y` and `safety = y` are removed too (G2).
- The claim `AC1 requires a timeout but none is set.` on the line after the finding line is kept in the finding's text, a following `AC1: met` line is not part of it, and `F/tests/test_reply.py` passes (F1).
- Three findings `F1.1`, `F1.1`, `F1.2` keep their order and get the ids `F1.1`, `F1.3`, `F1.2`; findings with different ids are unchanged.
- Each short finding passes the row check inside a row written with `formats.write_records`, and holds no `text` key.
- Two findings with the same claim and place get the same `claim_sha256`; a changed line, file or claim text gives another one; the four place forms of P6 are each tested.
- `cites_added_line` is true for a place written with `a/` or `b/` on an added line, and false for a context line, a missing file and a missing line.
- A retried attempt is discarded and its known tokens are summed; one unknown counter among the discarded gives null; no discarded attempt gives 0.
- An ask lost to `time_limit` lists its last attempt; an ask lost to any reason of class `outside` in `calls.REASONS` lists none of its attempts; both unparseable asks are listed.
- `./artifacts/t1-red.md` and `./artifacts/t1-green.md` hold the failing and passing runs.

## Phase 2: One row per method

## Task 2: Build the repeat row of today's one-step review

Depends on: Task 1

Add to `F/ftd/rows.py` the function for arm A: fill the prompt with `split_task` and `fill` of `F/ftd/arm_a_prompt.py` (start snapshot from the case record, diff as `numbered_diff.render` shows it), run `calls.run_step` with step `review` and reader `parse_review`, grade with `grade_review` on the `task.md` text, and return the row and the identifiers of P10, writing the private file of P7. `outcome`, `blocked` and `place_match` follow `_check_stored` of `F/ftd/robustness.py`; `place_match` uses `catch.blocking` with `A` and `catch.place_match` with the case's accepted places (empty for a clean case). Extend `F/tests/test_rows.py`.

Acceptance criteria:
- A reply with a finding graded blocking gives a row with outcome `blocks`, `blocked` true, and `place_match` true only when the finding lies in an accepted place; a reply with no finding gives `does not block`.
- A reply that cites a forbidden folder and has no blocking finding gives `cannot-verify`.
- An unparseable reply asked twice gives a failed row of class `own`, reason `unparseable`, with both calls listed and every result null.
- A time limit gives class `own` with its call listed; an outside fault gives class `outside` with no listed call and its tokens in `invalid_attempt_tokens`.
- The row built a second time from the finished calls is equal to the first one and launches no process.
- Every row passes `formats.write_records`; `robustness.verdict` accepts the rows of a small study built with this function and arm B rows of `F/tests/test_counts.py`.
- The private file, at exactly the path of P7 (F2), holds claim, place and fix for every row finding id, is absent for a row with no findings (F1), and no claim or fix text is in the row.
- `./artifacts/t2-red.md` and `./artifacts/t2-green.md` hold the failing and passing runs.

## Task 3: Build the repeat row of find, then disprove

Depends on: Task 2

Add to `F/ftd/rows.py` the function for arm B: the find prompt (`fill` of `F/ftd/find_prompt.py`), `run_step` with step `find` and reader `parse_find`; `signals` of `F/ftd/protect.py` on each finding; `build_prompt` of `F/ftd/disprove.py` on the unprotected findings with the criteria of P8; no disprove call when it returns None; otherwise `run_step` with step `disprove` and a reader that is `parse_disprove` with the sent ids; then `check_rulings`, `outcome` and `b_today` of `F/ftd/disprove.py`. In a valid row, `place_match` (F3) is `catch.place_match` with the accepted places (empty for a clean case) on the findings `catch.blocking` returns for `B`, and `b_today.place_match` the same for `B-today`. Extend `F/tests/test_rows.py`.

Acceptance criteria:
- A kept finding blocks; a protected finding graded blocking blocks without a disprove result; disproved and unproven findings do not block; each short finding carries its own outcome, null when protected.
- With no finding, or only protected ones, no disprove call is made and the row is valid.
- The recorded disprove prompt holds no protected finding, no answer and no safety tag.
- `b_today` blocks and matches by today's grading of the findings that were not disproved.
- On a planted case, `place_match` and `b_today.place_match` are true when a finding blocking under that reading lies in an accepted place, else false (F3).
- A disprove reply that leaves out a sent id is asked once more, then fails the repeat as `own`, `unparseable`, with the find call and both disprove calls listed.
- An outside fault in the disprove step gives a failed row that lists the find call only.
- A failed disprove step on a clean case with a protected finding graded blocking keeps that finding, writes its private text, and `robustness.verdict` asks for its label (F1).
- A disprove reply with the identifier of the find reply fails as `repeated_id`.
- `robustness.verdict` accepts the rows of both arms built by these functions for a small study.
- `./artifacts/t3-red.md` and `./artifacts/t3-green.md` hold the failing and passing runs.

## Phase 3: Records

## Task 4: Describe the rows and record the checks

Depends on: Task 3

Add to `F/README.md` the lines for `ftd/rows.py` and `tests/test_rows.py`, and to `F/LEFT-OUT-RULES.md` a section with P2 to P12 (F1, F2) and the known limits. Add the new files to a model-name test as `F/tests/test_run_step.py` does. Save, each with `superclaude evidence capture --kind command`: `uv run pytest F -q`, `make lint`, `make verify-sync`, `uv run ruff check F`. A failure is recorded and reported. `make test` is not run: quote the coordinator's message msg_ecaebc9d578e.

Acceptance criteria:
- Each statement about the code in the new `LEFT-OUT-RULES.md` section is checked by running the code; the check script is saved under `./artifacts/` and `./artifacts/t4-doc-checks.md` holds its run.
- `F/tests/test_score_purity.py` and `F/tests/test_arm_a_purity.py` pass unchanged.
- `./artifacts/t4-all-tests.md`, `./artifacts/t4-lint.md`, `./artifacts/t4-verify-sync.md`, `./artifacts/t4-ruff.md` and `./artifacts/t4-make-test.md` hold the runs or the quoted message.
- `./artifacts/t4-counts.md` holds added, deleted and total counted lines (below 1,500) and the scope check.
- `./artifacts/t4-red.md` is the saved failing run of the changed test files.
