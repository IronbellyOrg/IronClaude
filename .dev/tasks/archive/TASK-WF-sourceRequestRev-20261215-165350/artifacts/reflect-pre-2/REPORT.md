# Plan review 2 (reflect UC-1, reduced form) of TASK-WF-sourceRequestRev-20261215-165350

Form: three read-only `reflect-reviewer` agents (opus R1 analyzer, sonnet R2 qa, haiku R3 refactorer), same reduced form as review 1 (no panel engine, no blind calibration pass, no adversarial debate; the grading and the merge of duplicates below were done by the orchestrator). Verdicts: R1 FAIL, R2 FAIL, R3 FAIL. Reviewers were not told the counts or findings of review 1.

Grading rule: a finding is Blocking only when correcting it changes a named decision, required behaviour, acceptance check or deliverable the plan rests on, or a required step is absent in substance, or following the plan would act outside scope; a defect of form (wrong label, wording) is a Note; any other real defect in substance is Medium. Duplicate findings across reviewers are merged into one id; findings of one class with one fix are merged.

## Blocking findings

- B1 (R3-F1, R1-F2 first part): Blocking (Missing). Task 16 edits `SKILL.md` (a rule read at session start) and cells of `data/error-codes.json`, and has no `- Start state:` bullet in its Acceptance criteria. The repo gate (`src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md:32`) requires one. Fix: add `- Start state: none, launch path unchanged: src/superclaude/commands/iteration-plan.md:56`.
- B2 (R3-F4, R1-F2 second part): Blocking (Missing). The source (What to do item 4) says: when the code looks wrong against the design, stop and write the question in the result; the plan has no stop rule for the independent read loop, so an executor can change prose to describe code that violates the design. Also `data/error-codes.json` cells are read by the driver (`closeout.py:46-60` builds the wait list from `exit == 5` and prints `when` and `effect`), so changing an `exit` cell to or from 5, or the `when` or `effect` of a waiting code, is a behaviour change and not a text fix. Fix: one shared constraint: preserve the code, record the conflict as a question for the design owner in the ledger and in the result, mark that item `stopped`, never make the text say the violation is correct; and any change of an `exit` cell to or from 5 or of the `when` or `effect` of a code with exit 5 goes to the questions section instead of being made.
- B3 (R2-F1): Blocking (Decision). The patch's hunk for `docs/designs/sc-iteration-plan.md` already holds the DV15 text, which contains claims no task compares with this branch and claims this branch's code contradicts (for example that rule 7 reads the picked-up mark from `ongoing.tsv` only, while `selection.py:310-318` and `:384` lay `plan-facts.tsv` over the snapshot), and I-2 evidence paths. Task 12 says to "add" DV15 and does not say to replace the patch's text. Fix: Task 12 replaces the patch's DV15 text; DV15 is written only from the `Requirements versus code` sections of the reads files of Tasks 7 and 8, Task 16's later additions, and the four named departures, each item naming its task; no I-2 evidence path; a criterion checks it.

## Medium findings

- M1 (R3-F3, R2-F2, R1-F3, and the Task 2 dependency): Depends-on lines are incomplete: Task 16 edits DV15 that Task 12 creates (add Task 12); Task 8 and Task 12 describe the collision detection of Task 2 (add Task 2).
- M2 (R3-F2, R1-F4): Task 12 reads a `Requirements versus code` section of `t9-reads.md` that Task 9 never writes. Fix: drop it from Task 12 (the revised design lists no assign difference) and say Tasks 7 and 8.
- M3 (R2-F3): Task 9's check `grep "lowest ratio"` finds nothing before any change and fails on correct text; the real slug `lowest-ratio` is in `assignment.py`. Fix: check that rule 7's row holds whole themes first, smallest first and the ceiling.
- M4 (R2-F4): the independent read loop saves counts only; the reader's reply is not saved and the mapping from `reflect-reviewer` grades (Blocking, Medium, Note) to `matters` and `note` is not given. Fix: save each reader's raw reply under `./artifacts/` and state the mapping (Blocking and Medium are `matters`, Note is `note`).
- M5 (R1-F1): Task 19 calls the theme-size cell hit (`E-ITER-THEME-TOO-LARGE`, "a theme exceeds the size limit") a hit of the second kind, which is "another skill's own real tests"; it is a real limit of the product on theme issue counts and not on a file. Fix: list it as a hit that names a real product limit on data, with its reason, outside the three kinds of file-size hit.
- M6 (R1-F5): Task 10's hard-edge criterion is a judgment with no expected count. Fix: one row in `dependencies.md` for each hard-edge site of `selection.py` (find them with `grep -n "hard" selection.py`), with the count written out.
- M7 (R1-F6): the command and user guide sentences named by verification items IA-D4, IA-D7 and IA-D36, IA-D37 (for example "--status is read-only") are read by no task. Fix: Task 11 checks them against the code.
- M8 (R1-F7): Task 12's grep includes `127` while the Q12 replacement text says the 127 was a misread brief. Fix: no hit states a size limit; every hit is listed with its reason.
- M9 (R2-F5, partly): Task 1 runs only four test files although `dir=` touches every verb line. Fix: Task 1 also runs `tests/skills/iteration_plan` and `tests/hooks/test_iterplan_worker_guard.py`.

## Notes

N1 (R2-F6) Task 19 delivers `t19-hits.md` and the synced copies; say so. N2 (R1-F8) `t13-reads.md` stub-first creation is covered by the constraint; name it in Task 13. N3 (R2-F7) cite cell text, not line numbers, in Task 4. N4 (R2-F8, R1-F9) selection rules are in `first_rules` and `decide`; rule 3's marker is `# 3, before rule 4`; match `# <n>` as a prefix. N5 (R2-F9) one ledger line per hunk with a fixed marker. N6 (R2-F10) add `tests/skills/test_worker_contract.py` to Task 11. N7 (R2-F11) state the `exit: null` to `none` mapping and name the intake raise site of `E-ITER-NO-REVIEW-ENGINE`. N8 (R1-F10) Task 12 explains the base head itself.

## Counts and route

finding_counts: blocking 3, label_high 0, medium 9, note 8. `remediate.py route` with these counts gives `surgical`.
