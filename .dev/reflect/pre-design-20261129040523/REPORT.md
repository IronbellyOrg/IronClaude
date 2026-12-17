# Reflect report (UC-1, pre-execution): issue 698 workflow plan

- Spec: `.dev/tasks/to-do/TASK-WF-design-20261129-040523/source.md` (sha256 c4fd0c7e...d8fa6)
- Tasklist: `.dev/tasks/to-do/TASK-WF-design-20261129-040523/TASK-WF-design-20261129-040523.md` (sha256 3e5c4795...b6c9)
- Tier reached: 1 (degraded from a required Tier 2; see Tier note)
- Method: Read of both files, Read and Grep of the named source files, codegraph readiness `fresh`. No code was run.
- Status: partial (Tier 2 required by the rubric and not run; see below)

## Tier note (read first)

The parsed-requirement count is 0 (the design has no labeled requirement ids) and the inferred count is 25, so the coverage guard `coverage_degraded: parsed-sparse` fired and the rubric forbids stopping at Tier 1. Tier 2 needs at least two distinct reviewer model classes. This session's own class (the sonnet alias) must be excluded as the executor, and the owner's standing rule forbids selecting the opus alias automatically, which leaves one class (haiku). The protocol's sanctioned result is a Tier 1 degrade with a warning, `executor_exclusion_degraded: true`. So this review is a single-agent pass plus the blind calibration and the evidence check below. It is weaker than the review the rubric asked for, and the verdict should be read that way.

## Coverage matrix (Pass 2, inferred rows; every row quotes the source)

| Id | Requirement (source quote) | Plan task | Match |
|---|---|---|---|
| INF-001 | "The three new arguments are required and keyword-only" (section 3, Interface) | Task 1 | covered |
| INF-002 | "Closed words: `no-approval`, `approval-invalid`, `approval-revoked`, `bad-approval-key`" | Task 1 | covered |
| INF-003 | "Step 2 runs before step 3, so a revoked row refuses even when `.ok` already exists" | Task 1 | covered |
| INF-004 | "No lock. Authorization is sampled when the row is read" (docstring and docs) | Task 1, Task 9 | covered |
| INF-005 | "`release-worker SESSION_ID APPROVALS_DIR --issue N --plan-hash H [--store S]`" | Task 2 | covered |
| INF-006 | "`_is_allowed_actor(account_id, approvers)` returns `account_id is not None and account_id in approvers`" | Task 4 | covered |
| INF-007 | Channel functions drop `assignees` and pass `actor_id` / `author_id` | Task 4 | covered |
| INF-008 | "`evaluate` keeps its signature, including `assignees`" | Task 4 | covered |
| INF-009 | "`_load_stage_inputs` returns ... minus `config.approval_excluded_ids`" | Task 5 | covered |
| INF-010 | Docs section 4 of the fu1 design with the two marker lines | Task 9 | covered |
| INF-011 | Guard note paragraph in `issue-pipeline-guard-g2.md` | Task 10 | covered |
| INF-012 | `cli-groups.md:84` new arguments and four words | Task 10 | covered |
| INF-013 | Reread the hook doc line 174 and the no-to doc line 57 | Task 11 | covered |
| INF-014 | `.dev/issues/698/decision-record.md` with options a to d and the later option | Task 12 | covered |
| INF-015 | Test group 1, release matrix | Task 3 | covered |
| INF-016 | Test group 2, predicate on both channels | Task 6 | covered |
| INF-017 | Parity test through `test_stage_status.py` | Task 7 | covered |
| INF-018 | Test group 3, guard chain | Task 8 | covered |
| INF-019 | Test group 4, docs marker test | Task 13 | covered |
| INF-020 | Migration steps | Task 9 | covered |
| INF-021 | "Does not stop" list carried into the docs | Task 9 | covered |
| INF-022 | No guard, session record, row key or approvers-file change | Constraints | covered |
| INF-023 | Fixture audit at `:108-109` and the other five ranges | Task 6 | covered |
| INF-024 | `issue-watcher.md` needs no edit | Task 11 | covered |
| INF-025 | Option (c) is owner-run work outside the repo | Constraints (OS-level split not built), Task 9 | covered |
| INF-026 | "Rollback is a revert; the two changes (release check; approver rule) revert separately; no row, session record, approvers file or guard script is rewritten" (section 9) | none | unmapped (found by the blind calibrator; added after the first draft) |

`coverage_pct` (parsed only) is null; `coverage_pct_union` is 25 of 26 (0.96). One unmapped row: INF-026.

## Findings

- Medium 1 (rollback, INF-026). The source's section 9 gives the rollback and the risk list, and no task writes them into the docs. Task 9 carries the migration steps but not the rollback sentence or the two risks. Consequence if corrected: the fu1 section 4 text would also say how to revert and that approvals which relied on assignment stall (fail closed). It names no decision or acceptance check that changes, so it is not blocking, and the protocol edits a plan only for blocking findings. Follow-up candidate: add "state the rollback and the two risks of source section 9" to Task 9.

The three below are Notes. None names a decision, an acceptance check or a safety boundary that would change.

- Note 1 (Task 7). The test needs a real watcher config file to call `_load_stage_inputs`; the plan names no helper. The watcher tests already build such files (`tests/issue_watch/test_cli.py` uses `write_config`), so the implementer can reuse it. [INFERRED: the helper's parameters were not read]
- Note 2 (Task 1). The plan imports `stage_predicates.STAGE` into `release.py`. This creates no import cycle: `stage_predicates.py` imports only `issue_watch.predicates` (`stage_predicates.py:42`). Grounded; no change needed.
- Note 3 (Task 8). The plan adds a no-row step to the chain test but does not say how the approvals fixture reaches `tests/hooks/test_launch_level_guard_worker.py`, which today builds only a launch store. The task says to build a real approvals directory and row, which is enough, but the helper would have to be imported from `tests/issue_pipeline/`. [INFERRED]

## Deviations

None to classify (pre-execution mode).

## Recommendation

Proceed to execution after the owner's go. Re-run this review at Tier 2 only if a second non-excluded reviewer class becomes available; until then this review is partial by design.

Blind calibration (agent run, haiku class, no formation context): calibrated confidence 0.67 (citation grounding 0.80, coverage 0.75, classification clarity 0.50, risk surface 0.60, actionability 0.70). It recommended escalation, which this report could not do (see Tier note). Its rollback finding is Medium 1 above; its point that "None to classify" is thin is accepted: in pre-execution mode there is no diff to classify, and the plan-versus-source differences are the Medium and Note findings above.

finding_counts: {blocking: 0, label_high: 0, medium: 1, note: 3}
