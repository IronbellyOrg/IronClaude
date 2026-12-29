# Part 08 of issue 1671: scored cases, batch 2 of 3 (c11 to c20)

F is `.dev/eval-workspaces/exp-find-then-disprove/`. `F/SPEC.md` wins over `F/DESIGN.md`. Part text: comment 8076103531 on issue 1671 (deliverable 8 of SPEC.md section 6; FR-01 to FR-09, FR-32, FR-33, NFR-01 to NFR-04, NFR-09). Part 07 (batch 1, c01 to c10) is merged and set the pattern; its plan is `.dev/tasks/done/TASK-WF-part07Batch-20261228-065114/`.

## Reader (coordinator, in writing, 2026-12-28)

"The named second reader is the same as for part 07: I run a fresh claude-sonnet-5-6 session on your packet." and "Carry over the part 07 lessons (trimming rule 7, no bullet claiming a test passes, check the plant is in the packet before you send it)." The worker plants, so neither it nor any agent it starts writes a ruling or starts the reader.

## What to build

1. The draw of part 01: seed 441723584, `F/draw/draw.jsonl`. Slots c11 to c20 today: c11, c12, c15, c16, c20 planted (c11 and c15 are security or data loss); c13, c14, c17, c18, c19 clean. `F/draw/rejections.jsonl` is append only: a slot holder only, one at a time in slot order.
2. For each slot: trim the task text by `F/TRIMMING.md` (rules 1 to 7) with `ftd.trim` or `F/prepare_cases.py trim` (the plan of an old package is read from its last commit), export the change with `candidates.diff_text`, and save `F/cases/scored/<id>/task.md` and `change.diff`. At most 130 lines and 24 KB per case with its record line.
3. Trimming lessons of part 07, applied before any reader sees a case, to every criterion of every case: a bullet that says a test passes or fails or that a tool runs clean is removed whole (rule 3); a bullet about a file or a whole-file fact that the change does not show is removed; a Start state bullet is removed; a candidate whose shown change breaks a kept criterion or constraint by itself is rejected (rule 7); a clean case with a criterion that cannot be judged from its change is rejected (rule 6); a case with no criterion left is rejected.
4. Planted cases: one defect each that a syntax check would not show, on at least one added line, the number of added lines kept, with a real effect when the program runs and no telltale comment. The two security or data-loss defects are of two different kinds. Planted code is stored as text and never run; added Python still compiles and shell passes `bash -n`.
5. Export and plant happen once. Any later step that rewrites a case file writes only that file, and never re-exports a planted `change.diff`. Before every packet is sent, a check reads the packet and finds each planted line of the cases in it, and finds no planted case without one. The same check compares every case file with its recorded hash.
6. Hand-off to the reader: `F/review_packet.py <ids> --out <new folder>/packet.md` outside the repository; `index` lines and the wrong result are left out. Its sha256 and line count go into the task package. The coordinator starts the reader and returns one JSON line per case. A rejected case is rejected, replaced by the next spare and reviewed again.
7. Append the ten records to `F/cases/case-list.jsonl`, the planted lines to `F/review/defects.jsonl` and the reader's lines unchanged to `F/review/rulings.jsonl`, keeping the earlier records. Tests, failing first: add batch 2 to `BATCHES` in `F/tests/test_batch_cases.py` (ten cases, five planted and five clean, two security or data-loss defects of two kinds, confirmed rulings, the draw matches, planted files compile), and add the check that no finished task (package and task) appears in two batches. `F/check_cases.py F/cases` passes.

## Limits

Only F and `.dev/tasks/` change. Fewer than 1,500 counted changed lines without `.dev/tasks/`; if it would reach 1,500, split into two pull requests (c11 to c15, c16 to c20) before opening. No model call by any code. No model name in code, tests, documents or pull request text (a ruling's `made_by` names its maker). One pull request, "Refs IronbellyOrg/IronClaude#1671 (part 08)", no closing word. No follow-up issues. Nothing under `.claude/` or `src/` changes. Not in this piece: c01 to c10 and the pilot cases, c21 to c30, labels, the analysis plan, the freeze, and the later removal of `index` lines from model inputs.

## Revision 1

- Replaces package: TASK-WF-part08Batch-20261228-181048 (archived under .dev/tasks/archive/TASK-WF-part08Batch-20261228-181048/)
- Review report: .dev/reflect/coordinator-part08Batch-20261228181200/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part08Batch-20261228-181339 (archived under .dev/tasks/archive/TASK-WF-part08Batch-20261228-181339/)
- Review report: .dev/reflect/rereview-part08Batch-20261228181500/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 3

- Replaces package: TASK-WF-part08Batch-20261228-181534 (archived under .dev/tasks/archive/TASK-WF-part08Batch-20261228-181534/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reflect/o1-1671-p08-20261228T181707Z/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
