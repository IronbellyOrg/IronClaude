# T1 reflection card (UC-1, pre-execution, re-review of a regenerated plan)

Spec: .dev/tasks/to-do/TASK-WF-issueSummaryRev1-20261211-034019/source.md (the old source plus a "Revision 1" section that lists the prior findings)
Tasklist: .dev/tasks/to-do/TASK-WF-issueSummaryRev1-20261211-034019/TASK-WF-issueSummaryRev1-20261211-034019.md
Baseline (archived first plan): .dev/tasks/archive/TASK-WF-issueSummary-20261211-031039/TASK-WF-issueSummary-20261211-031039.md
diff -w baseline vs candidate: .dev/reflect/pre-issueSummaryRev1-20261211034304/artifacts/plan.diff
Prior review: .dev/reflect/pre-issueSummary-20261211031749/REPORT.md and adversarial/merged-verdict.yaml (five blocking findings M-1 to M-5, four Medium M-6 to M-9, three Notes)
Grounding: Grep/Read floor (codegraph index stale, graph:stale).

## Coverage matrix

| Requirement | source | Tasks | Status |
|---|---|---|---|
| REQ-1088001 | parsed (source.md:52) | 1, 3, 5, 7, 14, 15, 16, 17 | covered |
| REQ-1088002 | parsed (source.md:53) | 2, 3, 4, 15 | covered |
| REQ-1088003 | parsed (source.md:54) | 7, 8, 9, 13, 17 | covered |
| REQ-1088004 | parsed (source.md:55) | 4, 5, 16 | covered |
| REQ-1088005 | parsed (source.md:56) | 5, 6, 8 to 17 | covered |
| INF rows (entry-only flags, skill text and tests in both copies, extra files from the accuracy check, coordination with issue 1053) | inferred | Constraints and Tasks 1 to 17 | covered |

coverage_pct 1.00 (parsed), 1.00 (union). Structural signals: S_scope 17, S_domains 3 (code, docs, tests), S_dev_density 0.00. Rule 4 escalates to Tier 2.

## Prior blockers, orchestrator check against the new plan text (the reviewers decide independently)

- M-1 (Task 4 acceptance, refs/result.md "escalations entry"): the new Task 4 leaves lines 27 and 29 and allows them in its acceptance search.
- M-2 (Task 6, PROVENANCE.md:84): the new Task 6 keeps "never-as-worker entry" and allows it in both copies.
- M-3 (Task 15 search): now Task 16, with narrow terms (ENTRY, FAKE_ENTRY, report-entry, --issue-open, argv item "entry") and the three unrelated hit groups named as allowed.
- M-4 (selector with bare entry): now Task 15 removes the seven parametrized cases and the not-merged usage test in the same task, and its selector has no bare entry term.
- M-5 (stale classification key): new Task 14 deletes the key in tests/skills/test_worker_contract.py; Task 17 runs that file and `make test`.
- Medium M-6 to M-9 and notes M-10 to M-12 are addressed in Tasks 2, 5, 11, 12, 15 and 17 (item-count phrases, both `== 18` pins, the rebase re-run, the pinned step (d) phrase).

## Risks the orchestrator could not settle without running anything

- Task 17 requires `make test` to pass; the baseline of the full suite was not run, so an unrelated failing test would make that criterion unreachable (unverified).
- The provenance test compares the line-range labels of PROVENANCE.md rows with section 2.1 rows of the design doc; Tasks 6 and 11 now say to keep labels.
