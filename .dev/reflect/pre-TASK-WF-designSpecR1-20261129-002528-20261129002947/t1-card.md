# Tier 1 reflection card (UC-1, pre-execution), second review

Plan under review: `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md` (14 tasks, phase P0 only; the regenerated plan that replaces `TASK-WF-designSpec-20261128-231131`)
Driving spec: `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md` (the design of the first review plus section 12, the revision list)
First review: `.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/REPORT.md` (9 Blocking, 9 Medium, 1 Note, 6 HIGH invariant findings)
Self-reported confidence: 0.78 (not used as input to calibration)
Grounding: floor only (Glob, Grep, Read, Bash); codegraph is not usable (`graph:unlisted`).

## Coverage and acceptance

Parsed requirement ids: 0 in both files (the spec labels requirements `FR-n`, `O-n`, `DD-n`). Pass 2 produced 81 quote-pinned rows (the 56 of the first run, whose spec lines are unchanged, plus 25 for section 12 of the revised spec), none dropped (`artifacts/coverage-matrix.json`). 81 inferred rows exceed 0 parsed rows, so `coverage_degraded: parsed-sparse` forbids a Tier 1 stop.

- Union coverage by the containment rule: 47 of 81 matched, `coverage_pct_union` 0.5802, `S_dev_density` 0.4198 (first run: 0.3929 and 0.6071).
- 35 of the 81 rows belong to the deferred phases P1 to P3 (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:19`); 9 of them matched by word overlap only.
- 46 rows are P0. 38 matched (0.8261). The 8 unmatched P0 rows are INF-009, 035, 053, 054, 055 (delivered in substance, as in the first run) and INF-065, 066, 070 (rebuild after the registry exists, the saved commit for the scope check, the empty-population guard), which the plan delivers in Task 11, Task 1 and Task 14, and Task 5 (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:84`) in different words.
- The nine Blocking findings of the first review are each addressed in the new text: the scope check (Task 1 baseline at line 37, Task 14 `scope_check.py` at line 192), table rebuild-twice (Task 10 and Task 11 acceptance), proposal version and recording place (Task 14 body, line 192), first-commit acquisition and start resolution (Task 4, line 71, and Task 8, line 120), the manifest hash moved to Task 6 (line 95), thin status at floors 5, 10 and 15 (Tasks 12 and 13), gap rule and thresholds in the manifest (Task 6, line 95), the widened Constraint (line 22), and the classifier handoff (Task 11, line 155).

## Findings and risks

- G1, Medium: the scope baseline of Task 1 holds only untracked and ignored lists and the commit hash (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:37`), but `scope_check.py` lists tracked changes against that commit (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:192`). A tracked file that is already modified when Task 1 runs shows in that list and the check fails unless its path lies under an allowed prefix. At review time `git status --porcelain` showed ` M docs/memory/reflect/deviation-patterns-IronClaude.md` (an allowed prefix), but any other session's tracked edit would fail the check. Fix: also save `git diff --name-only HEAD` with a hash of each listed file as a fourth baseline file, and subtract it.
- G2, Medium: "this package" in the allowed prefixes of `scope_check.py` (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:192`) is not tied to a name. `/sc:implement` moves the package to `.dev/tasks/done/` after its final review, so a later run of the check would flag the package folder. Fix: take the package name from the `slug` of the plan's frontmatter and allow both `to-do` and `done` locations.
- G3, Medium: Task 11 (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:155`) now creates the registry, the classifier and the per-claim table, extends `table.py` (Task 10) and `build_dataset.py` (Tasks 6 and 8), rebuilds the dataset under a new identifier, adds a dataset-wide test and re-runs the table, in one task with five acceptance bullets. A change to two earlier tools and the rebuild belong in their own task so that the executor's per-task review sees one change at a time. Fix: split the extension and rebuild into a task after the classifier task.
- G4, Note: the first snapshot (no registry) stays on disk next to the second (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:155`), and Task 9 names the first (line 131) while Tasks 12 to 14 read the second; the proposal must say which identifier each figure comes from. Fix: Task 14 acceptance requires that every figure names its snapshot identifier.
- G5, Note: the edit history of claim comments is acquired and not read by any task (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:71`); the first review settled this as required acquisition (R:169), so it is not a defect.

Risks that remain by design: active hours stay null for most records older than the 30-day transcript retention; the plan reports the count (Tasks 8, 10 and 12).

## Structure and tech debt

- Dependency lines are acyclic and name only lower tasks (Task 7 now depends on Task 3, Task 9 on Tasks 3 and 8).
- No module name shadows the standard library; tests sit next to the tools and the plan states why (line 21).
- The deferral of P1 to P3 is recorded as a decision with a trigger (line 19).

## Recommendations

- R1: extend the baseline of Task 1 (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:37`) with the tracked-changes baseline; verify with a dry run that edits a tracked file before Task 1 and shows the check still passes.
- R2: name the package by `slug` in `scope_check.py` (line 192); verify with a test that moves the package folder to `done/` and re-runs the check.
- R3: split Task 11 (line 155) into the classifier task and a rebuild task; verify that each task has its own acceptance block.
