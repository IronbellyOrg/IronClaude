# Reflect report (UC-1, pre-execution)

**Mode**: pre | **Tier reached**: 2 | **Status**: success | **Verdict**: PASS (0 Blocking, 3 Medium, 4 Note)
**Spec**: .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-012141/source.md
**Plan**: .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-012141/TASK-WF-remediationSourc-20261222-012141.md
**Calibrated confidence**: 0.88 | **Convergence**: 1.0 (adversarial merge) | **Citations**: 29 checked, 0 dropped

## In plain words

Background: this is the advisory review of the plan that moves the run and homes folder creation after the suite and eval-id checks in `eval_run`. Three reviewers read it against the live code and an adversarial merge settled their disagreement.
What each answer does: No answer needed. The plan is sound as written; three real weaknesses (no type-check step, no format check, too narrow a test list) are repaired in the workflow's one Medium pass.
Risks: none for the code change itself. The weaknesses only mean an executor could finish every written step and still miss a type error, a format failure in CI, or the test that pins the allowlist-before-homes ordering.

## Coverage

Spec requirement labels: 0 parsed, 10 inferred (coverage_degraded: parsed-sparse, so the run went to Tier 2). All 10 map to a task (coverage_pct_union 1.00). Matrix: .dev/reflect/pre-remediationSourc-20261222012303/artifacts/coverage-matrix.md.

## Findings (merged card: .dev/reflect/pre-remediationSourc-20261222012303/adversarial/merged-output.md)

- M-1 (Medium): no task runs a type check although source.md:30 says "No new lint or type errors introduced" and pyproject.toml:221 configures mypy; Task 5 (plan line 79) runs only `ruff check`. Reviewer 2 graded it Blocking; the merge graded it Medium because the diff is a statement reorder (plan line 35) and no CI job or Makefile target runs mypy (.github/workflows/test.yml:100-106), so no named decision or number rests on it.
- M-2 (Medium): Task 5 omits `ruff format --check`, which CI runs (.github/workflows/test.yml:104-106).
- M-3 (Medium): Task 1's pytest command (plan line 34) omits tests/cli/eval/test_home_isolation_extend.py, whose `test_eval_run_extends_allowlist_before_mkdir` (:538) pins the allowlist-before-homes-mkdir order; it passes under the new order. Plan line 28 lists only test_no_mcp_skip.py as a dependent.
- N-1 (Note): the coverage matrix has no rows for the spec constraints (traceability only).
- N-2 (Note): Task 4 "names the loader error" should pin the text `SchemaError` (commands.py:1795, loader.py:288-293, :379).
- N-3 (Note): Task 4 cites the wrong import source for SUITE_LOADER_ERROR_EXIT_CODE (test_schema_id_rejection.py:72-75 imports it from superclaude.cli.eval; loader.py:336 defines it).
- N-4 (Note): test_eval_run_no_mcp_skips_mcp_evals_end_to_end is skipped today (test_no_mcp_skip.py:506-513, it needs the text `capability_gate:` in eval_run); it is not a valid-run guard, and a comment containing that text would un-skip it.

Corrections to the merged card found by the evidence gate: Makefile:48-50 `lint` runs `lint-architecture` then `ruff check .` (neither runs mypy), not "ruff only".

## Process notes

- t2_engine_requested: panel, effective: legacy (gateway environment, rule D4). Reviewers: sonnet-class analyzer (PASS), haiku-class qa (FAIL, Blocking QA-1), opus-class refactorer (PASS, 1 Medium, 1 Note). Reviewer 2's self-report named a non-Claude model (identity_mismatch_suspected).
- Calibration was inline (calibrator_diversity: degraded); tests were not run by anyone.
- No memory files were written (docs/memory/reflect/ is tracked; writing it would widen the change beyond the plan's file list).

## Follow-up candidates (Medium findings, not blocking)

M-1, M-2, M-3 above.

## Findings block

The Medium findings in the machine-readable form that the workflow Medium pass reads (the reflect legacy path has no such block of its own; this one is written from the merged card).

```findings-v2
{"id":"M-1","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 5 runs ruff check but no step checks that no new type errors are introduced, although source.md:30 asks for it and pyproject.toml:221 configures mypy.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261222-012141/TASK-WF-remediationSourc-20261222-012141.md","line_start":79,"line_end":79,"quote":"reports no new errors"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261222-012141/source.md","line_start":30,"line_end":30}]}
{"id":"M-2","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 5 omits ruff format --check, which CI runs (.github/workflows/test.yml:104-106), so new or edited tests can fail the CI format check.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261222-012141/TASK-WF-remediationSourc-20261222-012141.md","line_start":79,"line_end":79,"quote":"including the unchanged valid-run tests"}]}
{"id":"M-3","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 1 acceptance runs 3 test files and omits tests/cli/eval/test_home_isolation_extend.py, whose test_eval_run_extends_allowlist_before_mkdir (:538) pins the allowlist-before-homes-mkdir order named in Task 1.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261222-012141/TASK-WF-remediationSourc-20261222-012141.md","line_start":34,"line_end":34,"quote":"tests/cli/eval/test_coverage_gate_integration.py -q` passes after the change"}]}
```
