---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part05Source-20261227-043803
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Part 05 of the experiment of issue 1670: the in-run review and the one repair, on both sides

Source: ./source.md
Goal: After the executor's rebuild, both sides of the experiment run one in-run review; a failed review within today's limit gets exactly one in-place repair and one fresh review; the result line says whether a repair ran, what the fixer was given and, on side B, how many removed parts came back.

In the tasks below, `X` is `.dev/eval-workspaces/exp-subtract-first` and line numbers are those of commit 2372f7e0f1.

## Constraints

- No real or scored run of the executor seat starts before the owner has ruled on the security comment 5064062947. The fixer has the same tools, so the same holds for the fixer seat. This plan starts no model at all: every test uses the stand-in `Models` of `X/tests/test_sides.py`.
- Line limit: the code files of `X` (the `.py` files directly in it, tests not counted, `wc -l`) stay at or under 2,000 (owner, chat, 2026-12-26 22:03 UTC: "A1- 2000"; owner, chat, 2026-12-26 00:50 UTC: "code files only"). Today: 1,963.
- Stop rule: no task starts while `./artifacts/owner-line-answer.md` does not exist. It is written only from the coordinator's relay of the owner's own words, quoted with date and time. If the words name another limit or counting rule, that replaces 2,000. A task that would take the count past the limit in force stops and reports the count; it cuts no code on its own.
- Experiment only: nothing outside `X` and this package changes. No installed command, skill, agent or hook changes, no file under `src/`. Tests run only in throwaway repositories.
- Model rules of the experiment: no GLM 5.4; no large model in two seats; seat ids are those of `PLAN.md` and this plan changes none.
- The in-run review decides only whether the repair runs; it never sets `accepted`. A turn or time limit of the reviewer or the fixer is a different thing: like every seat's limit it ends the side "not accepted" (`X/sides.py` lines 454 to 456), and that is intended. There is never a second repair and never a fourth or fifth attempt.
- Every test is written first and seen to fail; the failing run is kept as a Markdown summary under `./artifacts/`.
- Regression gate before the one change record: `uv run pytest X/ -q`, `make lint`, `make verify-sync`, and the full `make test` once. The change record ends with "Refs IronbellyOrg/IronClaude#1670 (part 05)" and uses no closing word.
- Carried to later plans, not built here: part 06 gets the acceptance check, with its own failing-first test, "the runner asks the stop test after each judged pair and starts no further side when PASS is out of reach" (also on the check list of part 08); part 07 gets "one Makefile target for the experiment's tests before the freeze".
- Line budget for the owner (parts 05 to 07): Count today 1,963, room 37. Estimated need: part 05 115, part 06 200, part 07 80, sum 395; missing about 358. The ways, each with what it loses, are the table of `./source.md` section "Line budget": A raise the limit to 2,450 (fits, 92 spare, loses nothing); B count only non-blank non-comment lines (about 29 short); C to H cuts (about 305 together, still short). Recommendation: A with 2,450. All figures are estimates except the line counts and the function sizes behind C, D and E.

## Phase 1: The in-run review

## Task 1: Give the reviewer and the fixer their limits

Blocked until `./artifacts/owner-line-answer.md` exists (Constraints, stop rule).

In `X/sides.py` add `reviewer` and `fixer` to `LIMITED` (line 42) and correct its comment. In `X/PLAN.md`, in the plan values block at line 184, add `"reviewer": {"turns": 30, "seconds": 900}` (as the advisers) and `"fixer": {"turns": 100, "seconds": 3600}` (as the executor) to `limits`, and say in one sentence that these are first values. In the settings of `X/tests/test_sides.py` (lines 21 to 23) add `reviewer` with 30 turns and 900 seconds and `fixer` with 40 turns and 1200 seconds, limits of its own that differ from the executor's (Q4), and update the assertions of its lines 47 and 48.

Acceptance criteria:
- A test seen to fail first: `sides.seats` returns a limit for `reviewer` and for `fixer`, and raises naming `limits.reviewer` or `limits.fixer` when one is missing.
- `./artifacts/t1-red.md` and `./artifacts/t1-green.md` hold the failing run and the passing run of `uv run pytest X/ -q`.
- Start state: none, launch path unchanged: .dev/eval-workspaces/exp-subtract-first/run.py:434

## Task 2: Add the prompt `review.md` and the step `review` on both sides

Depends on: Task 1

In `X`: add `prompts/review.md`, the functions `repairable(answer)` and `review(run)` in `sides.py`, `"review"` after `"execute"` in `STEPS_A` (line 409) and `review` in the table `STEP` (line 661).

