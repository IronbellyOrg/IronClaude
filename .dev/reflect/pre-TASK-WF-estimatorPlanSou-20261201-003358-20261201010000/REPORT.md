# Reflect report (pre-execution): estimator plan for issue 721

- Plan: `.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-003358/TASK-WF-estimatorPlanSou-20261201-003358.md`
- Spec: `.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-003358/source.md`
- Mode: pre. Tier reached: 1, by an explicit `--tier 1` pin. This is a departure from the default (`auto`): the heterogeneous Tier 2 ensemble was out of budget for this run, so this review is weaker against self-confirmation than a default run. The default run would have escalated (the spec has no labelled ids, so the parse-density guard fires; three domains are touched; the blind calibration gave 0.81, below the 0.85 floor).
- Status: partial (2 citations dropped by the evidence gate; this REPORT.md was written by the orchestrator from the reviewer's returned text because the reviewer's write of this file name was refused).
- Verdict on the plan: FAIL, 4 blocking findings.
- finding_counts: blocking 4, label_high 6, medium 9, note 3.
- Artifacts: `t1-card.md`, `artifacts/coverage-matrix.md`, `artifacts/inferred-rows.json`, `artifacts/citation-checks.md`, `artifacts/evidence-validation.md`, `artifacts/calibration.md`, `artifacts/tier_decision.yaml`, `return-contract.yaml`, `audit.log`, in this folder.

## Coverage

0 labelled requirement ids; 42 inferred requirement rows, every quote checked verbatim against the spec. The matcher mapped 31 of 42 (union coverage 0.7381, deviation density 0.2619). Of the 11 unmapped rows, 8 are covered by a Constraint or a task and 3 are real gaps: spec-listed tests with no task, the Orca link-flag ban, and the rule that `.dev/tasks/` is always staged.

## Citations

30 of the plan's `path:line` claims were checked against the code: 27 hold, 1 is off by one line, 2 are false (the evidence of blocking findings B1 and B2). The evidence gate re-read 150 of 152 citations and dropped 2.

## Blocking findings

- B1, Task 1 (plan line 32): it moves `transcripts.py`, which imports `build_dataset`, a module only Task 2 moves (`transcripts.py:30`, `:163`). Task 1's own acceptance criterion (`test_transcripts.py`) cannot pass.
- B2, Task 2 (plan line 44): it promotes `backtest_baseline.py`, but `findings_figures.py` stays under `.dev/`, and `backtest_baseline.py:33` imports it and calls eleven of its helpers (`:107`, `:202`, `:420`, `:431`, `:451`, `:458`, `:482`, `:486`, `:488`, `:627`, `:632`). The byte-identical render the task requires cannot come from the package. The moved `test_classify_paths.py:13` has the same problem with `per_claim`.
- B3, Task 13 (plan line 180): the unchanged-text test reads `git show HEAD:`; once the label is committed, HEAD holds it, so the test is green only until the commit (`claim.md:82` has no label at HEAD today).
- B4, Task 8 (plan line 115), also Tasks 14 and 15: `working_time` and `projected_hours` cannot be produced under the shipped constants. With the floor `null` every class is thin and FR-23 forbids any median; when a class does qualify, `working_time` is up to five figures, so choosing one means choosing an idle threshold or clock end, both owner values. Clay's requirements R2-1 and R2-2 are met only on fixtures that set a floor.

## Medium findings (HIGH-labelled marked)

- M1: `__file__.parents[1]` anchors in 8 moved test files and `backtest_baseline.py:642` break after the move; `test_gh_calls.py:16` would scan an empty folder and pass without scanning.
- M2 (HIGH): `.dev/estimation/` is untracked, and tests at plan lines 48, 82, 85, 104 and 202 read it, so CI fails; the `git diff --stat` check at plan line 38 cannot see untracked files.
- M3: spec-listed tests with no task: FR-19, FR-22 (`Estimate check:`), FR-27, FR-37 over the agent's input list, FR-39, and the one real spawn (FR-42).
- M4: Task 5's table header omits `source_commit`, `repositories_covered`, `dataset_sha256` and other fields that Task 8 validates.
- M5 (HIGH): `definitions_sha256` covers `refs/estimate.md`, which also holds the constants block, so every edit by Clay of an owner value makes every claim record `no table:`.
- M6: the guard hook has no channel to learn the run identifier (plan line 151). [INFERRED]
- M7: `isolation: instruction-only` (plan lines 151 and 190) has no writer; `apply` has no flag for it.
- M8: R2-1 says "larger projection", but the evidence shows Bug complex at 10.651 hours against medium at 15.928 (ratio 0.669, thin); Task 15 calls R2-1 met.
- M9 (LOW): the constants block in Task 4 ends with `...` and puts `.dev/` paths in `refs/estimate.md`, which the plan forbids for installed primitives.

## Notes

- N1: Tasks 6, 9 and 14 omit `make sync-dev` and `make verify-sync`; Task 11 has them but lacks the `src/superclaude` grep.
- N2: the FR-46 and FR-16 fixtures are narrower than the requirements; `issue-summary.md` has 24 lines, not 25.
- N3: the plan's Constraints omit the Orca link-flag ban, the `/sc:pr-submit --monitor 3` route and the `.dev/tasks/` staging rule.

## Recommendations (P0)

- Task 1: move `transcripts.py` and its test to the task that moves `build_dataset`, or order the promotion by the real import graph.
- Task 2: promote the eleven `findings_figures` helpers into the package, or drop `backtest` from the promotion and the command group.
- Task 13: pin the six step-3 sentences as literals instead of reading `git show HEAD:`.
- Task 8: state that `projected_hours` is `null`, with the missing owner values named in the basis, while `floor`, `primary_idle_s` or the clock end is `null`, and name the one figure used when they are set.
