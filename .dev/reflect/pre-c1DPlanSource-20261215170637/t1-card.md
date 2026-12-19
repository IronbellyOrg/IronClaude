# T1 reflection card (UC-1, pre-execution)

Spec: `.dev/tasks/to-do/TASK-WF-c1DPlanSource-20261215-170234/source.md` (R-1 to R-10 plus facts checked at head `519bba5da`).
Tasklist: `.dev/tasks/to-do/TASK-WF-c1DPlanSource-20261215-170234/TASK-WF-c1DPlanSource-20261215-170234.md` (9 tasks, 4 phases).

## Coverage (Step 1B.0 two-pass extraction)

Pass 1 (regex) found ten labelled ids in the spec, `R-1` to `R-10` (source.md lines 22 to 31). Exact-id matching against the plan: R-1 (Task 1, Goal), R-2 (Tasks 1 and 2), R-3 (Tasks 7 and 8), R-4 (Tasks 4, 5, 6), R-5 (Tasks 3 and 7), R-6 (Tasks 1 and 2, Goal), R-7 and R-10 (Task 9, Goal). `R-8` and `R-9` do not appear in the plan as tokens: the plan writes the range "R-7 to R-10" in the Goal and in Task 9's heading, and the matcher has no rule for "to" ranges, so both are `none`. In substance R-8 is Task 9's record of the C-1c fallback and R-9 is the plan's Constraints section. [INFERRED]

Pass 2 found five requirement-shaped spans outside every parsed span:

| id | verbatim quote | match | best task, ratio |
|---|---|---|---|
| INF-001 | "The driver's behaviour is NOT changed, and neither is the planning skill." (source.md:1) | none | Task 7, 0.30 |
| INF-002 | "every finding below is fixed, and the text is made true to the code" (source.md:1) | none | Task 5, 0.25 |
| INF-003 | "Result file `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1d.md` (stub first)" (source.md:1) | containment | Task 9, 1.00 |
| INF-004 | "A failure that also occurs on the base is judged against the recorded run" (source.md:38) | containment | Task 9, 0.90 |
| INF-005 | "must stay byte-identical to each other" (source.md:11) | containment | Task 8, 0.70 |

`coverage_pct = 0.8000` (8 of 10 parsed), `coverage_pct_union = 0.7333` (11 of 15), `unmapped_requirements = [R-8, R-9]`, `unmapped_requirements_union = [R-8, R-9, INF-001, INF-002]`, `S_dev_density = 0.2667`. `inferred_count (5) < parsed_count (10)`: no parse-density guard. INF-001 and INF-002 are plan-wide statements; the plan's Constraints (lines 19 to 21) and Goal (line 15) carry them, which the single-task matcher cannot see. [INFERRED]

## Tier signals

`S_scope = 9` tasks, `S_domains = 4` (code: tests and skill text; docs: design page; config: `error-codes.json`; tests). Rule 3 and 3a do not apply (UC-1). First match in section 5.3 order: rule 4 (`S_domains >= 3`), which also satisfies rule 5 (`S_dev_density 0.2667 > 0.20`). Tier 2.

## Persona slices

### analyzer slice (deviation and risk)

- Likely defect in Task 2, bullet 4 (the source scan): it says the scan of `Path(plan_run)` and `Path(planning_run_dir)` expressions finds today `iterclick.py` with `handoff` and `state.py` with `clickup`. At head, `iterclick.py` has `Path(plan_run) / "handoff" / "features" / ...` (line 2342) and also `Path(plan_run).is_dir()` (line 937), which joins no name; `state.py` `write_contract` (line 770) builds `base = Path(planning_run_dir)` and joins `"clickup"` on the variable `base` in the next lines, so a regex on `Path(planning_run_dir) / "..."` finds no join in `state.py`. The table the plan names may not be reproducible as worded.
- Task 2, bullet 3: the behaviour test of `_feature_files` pins only that the driver uses `handoff/features/<id>.md`; the plan says it also fails when the driver "starts using another planning-run file", which only the scan (bullet 4) could do.
- Task 7 and R-4: R-4 says any design row that repeats a reworded sentence is made equal; Task 5 edits data, `refs/errors.md` and SKILL.md rows, Task 7 edits only the rows it names. No task edits a design row found by the Task 4 audit, and Task 7 does not depend on Tasks 4 and 5.
- Task 7, the "router" acceptance (about line 119 of the plan): "the two uses at lines 125 and 127" are the same use in the page (line 125) and the copy (line 127).
- Source R-6 says the `.tmp-` clause may also sit in the `config.lock.json` and `keys.tsv` blocks "where it is a whole-file claim"; `_files_under` (`inputs.py:325-332`) filters only `cards`, `plan` and `handoff` (`plan_hash` at line 346), so those two blocks are named files and need no clause. Task 1 limits the clause to the three blocks, which agrees with the code.
- The brief's M-3 asks to correct the page and both copies; Task 7 checks first whether any design line allows a receipt after a failed read at S9, and Task 8 copies the tracked copy over the planning worktree copy. No new file outside the allowed write is touched.

### qa slice (coverage and acceptance)

- Every task has `Acceptance criteria:` with at least one bullet; `Depends on` names only lower tasks; no checkbox or numbered line; the gate checks hold (grep).
- The files and symbols the tasks name exist at head `519bba5da` (pre-check in `artifacts/codegraph-grounding.md`), with one correction already made: `tests/commands/test_frontmatter_delimiters.py`.
- R-8 and R-9 are covered in substance (Task 9 and the Constraints) but not named by id.
- The brief's items: M-1 Task 1; M-2 Tasks 1 and 2; M-3 Tasks 7 and 8; M-4 Tasks 4 to 6; N-1 Tasks 3 and 7 (page line 103 deliberately kept as a quotation, listed as a deviation in Task 9); N-4 Tasks 1 and 2; N-2, N-3 skipped and recorded (Task 9); N-5 Task 2; M-5 the plan Constraints and Task 9.
- Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

### refactorer slice (structure)

- Order: Task 2 after Task 1 (the ref before its pin), Task 5 after 4, Task 6 after 5, Task 8 after 7, Task 9 after 2, 3, 6, 8. Task 3 is independent and small; Task 7 is independent of Tasks 4 to 6.
- Task 9 does six things (sync, lint, tests, result file, staging, hand-off note); the commit and push happen after the executor ends, as in C-1c.
- Task 2 adds four mechanisms (a table, a driver-use check, a behaviour test, a source scan) to one test module; the plan keeps the existing layout for `check_read_section`.
