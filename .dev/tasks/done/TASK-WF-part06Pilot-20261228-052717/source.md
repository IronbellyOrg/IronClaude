# Part 06 of issue 1671: the three unscored pilot cases

F is `.dev/eval-workspaces/exp-find-then-disprove/`. `F/SPEC.md` wins over `F/DESIGN.md`. Part text: `.dev/issues/1671/sub-issues/06-pilot-cases.md` (deliverable 6 of SPEC.md section 6; FR-01, FR-05, FR-06, FR-08, FR-09, FR-32, FR-33, NFR-01 to NFR-04, NFR-09).

## Named reader (coordinator, in writing, 2026-12-28)

"named reader, in writing, per SPEC FR-33: a fresh claude-sonnet-5-6 session that I start, which plants no defect, is not the tested model (muse-ember-1.1) and is not GLM 5.4. You never start it." and "No labels or rulings from any session that planted."

The worker plants, so the worker and every agent it starts never write a ruling, and the worker never starts the reader.

## What to build

1. The seeded draw: run `F/prepare_cases.py draw` with the integer seed the coordinator names, over `F/draw/candidates.jsonl`, to `F/draw/draw.jsonl`. Rejections go to `F/draw/rejections.jsonl` by the rule in `F/TRIMMING.md` (append only, a slot holder only). The same seed and draw serve parts 07 to 09. No seed is chosen by the worker.
2. For the three pilot slots p1 to p3: trim the task text (`F/prepare_cases.py trim`), export the change between the two snapshots as `change.diff` (only the candidate's files), and save `F/cases/pilot/<id>/task.md` and `change.diff`. A candidate whose snapshot objects are gone, that is too large, holds a secret pattern, holds instructions to a reviewer, or cannot take the planted defect is rejected and replaced by the draw's next spare. 4 of the 69 candidates have a missing snapshot today.
3. Planted cases (the planted pilot and the spare): one defect each, on at least one added line, not found by a syntax check, matched by neither the existing nine-word scan nor `F/wordlist.txt`. Planted code is stored as text and never run.
4. Hand-off to the reader: a review packet in F (a program writes it from the saved files) that holds, per case, the saved task text, the change and, for a planted case, the planted place and the wrong result; not whether any other case is planted, the draw or the seed. The reader returns one JSON line per case with id, verdict (confirmed or rejected), reason, made_by and date. The worker tells the coordinator when the packet is ready and copies the reader's answers into the rulings unchanged. A rejected case is replaced by the next spare and reviewed again.
   The plan drops the wrong result from the packet to follow FR-08 (coordinator, with the plan approval, 2026-12-28).
5. `F/cases/case-list.jsonl` with the three records in the format `F/ftd/formats.py` defines, and the tests of the part: one clean and two planted, all unscored, each with a ruling; neither planted defect matches the scan or the word list. Tests fail before the cases exist. `F/check_cases.py` passes.

## Limits

Only F and `.dev/tasks/` change. Fewer than 1,500 counted changed lines without `.dev/tasks/`; stop and tell the coordinator at 1,500. No model call by any code. No model name in code, tests or frozen files. One pull request, "Refs IronbellyOrg/IronClaude#1671 (part 06)", no closing word. Not in this piece: batches c01 to c30 (parts 07 to 09), labels, the analysis plan, the freeze.

## Revision 1

- Replaces package: TASK-WF-part06Pilot-20261228-051859 (archived under .dev/tasks/archive/TASK-WF-part06Pilot-20261228-051859/)
- Review report: .dev/reflect/coordinator-part06Pilot-20261228052100/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part06Pilot-20261228-052147 (archived under .dev/tasks/archive/TASK-WF-part06Pilot-20261228-052147/)
- Review report: .dev/reflect/coordinator-change-part06Pilot-20261228052700/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
