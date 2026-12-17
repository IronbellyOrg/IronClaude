```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 1
confidence_calibrated: 0.64
citations_total: 20
citations_revalidated: 20
citations_dropped: 6
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
finding_counts: {blocking: 1, label_high: 0, medium: 0, note: 5}
```

# Reflect report (pre-execution): driver fixes after the second independent check, plan TASK-WF-driverFixesVerif-20261217-073530

Spec: `.dev/tasks/to-do/TASK-WF-driverFixesVerif-20261217-073530/source.md`. Tasklist: `.dev/tasks/to-do/TASK-WF-driverFixesVerif-20261217-073530/TASK-WF-driverFixesVerif-20261217-073530.md`.
Depth: quick (Tier 1), pinned by `--depth quick`. The rubric would escalate (calibrated 0.64 is below 0.85, and `coverage_degraded: parsed-sparse` fired because the spec labels three items and holds ten more requirement-shaped statements); the pin wins with this WARN. The card and its check files are in `artifacts/` (`tier1-card.md`, `calibration.md` content as returned by the calibrator and recorded below, `evidence-validation.md`).

Calibration: the `confidence-calibrator` agent graded 0.70, 0.80, 0.60, 0.55, 0.55, mean 0.64 (the card said 0.88). It had no Write tool, so its table is quoted here. The `evidence-validator` agent re-read 20 citations and dropped 6 (INF-001 to INF-006 cited `source.md:15`; the quoted text sits at lines 17, 19, 20, 21 and 23). The drops are line numbers on true statements; the corrected lines are in this report. Because citations were dropped, `status` is `partial`.

## Coverage

3 of 3 parsed requirements (B-1, M-1, B-2) and 13 of 13 in the union (10 inferred sub-requirements) map to a task: B-1 to Tasks 1 and 2, M-1 to Task 3, B-2 to Task 4. coverage_pct 1.00; coverage_pct_union 1.00.

## Findings

- F1 Blocking (Decision): the paired control of Task 2 (a file with the full header and an empty `pr_authors` cell still removes the snapshot's authors) describes old behaviour, so it passes on the code before the change. The plan's Constraints line "Every new test is run on the code before the change and shown to fail" and the second acceptance bullet of Task 2 ("The new tests fail on the code before the change and pass after it") both cover every new test, so the task's own reviewer must mark the acceptance bullet unmet, or the executor must invent a failing control. Evidence: `TASK-WF-driverFixesVerif-20261217-073530.md` line 23 (Constraints) and line 53 (Task 2 acceptance) against the paired-control sentence at line 49. The source keeps the control apart: `source.md` line 24 ("Each must fail on the old code. Add a paired control"). Fix: say in the Constraints line and in Task 2's second acceptance bullet that a paired control is the one kind of new test that passes before and after, and must be named as such in the task report.
- F2 Note: the second Task 2 test takes WEB-12 out of `plan/selection.tsv` only; `plan/assignment.tsv` and `plan/themes.tsv` still name it, and the calibrator did not confirm that `live` accepts that. The executor can add the missing plan files to the test setup without changing any acceptance bullet.
- F3 Note: the source says the session runs the closing checks and they are "not a task of its own"; the plan puts them in Constraints for the executor, as the earlier plans of this branch did. Same outcome.
- F4 Note: the Task 4 test checks wording of a design page, while the docstring of `tests/skills/test_iteration_plan_protocol.py` says its tests do not check the wording of prose. The design page is not skill prose; the test pins two sentences that were false.
- F5 Note: the Task 3 start-state line cites `closeout.py:408` (`status_text`), a coarse anchor on a true statement.
- F6 Note: the citation line numbers of INF-001 to INF-006 in the card (see above).

## Gate

One blocking finding: Wave 4R, surgical route, one fix cycle.
