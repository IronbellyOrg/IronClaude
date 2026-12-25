# Tier 1 reflection card (mode pre)

Run: pre-buildSubIssue188-20261225154726. Plan under review: `.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md` (134 lines). Source: `.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/source.md` (1 line), which points at `.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md` (the sub-issue), `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` (the specification) and `.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md` (the design).

## Coverage and acceptance

Pass 1 (labelled ids): 0 ids in `source.md` (the pattern needs `R-`, `REQ-`, `SPEC-` or `T-` at a word start; `FR-1` does not match). Pass 2 (inferred): 10 rows, all from `source.md:1`. Parsed 0, inferred 10: `coverage_degraded: parsed-sparse`, so no Tier 1 stop is allowed.

| Id | Quote from source.md:1 | Matched task | Method |
|---|---|---|---|
| INF-001 | "add cases.py (selection rule, seeded draw, archive save and restore, case inputs)" | Task 1, Task 3, Task 5 | containment |
| INF-002 | "run.py with the commands prepare and save" | Task 2, Task 4 | containment |
| INF-003 | "frozen/cases.json" | Task 2 | containment |
| INF-004 | "frozen/snapshots.json" | Task 4, Task 7 | containment |
| INF-005 | "tests/test_cases.py" | Task 1 | containment |
| INF-006 | "exactly as .dev/issues/1670/sub-issues/01-cases-pin-draw-save.md says" | Tasks 1 to 7 | containment |
| INF-007 | "following the specification ... (sections 5.5, 5.9, FR-1 to FR-4) and the design ... (sections 3 to 5)" | Constraints, Tasks 1 to 5 | containment |
| INF-008 | "No model call." | Constraints (plan line 21) | containment |
| INF-009 | "No file under src/ changes." | Constraints (plan line 20) | containment |
| INF-010 | "Also add the specification files ... to the same change ..., leaving generated records over 1000 lines out of the commit." | Task 6 | containment |

coverage_pct: null (no parsed id). coverage_pct_union: 1.0 (10 of 10). S_dev_density: 0.0.

Sub-issue acceptance checks against the plan (sub-issue lines 30 to 36):

- Check 1 (prepare writes the file and prints both counts): Task 2 (plan line 60).
- Check 2 (two runs give the same bytes): Task 2 (plan line 61).
- Check 3 (three archives per selected case, each restores to its tree id): Tasks 3, 4 and 7. The plan lets two cases share one file when they share a tree id (plan line 89), so the count of files can be below 42.
- Check 4 (every sha256 in snapshots.json): Task 4 and Task 7.
- Check 5 (no archive shows as a file to commit): Task 7 (plan line 132).
- Check 6 (coordinator confirms a second copy): Task 7 (plan line 133).
- Check 7 (the test command passes): Tasks 1, 3, 5, 7.

The seven failing-first tests of the sub-issue (lines 40 to 46) each appear as an acceptance bullet: Task 1 (excluded rows, third case, draw), Task 3 (round trip, missing snapshot, damaged archive), Task 5 (text after Steps).

## Deviations and risks (root-cause section)

- F1. The sub-issue (line 26) says "The starting list of snapshot ids is `.dev/issues/1670/worker-spec/snapshot-list.tsv`". No task reads that list or compares the drawn snapshot ids with it. A case found by the live census but absent from the list would have snapshots that the coordinator's protecting refs do not cover, and nothing would report it.
- F2. The plan defines an archive as a pack file (plan line 25) and gives a measured reason. The specification (section 5.9) and the sub-issue only say "archive"; the choice is inside the wording, but it changes disk use and what the coordinator copies. It should be named to the coordinator before approval.
- F3. The specification (section 5.5) says an invalid case "is replaced by the next reserve, with the reason recorded". The plan writes `replaced` as an empty list (Task 2) and gives `save` an option `--case` (Task 4), but no task writes a replacement into `frozen/cases.json`. The sub-issue does not list replacement among its deliverables; a later part may own it.
- F4. `eligible` adds three conditions that the sub-issue's rule does not list (`complete`, `review2`, `ac_block`, plan line 40). On the saved census they change no count (26 with and without), but they are an addition to the stated rule.
- F5. Task 7 depends on a person outside the run (the coordinator). If no reply comes, the plan cannot finish; the plan says the task then stays open (plan line 127), which is honest but leaves the change without `frozen/snapshots.json`.
- F6. `draw` applies the cap in draw order (plan line 42). The specification does not say which two cases of a package are kept; the plan's reading is unbiased but is a choice.
- F7. [INFERRED] The restore proof (read the tree into the index and write it back) proves every object is present only if the write step checks object presence; the plan does not say so in words.

## Structure section

- 4 phases, 7 tasks, numbered 1 to 7; every `Depends on:` names a lower task. Two tasks add a command and carry a `Start state: none` bullet (plan lines 64 and 95).
- New code stays in one folder; one existing module is imported, none is changed.
- Size: the plan sets its own limit (300 lines of code, 250 of tests, plan line 29) inside the folder budget of 1,300 lines for all eight parts.

## Recommendations

- R1 (for F1): in Task 2, add an acceptance bullet that the log names every snapshot id of the 14 selected cases that is not in `.dev/issues/1670/worker-spec/snapshot-list.tsv`. Verifier: `./artifacts/t2-prepare.log` holds the comparison.
- R2 (for F2, F5): name the pack format and the coordinator's run in the plan approval request. Verifier: the request text.
- R3 (for F3): say in Task 4 which part writes a replacement into `frozen/cases.json`, or defer it by name. Verifier: the plan text.
