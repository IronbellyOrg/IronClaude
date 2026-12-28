# Part 07 of issue 1671: scored cases, batch 1 of 3 (c01 to c10)

F is `.dev/eval-workspaces/exp-find-then-disprove/`. `F/SPEC.md` wins over `F/DESIGN.md`. Part text: `.dev/issues/1671/sub-issues/07-case-batch-1.md` (deliverable 7 of SPEC.md section 6; FR-01 to FR-09, FR-32, FR-33, decision 4, NFR-01 to NFR-04, NFR-09). Part 06 (the pilot cases) is merged and set the pattern.

## Reader (coordinator, in writing, 2026-12-28)

"a fresh claude-sonnet-5-6 session that I start, which plants no defect, is not the tested model (muse-ember-1.1) and is not GLM 5.4. You never start it." and, for this part, "with the same reader rules (you never start the reader; no labels or rulings from a session that planted)". The worker plants, so neither it nor any agent it starts writes a ruling.

## What to build

1. The draw is the one of part 06: seed 441723584, `F/draw/draw.jsonl`, `F/draw/candidates.jsonl`, `F/draw/rejections.jsonl` (append only, a slot holder only, one at a time in slot order). The seed does not change. Slots c01 to c10 today: five planted (c03, c05, c07, c09, c10; c03 and c07 are security or data loss) and five clean.
2. For each slot: trim the task text by `F/TRIMMING.md` with `F/prepare_cases.py trim` (the plan of an old package can be read from its last commit), export the change with `candidates.diff_text`, and save `F/cases/scored/<id>/task.md` and `change.diff`. At most 130 lines and 24 KB per case with its record line. A candidate that cannot be used is rejected by a written rule (rules 5 and 6 of TRIMMING.md, a missing snapshot, a secret pattern, text that instructs a reviewer, or a planted slot with no added line that can take the defect; a security slot whose change has no place for such a defect).
3. Planted cases: one defect each that a syntax check would not show, on at least one added line, with a real effect when the program runs. The case list records kind, safety, original lines, one sentence on the wrong result (true as worded) and accepted places. The two security or data-loss defects are of two different kinds. Planted code is stored as text and never run; added Python still compiles and shell passes `bash -n`.
4. Hand-off to the reader: `F/review_packet.py` writes a packet for c01 to c10 outside the repository (or under `F/private/`), alone in a new folder; `index` lines and the wrong result are left out. The committed pilot packet `F/review/review-packet.md` stays as it is. The packet is over 1,000 lines, so it is not committed; its sha256 is recorded in the task package (NFR-04). The coordinator starts the reader and returns one JSON line per case. A rejected case is rejected, replaced by the next spare and reviewed again.
5. Append the ten records to `F/cases/case-list.jsonl`, the ten defects lines to `F/review/defects.jsonl` (planted only) and the reader's lines to `F/review/rulings.jsonl`, keeping the pilot records. Tests (failing first): the batch has ten cases, five planted and five clean, exactly two security or data-loss defects of two kinds, each with a confirmed ruling; no two cases of the batch from one package without a recorded reason; the draw file and these records equal a fresh draw; planted Python compiles. `F/check_cases.py F/cases` passes.

## Limits

Only F and `.dev/tasks/` change. Fewer than 1,500 counted changed lines without `.dev/tasks/`; if it would reach 1,500, split into two pull requests (c01 to c05, c06 to c10) before opening. No model call by any code. No model name in code or tests. One pull request, "Refs IronbellyOrg/IronClaude#1671 (part 07)", no closing word. No follow-up issues. Not in this piece: c11 to c30, labels, the analysis plan, the freeze, and the later condition that model inputs drop `index` lines.

## Revision 1

- Replaces package: TASK-WF-part07Batch-20261228-064856 (archived under .dev/tasks/archive/TASK-WF-part07Batch-20261228-064856/)
- Review report: .dev/reflect/coordinator-part07Batch-20261228065100/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
