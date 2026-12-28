---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part07Batch-20261228-064856
version: "1"
priority: Medium
created_date: "2026-12-28"
---

# Part 07: scored cases, batch 1 (c01 to c10)

Source: ./source.md
Goal: ten scored cases (five planted, five clean) are saved as plain files, confirmed by the named second reader, listed in the case list, and pass the case checker.

## Constraints

- F is `.dev/eval-workspaces/exp-find-then-disprove/`. `F/SPEC.md` wins over `F/DESIGN.md`. Only files under F and `.dev/tasks/` change; no change under `src/`; nothing under `.claude/`, `.dev/issues/` or `F/private/` is staged.
- Fewer than 1,500 counted changed lines without `.dev/tasks/` (estimate about 1,200: cases 1,050, records 30, code and tests 100, documents 15). Measure before anything is committed; at 1,500, tell the coordinator and split into c01 to c05 and c06 to c10.
- The worker and every agent it starts plant and prepare; none of them writes a ruling or a label, and none starts the reader. Only the coordinator starts the reader.
- The seed stays 441723584. A candidate is skipped only by a line appended to `F/draw/rejections.jsonl` with its rule, one at a time in slot order.
- Planted code is stored as text and is never run. No model call by any code. No model name in code, tests or documents; a ruling's `made_by` names its maker, as the case format requires.
- The pilot cases, their records and `F/review/review-packet.md` do not change. No case c11 to c30, no label, no analysis plan, no freeze.

## Phase 1: Tests and case files

## Task 1: Write the batch tests and save the ten cases' task text and change

Write `F/tests/test_batch_cases.py` first, for batch 1 and reusable for later batches: the case list holds ten scored cases `c01` to `c10`, five planted and five clean, exactly two of the planted with `safety` true and of two different `kind` values, each with a confirmed ruling; no two from one package unless the record's `note` says why; `F/draw/draw.jsonl` and each record's kind, package, task, snapshots and note equal a fresh `draw.assign` from the seed, candidates and rejections; each planted Python file compiles (reuse `compile_planted` of `F/tests/test_pilot_cases.py`, and `bash -n` for a planted shell file). In `F/tests/test_pilot_cases.py`, limit the pilot packet test's defect count and checks to the pilot ids, since `F/review/defects.jsonl` gains lines. Save the failing run. Then, for each slot c01 to c10, trim the task text with `F/prepare_cases.py trim` (the plan read from its last commit when it is packed away) and write `F/cases/scored/<id>/change.diff` from `candidates.diff_text`. Reject by `F/TRIMMING.md` rules 5 and 6, a missing snapshot, a secret match, text that instructs a reviewer, a planted slot with no added line that can take a defect, or a security slot with no place for a security or data-loss defect; redraw and repeat until all ten slots hold a usable case.

Acceptance criteria:
- Each of the ten folders holds only `task.md` and `change.diff`, keeps at least one criterion, and with its record line is within 130 lines and 24 KB.
- A saved run shows that each `task.md` equals the trim command's output and each `change.diff` equals `diff_text`'s output before planting (`./artifacts/t1-proof.md`); removals with their one-line reasons are in `./artifacts/t1-trim.md`, and every rejection line names its rule.
- Every remaining criterion of a clean case can be judged from its shown change (rule 6), with one sentence per clean case saying why in `./artifacts/t1-trim.md`.
- `./artifacts/t1-red.md` holds the failing run of the new tests.

## Phase 2: Planting and the reader's packet

## Task 2: Plant the five defects and write the reader's packet outside the repository

Depends on: Task 1

In each planted case's `change.diff`, change added lines so that there is one defect that a syntax check would not show and that changes what the program does when it runs; two are security or data-loss defects of different kinds (c-slots the draw marks `safety`). Append one line per planted case to `F/review/defects.jsonl` (kind, safety, original lines, one sentence on the wrong result that is true as worded, accepted places of the planted lines plus 3 shown lines each side). Add an `--out <file>` option to `F/review_packet.py` (today it always writes `F/review/review-packet.md`), with a test, and write the packet of c01 to c10 to a new folder outside the repository that holds only that file.

Acceptance criteria:
- Each planted diff passes `casecheck.diff_rule` and `casecheck.place_rule`, and its planted Python or shell file passes the syntax check, saved as `./artifacts/t2-plant.md`.
- For each planted case `./artifacts/t2-plant.md` or `./artifacts/t2-effect.md` states the input that now gives a different result, with the file and line that reads it.
- At least one of the two security or data-loss defects is described by none of the nine words of the existing scan (FR-07 asks two over the whole set of five).
- The packet holds no `index` line, wrong result, kind, seed or checkout path; its sha256 and line count are in `./artifacts/t2-packet.md`; `F/review/review-packet.md` is unchanged.
- `./artifacts/t2-red.md` holds the failing run of the `--out` test.

## Phase 3: Rulings and the case list

## Task 3: Take the named reader's rulings and record the batch

Depends on: Task 2

Send the coordinator the packet copy's path and wait. Append the reader's lines unchanged to `F/review/rulings.jsonl`. A rejected case is rejected in `F/draw/rejections.jsonl` with the reader's reason, replaced by the draw's next spare through Tasks 1 and 2, and sent again as a packet of the replaced ids only. Then add the ten records to `F/cases/case-list.jsonl` with `formats.write_records`, keeping the header and the three pilot records, update the lines of `F/README.md` that describe the cases and the packet program, and add `tests/test_batch_cases.py` to the model-name test list of `F/tests/test_run_step.py`.

Acceptance criteria:
- Each record's `ruling` copies the reader's line with no change, and no ruling is written before the reader answered.
- `uv run python F/check_cases.py F/cases` exits 0, and `uv run pytest F -q`, `make lint` and `uv run ruff check F` pass, each saved under `./artifacts/t3-*.md`; `make verify-sync` is run and saved with its known local-only failures; `make test` is left to the hosted checks.
- `./artifacts/t3-counts.md` holds added, deleted and total counted lines (below 1,500), and the pull request text lists the trimming removals' file, the rejections and both line counts.
