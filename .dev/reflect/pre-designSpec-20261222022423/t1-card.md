---
card: t1-reflection-card
mode: pre
claim_class: static_defect
evidence_class: source-read
self_reported_confidence: 0.80
spec: .dev/tasks/to-do/TASK-WF-designSpec-20261222-022013/source.md
tasklist: .dev/tasks/to-do/TASK-WF-designSpec-20261222-022013/TASK-WF-designSpec-20261222-022013.md
---

# Tier 1 reflection card (UC-1): plan for one ruff version source

## Scope and method

The plan (12 tasks, 5 phases) was read in full against the spec (184 lines). The coverage numbers come from the two-pass extraction in `artifacts/coverage-matrix.yaml` and `artifacts/coverage-summary.yaml` (same folder as this card). Every finding below cites plan or spec lines; claims I did not check against the repository are tagged [INFERRED].

## Coverage

- Parsed requirements: 8 (REQ-618001 to REQ-618006, plus REQ-1 and REQ-13, which are references to another document at `source.md:3`); 6 matched; `coverage_pct` 0.7500 (parsed only), without the two reference tokens 6 of 6.
- Inferred requirements (Pass 2): 83 quote-pinned rows, 73 matched, 10 unmapped (INF-002, 004, 005, 007, 037, 053, 056, 076, 081, 082); `coverage_pct_union` 0.8681; `S_dev_density` 0.1319; `coverage_degraded: parsed-sparse` (83 inferred > 8 parsed).
- Every issue criterion has a `Covers:` line (plan lines 34, 54, 71, 85, 112, 130, 143, 161, 177, 190, 205, 220): REQ-618001 on tasks 1, 2, 7 and 12; REQ-618002 on 5, 6, 7 and 12; REQ-618003 on 2, 3, 9, 10 and 12; REQ-618004 on 11; REQ-618005 on 3, 4, 8, 9 and 11; REQ-618006 on 9 and 12.
- Structural signals: `S_scope` 12 tasks; `S_domains` at least 4 (configuration, CI workflow, tests, installed skill text and docs).

## Findings

F1 (blocking, unpassable check). Task 5 (`## Task 5`, plan line 92, `Depends on: Task 2` at line 94) lists the acceptance bullet "`uvx pre-commit run ruff-format --all-files` exits 0 after the reformat task" (plan line 116). The reformat is Task 11 (plan line 199), which depends on Tasks 2, 8, 9 and 10 only (line 201). When Task 5 is done, the six Markdown files are still unformatted (spec baseline: 6 files flagged, `source.md:145`), so the hook would rewrite them and exit 1, and the check cannot pass inside its own task. The same bullet also lets Task 5 alter the six in-scope files that Task 11 owns (the hook's `files:` filter, plan line 107, excludes `repro/boundary_fork_repro.py`).

F2 (medium, unpassable check). Task 11 acceptance (plan line 209) says "`git diff --stat` for this task touches only the seven listed paths". The working tree at that point also holds the edits of Tasks 1 to 10 (new files, pyproject, workflow, Makefile, tests, docs), so a plain `git diff --stat` lists them all; the bullet has no baseline.

F3 (medium, missing requirement). The spec's verification table has a full-suite row ("`make test`, run alone, once", `source.md:153`) and a mode row ("`git ls-files -s scripts/ruff.sh` ... `100755`", `source.md:150`). No task carries either as an acceptance bullet (Task 2 checks only `test -x`, plan line 57; the matrix maps the mode row, INF-073, to Task 2 by word overlap at 0.8889, which this card overrides because no bullet checks `100755`); INF-076 is unmapped in the matrix. The executor owns final whole-plan verification, so the full-suite row is acceptable to leave out, but the mode row is a deliverable property of Task 2.

F4 (note). Task 3's last bullet (plan line 77) depends on a pull-request CI run, which does not exist while the tasks are implemented.

F5 (note). Task 11 (plan line 210) uses `uv run python -m py_compile`; the project rule names bare `python -m` as forbidden, so `uv run python -c "import ast, pathlib; ast.parse(pathlib.Path('repro/boundary_fork_repro.py').read_text())"` is the safer form.

F6 (note). `REQ-1` and `REQ-13` are mechanically parsed requirement ids that no task can cover (extraction note in `artifacts/coverage-summary.yaml`); they lower `coverage_pct` to 0.75 without any plan gap.

## Risk register

- Blast radius of Task 2 (the launcher): Tasks 3, 4, 5, 6, 9, 10 and 11 depend on it (plan lines 67, 81, 94, 122, 173, 186, 201), so a defect in it fails the CI lint job, `make lint`, the hook and both ruff tests together.
- Task 7 removes ruff from the dev extra; it depends on Task 6 (plan line 139), which moves the two tests to the launcher, so the order protects them. `tests/cli/eval/test_claude_process_adapter.py` already fails here today without ruff in the venv [INFERRED from spec `source.md:74` and the observed `No module named ruff` of this checkout's venv; the test itself was not run].
- The frozen scorers: Task 5's `--force-exclude` and Task 11's untouched-status check protect them; an unchecked path would change their hashes.
- Network: the first `uvx` run of a version needs the package index (spec section 11, item 2).

## Best-practice compliance

Grade 4 of 5: tasks name real files and anchors, acceptance criteria are observable and every criterion is covered; the grade loses one point for the two checks that cannot pass as written (F1, F2).

## Recommendations

- R1: move the `uvx pre-commit run ruff-format --all-files` bullet from Task 5 (plan line 116) to Task 11's acceptance criteria, and give Task 5 a check that works at its own time (the `grep` and YAML parse bullets stay).
- R2: reword Task 11's `git diff --stat` bullet (plan line 209) as a comparison against the state before the task, for example "the files changed by the format run, listed by `git status --porcelain`, are exactly the seven paths that the format check flagged".
- R3: add `git ls-files -s scripts/ruff.sh` printing `100755` (after staging) or `git ls-files --stage` guidance to Task 2's acceptance criteria, as the spec's mode row requires.
- R4: replace `python -m py_compile` in Task 11 with the `uv run python -c` form of F5.
