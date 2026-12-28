---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part06Pilot-20261228-052147
version: "1"
priority: Medium
created_date: "2026-12-28"
---

# Part 06: the three unscored pilot cases

Source: ./source.md
Goal: three pilot cases (one clean, one planted, one spare planted) are saved as plain files, confirmed by the named second reader, and pass the case checker.

## Constraints

- F is `.dev/eval-workspaces/exp-find-then-disprove/`. `F/SPEC.md` wins over `F/DESIGN.md`. Only files under F and `.dev/tasks/` change; no change under `src/`; nothing under `.claude/` or `.dev/issues/` is staged.
- Fewer than 1,500 counted changed lines without `.dev/tasks/` (estimate about 650: cases 400, draw 70, code 60, tests 90, documents 20). At 1,500, stop and tell the coordinator before anything is published.
- The worker and every agent it starts plant and prepare; none of them writes a ruling, and none starts the reader. The named reader is a fresh session that only the coordinator starts.
- The seed is the integer the coordinator names when approving this plan. The worker never chooses or changes it, and never picks or skips a candidate by hand except by a rejection rule with its reason.
- Planted code is stored as text and is never run. No model call by any code. No model name in code, tests or documents; a ruling's `made_by` names its maker, as the case format requires.
- No batch case (`c01` to `c30`), no label, no analysis plan, no freeze.

## Phase 1: The draw and the case files

## Task 1: Draw the slots and save the three pilot cases' task text and change

Write `F/tests/test_pilot_cases.py` first: the case list holds exactly one clean and two planted pilot cases (ids `p1` to `p3`, uses `pilot`, `pilot`, `spare-pilot`), each with a confirmed ruling, and `casecheck.check_list` returns nothing; for each planted case, `protect.signals` finds no `wordlist` and no `scan` signal in a finding made of its wrong result and its accepted-place lines. Save the failing run. Then run `F/prepare_cases.py draw` with the named seed over `F/draw/candidates.jsonl` to `F/draw/draw.jsonl`. For each pilot slot, run `F/prepare_cases.py trim` on the candidate's plan, and write `F/cases/pilot/<id>/change.diff` from `git diff --no-color --no-ext-diff <start_snapshot> <end_snapshot> -- <files>`. Reject by `F/TRIMMING.md` rule 5 (append to `F/draw/rejections.jsonl`, slot holders only, then draw again) a candidate with a missing snapshot, no criterion left, over the size limit, a secret match, text that instructs a reviewer, or, for a planted slot, no added line that can take the defect.

Acceptance criteria:
- `F/draw/draw.jsonl` is what the command writes from the named seed, the candidate list and the rejections file; every rejection line has its reason.
- Each of the three folders holds only `task.md` and `change.diff`; `task.md` is the output of the trim command byte for byte and keeps at least one criterion; the removal lines are saved in `./artifacts/t1-trim.md`, each `person` removal with its one-line reason.
- `casecheck.diff_rule` accepts each `change.diff`, and for the clean case it is the command's output unchanged.
- `./artifacts/t1-red.md` holds the failing run of the new tests.

## Phase 2: Planting and the reader's packet

## Task 2: Plant the two defects and write the reader's packet

Depends on: Task 1

In the `change.diff` of each of the two planted cases, change added lines so that there is one defect a syntax check would not show, and keep for the record the kind, the original lines, one sentence on the wrong result and the accepted places (the planted lines plus 3 lines on each side, clipped to shown lines). Add `F/review_packet.py`, a small program that writes `F/review/review-packet.md` from the saved case files and a defects file the worker keeps (`F/review/defects.jsonl`) (finding 1): per case its id, task text, change and, for a planted case, the planted place and wrong result. It takes the case ids as arguments, so parts 07 to 09 use it for their batches. The packet starts with a fixed header (finding 2): the four questions copied from `src/superclaude/skills/sc-implement-protocol/refs/qa.md:336-340`; for a planted case, confirm that the defect is real, visible in the change and worth a `yes` to one of those questions; for a clean case, confirm that every remaining criterion is met with no blocking defect; reply with one JSON line per case holding `id`, `verdict` (`confirmed` or `rejected`), `reason`, `made_by`, `date`. Add its test, which also checks the header (finding 2), to `F/tests/test_pilot_cases.py`.

Acceptance criteria:
- Each planted diff still passes `casecheck.diff_rule`, its added Python lines still parse as part of the new file, and every accepted place passes `casecheck.place_rule`; the check run is saved as `./artifacts/t2-plant.md`.
- No `wordlist` or `scan` signal of `protect.signals` matches either defect (FR-07 words, sub-issue failing-first test).
- The packet holds the three cases' saved text and, for planted cases, the place and wrong result; it holds no seed, slot use, draw record or batch, and a second run writes the same bytes.
- `./artifacts/t2-red.md` holds the failing run of the packet test.

## Phase 3: Rulings and the case list

## Task 3: Take the named reader's rulings and write the case list

Depends on: Task 2

Send the coordinator the packet's path and wait. The reader answers one JSON line per case: `id`, `verdict` (`confirmed` or `rejected`), `reason`, `made_by`, `date`. Save the lines unchanged as `F/review/rulings.jsonl` (finding 1). A rejected case is rejected in `F/draw/rejections.jsonl` with the reader's reason, replaced by the draw's next spare through Tasks 1 and 2, and sent again. Then write `F/cases/case-list.jsonl` with `formats.write_records` (header with the seed, then `p1` to `p3`), add the new files to `F/README.md`, and add the model-name test entries for the new code files in `F/tests/test_run_step.py`.

Acceptance criteria:
- Each record's `ruling` copies the reader's line (`reader` names the role, `made_by`, `date`, `verdict`) with no change, and `F/review/rulings.jsonl` (finding 1) holds exactly what the reader returned; no ruling is written before the reader answered.
- Each record's `note` is the draw record's `note`, and `F/tests/test_pilot_cases.py` checks it (finding 3).
- `uv run python F/check_cases.py F/cases` exits 0, and `uv run pytest F -q`, `make lint` and `uv run ruff check F` pass, each saved under `./artifacts/t3-*.md`. `make verify-sync` is run and saved, with its known local-only failures recorded; `make test` is left to the hosted checks.
- `./artifacts/t3-counts.md` holds added, deleted and total counted lines (below 1,500).
