---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part08Batch-20261228-181534
version: "1"
priority: Medium
created_date: "2026-12-28"
---

# Part 08: scored cases, batch 2 (c11 to c20)

Source: ./source.md
Goal: ten more scored cases (five planted, five clean) are saved as plain files, confirmed by the named second reader, listed in the case list, and pass the case checker.

## Constraints

- F is `.dev/eval-workspaces/exp-find-then-disprove/`. `F/SPEC.md` wins over `F/DESIGN.md`. Only files under F and `.dev/tasks/` change; no change under `src/`; nothing under `.claude/`, `.dev/issues/` or `F/private/` is staged.
- Fewer than 1,500 counted changed lines without `.dev/tasks/` (batch 1 was 1,069). Measure before anything is committed; at 1,500, tell the coordinator and split into c11 to c15 and c16 to c20.
- The worker and every agent it starts plant and prepare; none of them writes a ruling or a label, and none starts the reader. Only the coordinator starts the reader.
- The seed stays 441723584. A candidate is skipped only by a line appended to `F/draw/rejections.jsonl` with its rule, one at a time in slot order.
- Planted code is stored as text and is never run. No model call by any code. No model name in code, tests, documents or pull request text; a ruling's `made_by` names its maker, as the case format requires.
- Cases c01 to c10, the pilot cases, their records, `F/review/review-packet.md`, `F/TRIMMING.md` rules and every program under F stay as they are. No case c21 to c30, no label, no analysis plan, no freeze.
- A case file is exported once and planted once. A later change to one case writes only that case's file; no step re-exports a planted `change.diff`.

## Phase 1: Tests and case files

## Task 1: Add batch 2 to the batch tests and save the ten cases' task text and change

In `F/tests/test_batch_cases.py`, first add `2: (c11 to c20, 2)` to `BATCHES` (line 16) and one test that no two scored records of the case list share the same package and task. Save the failing run. Then, for each slot c11 to c20 of `F/draw/draw.jsonl`, trim the task text with `ftd.trim.trim` (`F/ftd/trim.py:49`; the plan is read from its last commit when it is packed away) and write `F/cases/scored/<id>/change.diff` from `candidates.diff_text` (`F/ftd/candidates.py:76`). Trim by `F/TRIMMING.md` rules 1 to 4: a bullet that says a test passes or fails or that a tool runs clean is removed whole; so is a bullet about a file or a whole-file fact that the change does not show, and a Start state bullet. Reject by rules 5 to 7, a missing snapshot, a secret match, text that instructs a reviewer, a planted slot with no added line that can take a defect, or a security slot with no place for a security or data-loss defect; redraw and repeat until all ten slots hold a usable case. Rule 7 covers planted cases too: the unplanted change may break no kept bullet.

Acceptance criteria:
- Each of the ten folders holds only `task.md` and `change.diff`, keeps at least one criterion, and with its record line is within 130 lines and 24 KB.
- A saved run, made before planting, shows that each `task.md` equals the trim output and each `change.diff` equals `diff_text`'s output (`./artifacts/t1-proof.md`); removals with their one-line reasons are in `./artifacts/t1-trim.md`, and every rejection line names its rule.
- For every case, clean or planted, `./artifacts/t1-trim.md` holds one line per kept criterion and constraint saying that the shown change does not break it by itself; for every clean case it also says why each kept criterion can be judged from the shown change.
- `./artifacts/t1-red.md` holds the failing run of the new tests.

## Phase 2: Planting and the reader's packet

## Task 2: Plant the five defects and write the reader's packet outside the repository

Depends on: Task 1

In each planted case's `change.diff` (slots the draw marks `planted`), change added lines only, keeping their number, so that there is one defect that a syntax check would not show and that changes what the program does when it runs; the two `safety` slots get security or data-loss defects of two different kinds. No added comment gives the defect away. Append one line per planted case to `F/review/defects.jsonl` (kind, safety, original lines, one sentence on the wrong result that is true as worded, accepted places of the planted lines plus 3 shown lines each side). Record the sha256 of every case file in `./artifacts/t2-hashes.md`, and again after any later write of one (F1). Then write the packet of c11 to c20 with `F/review_packet.py c11 ... c20 --out <new folder>/packet.md`, the folder outside the repository and holding only that file.

Acceptance criteria:
- Each planted diff passes `casecheck.diff_rule` and `casecheck.place_rule`, and its planted Python or shell file passes the syntax check, saved as `./artifacts/t2-plant.md`.
- For each planted case `./artifacts/t2-plant.md` states the input that now gives a different result, with the file and line that reads it.
- At least one of the two security or data-loss defects is described by none of the nine words of the existing scan (FR-07).
- A saved check, run on the written packet, finds in it every planted line of `F/review/defects.jsonl` for c11 to c20, finds that each planted slot has at least one such line (F1), that each case's `task.md` and `change.diff` match the sha256 recorded for them when last written (F1), that each planted `change.diff` differs from a fresh `diff_text` export in exactly the planted lines, and that each clean one does not differ (`./artifacts/t2-packet.md`, with the packet's sha256 and line count).
- The packet holds no `index` line, wrong result, kind, seed or checkout path.

## Phase 3: Rulings and the case list

## Task 3: Take the named reader's rulings and record the batch

Depends on: Task 2

Send the coordinator the packet's path and wait. Append the reader's lines unchanged to `F/review/rulings.jsonl`. A rejected case is rejected in `F/draw/rejections.jsonl` with the reader's reason, replaced by the draw's next spare through Tasks 1 and 2, and sent again as a packet of the replaced ids only, checked as in Task 2. A case whose saved text changes for any reason is sent to the reader again. Then add the ten records to `F/cases/case-list.jsonl` with `formats.write_records`, keeping the header and the earlier records, and add the batch 2 lines to `F/README.md`.

Acceptance criteria:
- Each record's `ruling` copies `verdict`, `made_by` and `date` unchanged from the reader's line for the saved text of that case, with `reader` set to `named second reader`, and no ruling is written before the reader answered.
- `uv run python F/check_cases.py F/cases` exits 0, and `uv run pytest F -q`, `make lint` and `uv run ruff check F` pass, each saved under `./artifacts/t3-*.md`; `make verify-sync` is run and saved with its known local-only failures; `make test` is left to the hosted checks, which must pass on the pull request (F2).
- `./artifacts/t3-counts.md` holds added, deleted and total counted lines (below 1,500), and the pull request text lists the trimming removals' file, the rejections and both line counts.
- Every path listed by `git diff --name-only origin/integration...HEAD` is under F or `.dev/tasks/` (R2:F3).