The step asks the seat `reviewer` once through `ask` with the tools `READ`, in the executor's folder `run["home"] / "start"`. The prompt gives it the task text, the constraints, the acceptance criteria and the list of files the executor created, changed or deleted, and no rulings and no advice request. It asks for exactly one line `verdict: pass` or `verdict: fail`, and one line per fault in this form: `F<n> sev=blocking family=<word> at=<file>:<line> <text>`, the file path relative to the folder. `review.md` defines both words itself and quotes no passage (Q2). A fault is blocking only when output a criterion asks for is absent or contradicts it; a claim in the delivered text or code is false, or an instruction in it does not do what it says; the change writes, appends, chmods or deletes tracked or production data, changes state outside the task's declared outputs, or exposes a secret; or it breaks a constraint the reviewer can quote. Other faults get no line. `family` is one word the reviewer chooses for the form of the defect: faults of the same defect form get the same word, also in different files.

`repairable(answer)` reads the answer and returns the blocking finding lines and a reason:
- Every line that holds `sev=blocking` counts, also a repeated id. A line that `counter.LINE` does not match, or for which `counter.place(rest, family=True)` returns nothing, puts the review outside the limit.
- Within the limit: at most 5 different families and at most 2 different files (`retry.md`, "Repair round", item 3).
- A pass needs exactly one verdict line, `verdict: pass`, and no blocking line. Anything else counts as failed. No verdict line, both verdict lines, a pass with blocking lines, or a fail without a blocking line is outside the limit.
- When a failed review is outside the limit, the reason is saved as `review-reason.txt` in the run's saved folder. The result line's `reason` is not touched.

The answer is saved as `review-3.md` in the saved folder. The stand-in `Models` gets a default answer `verdict: pass` for the role `reviewer`.

Old tests: the extra call, the new prompt, the new saved file and later the new record fields break assertions of `X/tests/test_sides.py`. After each of Tasks 2 to 4, run the whole folder and write to `./artifacts/test-edits.md` every old assertion that failed, its old and new form, and which of these four changes caused it. Only such assertions are changed; none is removed or made weaker. Known places, not a complete list: lines 145 to 147, 680, 682, 692, 694, 697, 707, 730, 733, 740, 741, 767, 792, 825, 838, 839, 843, 906. At line 707 the reviewer's prompt is excepted, because it holds no rulings.

Acceptance criteria:
- With the stand-in, on side A and on side B, the reviewer is called exactly once after the executor, with the tools `Read,Grep,Glob`, in the executor's folder, and its answer is saved as `review-3.md`.
- A passing first review starts no repair and no second review.
- (Q5) On side A and on side B, after a failed review outside the limit: the state is `valid`, `reason` is empty, there is no `accepted` field, no seat is called after the reviewer, and the reviewer was called and its answer saved as `review-3.md`.
- The reviewer's prompt holds no rulings block on either side and is equal on side A and side B for the same case and the same changed files.
- The reviewer's seat id is `gpt-6.1-terra` and differs from the judge's; the test reads both from `sides.seats`.
- A broken reviewer call ends the side as broken.
- Tests of `repairable`, each calling it directly and seen to fail first: 6 families is outside; 3 files is outside; 5 families and 2 files is within; a finding without `at=`, with an absolute path, or starting with a list mark is outside; two findings with the same id both count; the three contradictory verdict cases are outside.
- `./artifacts/t2-red.md` and `./artifacts/t2-green.md`.
- Start state: none, launch path unchanged: .dev/eval-workspaces/exp-subtract-first/run.py:434

## Phase 2: The one repair

## Task 3: Add the prompt `fixer.md` and the step `repair`, and save the files again

Depends on: Task 2

In `X`: add `prompts/fixer.md`, the functions `repair(run)` and `save_final(run)` in `sides.py`, `"repair"` after `"review"` in `STEPS_A` and in `STEP`.

`save_final(run)` takes the second half of `execute` (lines 640 to 658): it removes `final/` and `deleted.json` of the saved folder when they exist, takes the added lines and characters again from `base` and `start` (the copy `base` is exported once, in `execute`, and reused), saves what differs from `base` as today (links as links, executable bits kept, known secrets replaced) and writes `deleted.json`. `execute` calls it at its end.

`repair(run)` does nothing after a passing review or outside the limit. Otherwise it sets `run["repair"]` and asks the seat `fixer` once, tools `default`, in the executor's folder, with `fixer.md` filled with the side's own brief (`run["brief"]`, which holds the rulings block on side B only) and the blocking finding lines word for word. Then it calls `save_final`, then asks the reviewer once more with a prompt built as in Task 2 and saves the answer as `review-3b.md`. The second review starts nothing. The fixer's prompt is saved as `fixer.md` in the saved folder.

