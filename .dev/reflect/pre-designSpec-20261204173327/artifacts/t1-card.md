# Tier 1 reflection card (UC-1, pre-execution review of a plan against its design)

Subject: tasklist `.dev/tasks/to-do/TASK-WF-designSpec-20261204-172756/TASK-WF-designSpec-20261204-172756.md` (15 tasks, 6 phases) against its design `.dev/tasks/to-do/TASK-WF-designSpec-20261204-172756/source.md` (byte-identical copy of the component design for issue 1183).

## Coverage (deterministic, from artifacts/coverage-run.txt)

- Parsed ids (regex `R-/REQ-/SPEC-/T-`, fences skipped): 23 test ids in the design (T-01..T-10, T-12..T-14, T-16..T-20, T-23..T-27). All 23 appear in the tasklist (exact match). `coverage_pct` 1.0.
- Inferred rows (Pass 2): 20 quote-pinned rows from the design's interface contracts (line numbers in `source.md`); 15 match a task by the containment rule (>= 0.6), 5 do not: INF-001 (`_raise_route` signature, 0.583), INF-011 (base-relative jq acceptance, 0.583), INF-015 (acceptance matrix of 16 rows as reviewer checklist, 0.417), INF-017 (stale table falls back to worker total, 0.545), INF-019 (evidence decision record, dated note, corrected paths, 0.444). `coverage_pct_union` 0.8837 (38 of 43).
- `inferred_count` (20) is not greater than `parsed_count` (23): no parse-density guard.

## Structural signals

- S_scope 15 tasklist items; S_domains 3 or more (code under `src/`, tests under `tests/`, docs and evidence under `docs/` and `.dev/`); S_dev_density 5/43 = 0.116 (union).

## Findings (my own reading, grounded in files I read)

- F1 (Medium) Task 15 stages "files under `src/`, `docs/`, `tests/` and `.dev/`" with an ambiguous clause ("of those folders' changed paths"). The reflect output folder `.dev/reflect/` is not git-ignored (`git check-ignore` printed nothing), so a broad `.dev/` add could stage review output. The task should list the staging paths explicitly.
- F2 (Medium) Task 6 deliberately leaves `tests/estimate/test_estimate_table.py -k shipped` and the apply test at lines 593 to 596 red until Task 13. Tasks 7 to 12 do not edit `refs/estimate.md`, so regeneration could run right after Task 6 and shorten the red window; a per-task executor review of Tasks 6 to 12 would otherwise see failing tests.
- F3 (Note) The acceptance matrix of `merged-requirements.md` (16 rows) is named by the design as the reviewer's checklist but no task references it (INF-015).
- F4 (Note) Task 1 carries nine new tests plus the end-to-end update; the size is large for one reviewable change but each test is named.
- F5 (Note) Task 8 and Task 9 quote the stale `to-do` path inside prose by design; they are forensic quotes of the text being replaced.
- No Regression-class finding; no requirement was found silently dropped. FR-012 is withdrawn in the requirements and FR-014 appears only inside the range "FR-013 to FR-015" of the design; Task 11 covers it.

## Verification state

- The plan passed the workflow quality gate checks run by grep (no numbered or checkbox lines, tasks 1..15 contiguous, every task has acceptance criteria, dependencies point to lower tasks) and a pre-check (23 named files exist, 0 unresolved symbols).
- Not verified: no test was run (nothing executable exists yet); the line numbers cited in tasks were read at the current base.

Self-reported confidence: 0.86 (coverage and grounding strong; two medium findings; semantic fit of five unmapped inferred rows not checked by a second reader).