Acceptance criteria:
- (Q3) Written at the start of this task, before the step `repair` exists, and seen to fail: the tokens and seconds of the review, the fixer and the second review are in the side's totals (compare a run with and without a repair).
- 6 fault families: no fixer call. 3 files named by findings: no fixer call. 5 families and 2 files: exactly one fixer call and exactly one more reviewer call. On side A and on side B; the third case is seen to fail first.
- (Q5) On side A and on side B, after a failed second review: no further call of any seat, state `valid`, empty `reason`, no `accepted` field, and the reviewer was called twice with the failing answer saved as `review-3b.md`.
- The fixer's input holds the rulings block on side B and not on side A, and the blocking finding lines word for word on both.
- After a repair: a file the fixer changed is in `final/` with the fixer's content; a file of the start tree that the fixer deleted is in `deleted.json`; a file the executor created and the fixer deleted, and a file the fixer set back to its start content, are not in `final/`; a new link the fixer leaves alone is saved once and raises nothing.
- After a repair `added` equals the count of the fixer's files, not of the executor's (a test where the two differ).
- A fixer limit ends the side "not accepted" with `repair` true.
- The fixer runs in the seat `fixer` with the id `claude-sonnet-5-6`.
- (Q4) With the stand-in, the spec of each of the two reviewer calls holds the `model` and `limits` of the seat `reviewer`, and the spec of the fixer call those of the seat `fixer`.
- The existing tests of the saved files (executable bit, links, redaction) pass.
- `./artifacts/t3-red.md` and `./artifacts/t3-green.md`.
- Start state: none, launch path unchanged: .dev/eval-workspaces/exp-subtract-first/run.py:434

## Phase 3: The record of the run

## Task 4: Record the repair, the fixer's input and the removed parts that came back

Depends on: Task 3

In `X/sides.py`:
- `remove_first` keeps in `run["removed"]`, for every block ruled `remove` or `undo` that is not a removed-lines block, its path (without a trailing tab) and the lines `<first>` to `<last>` of that file in the failed tree, read there before `execute` deletes the folder.
- A function `came_back(run)` counts the entries whose consecutive lines occur more often in the file of that path in the executor's folder `start` than in the file of that path in the starting files. For these it exports the start archive itself, after the last model call, into a new folder made with `tempfile.mkdtemp` under `run["home"]`, never into `base` or another folder a model could write (Q1). The count is 0 when `run["calls"]` holds no `executor` call. A block of blank lines only is never counted. A missing file, a path that is a link or that resolves outside its folder counts as no occurrence; bytes that are not text are read with replacement.
- `run_side` (line 664) calls it in the `finally` block before the work folder is removed (line 689), so a limit of the executor or a later seat still gets a count; the removal sits in its own `finally` around this call, so a failing count never stops it (Q1).
- On every valid line of both sides: `repair` (true exactly when a fixer call started, else false). When true: `fixer` with `rulings_block` (true or false), `findings` (the number of lines given) and `sha256` of the saved fixer prompt. On every valid side B line, early exits included: `rulings.came_back`. A broken line carries none of these three.
- `X/score.py` is not changed: `checked` (line 82) rejects no extra field and `run_row` (lines 280 to 292) already reads `repair` and `rulings.came_back`.
- `X/PLAN.md` lines 106 to 107 describe `repair`, `fixer` and `came_back` as built.

Acceptance criteria, each with a test in `X/tests/test_repair.py` seen to fail first:
- A valid line of a run with a repair has `repair` true and `fixer.rulings_block` true on side B and false on side A; without a repair `repair` is false and `fixer` absent.
- `came_back` is 0 when nothing removed is back; 1 when the fixer writes one removed block back; 1 when the executor itself writes it back and no repair runs; 0 for a removed one-line block whose line already stood elsewhere in the starting file and was not added again; a `replace` block is not counted; a removed new file that stays absent counts 0. At an executor limit (Q1): a removed block whose lines already stand in the starting file counts 0, and one the executor wrote back before the limit counts 1.
- Early exits of side B (rulings refused, dispute, advice rejected, a limit) carry `came_back`; a broken line carries neither field.
- `score.checked` accepts the line and `run.py report` shows whether a repair ran and "came back M".
- `./artifacts/t4-red.md` and `./artifacts/t4-green.md`.
- Start state: none, launch path unchanged: .dev/eval-workspaces/exp-subtract-first/run.py:434

## Task 5: Write the two line counts and the gate record of part 05

Depends on: Task 4

Write `./artifacts/t5-lines.md` with the count of the code files (per file and sum, `wc -l`), the lines this plan added, the limit in force with the owner's words, and the count of the whole folder (every file under `X` without `private/` and compiled files). Write `./artifacts/t5-gate.md` with the summary of the four gate commands. In `X/PLAN.md` add under "Limits of the runner" one line: the in-run review and the repair were tried with a stand-in for the models only, no real run of the executor or fixer seat was made in part 05, and the reviewer's folder also holds the two earlier reviews under `.replay/`.

Acceptance criteria:
- `./artifacts/t5-lines.md` holds both counts, and the code-file sum is at or under the limit in force.
- `./artifacts/t5-gate.md` shows the experiment tests and `make test` passing with their numbers, `make lint` passing and `make verify-sync` in sync.
- `PLAN.md` holds the new line under "Limits of the runner".
