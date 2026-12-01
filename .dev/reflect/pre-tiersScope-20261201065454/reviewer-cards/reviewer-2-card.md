# Reviewer 2 card (qa, haiku)

Saved by the orchestrator from the reviewer's returned message (complete).

**Verdict: FAIL.** Two required instructions are missing from the plan.

## Findings

### F1: Blocking (Decision), plugin test omits the README exemption
Task 7 directs the new test to compare every plugin Markdown file, without excluding `README.md` as the spec requires. There is no plugin README today, so this is a required test-behaviour mismatch, not a claim that the current files would fail.
- **Evidence:** .dev/tasks/to-do/TASK-WF-tiersScope-20261201-064958/source.md:16; .dev/tasks/to-do/TASK-WF-tiersScope-20261201-064958/TASK-WF-tiersScope-20261201-064958.md:91.
- **What changes if corrected:** The test explicitly skips README documentation instead of treating it as an agent definition.
- **Confidence:** 0.96.

### F2: Blocking (Missing), a required caller re-check has no task
The spec explicitly requires reading and re-checking the retry protocol's known adviser calls. Task 1 replaces that instruction with a workflow-reviser check; its sweep searches only the 12 moved agents, so it does not ensure the unrelated `implement-retry-adviser` calls are inspected. The coverage matrix also omits this requirement-bearing span while marking the inventory covered.
- **Evidence:** source.md:17; TASK-WF-tiersScope-20261201-064958.md:28; .dev/reflect/pre-tiersScope-20261201065454/artifacts/coverage-matrix.md:18.
- **What changes if corrected:** Before editing, the executor reads the retry launch rules and records why those overrides do not belong to the 12-agent migration.
- **Confidence:** 0.98.

### F3: Note, coverage matrix omits the permitted edit locations
The first sentence of the spec's edit-location constraint has no coverage row. The plan does preserve this restriction, so the omission affects the coverage record, not the planned implementation.
- **Evidence:** source.md:25; TASK-WF-tiersScope-20261201-064958.md:21; coverage-matrix.md:25.
- **What changes if corrected:** The matrix records the edit-location restriction separately from synchronization and staging.
- **Confidence:** 0.99.

## Checked, no defect

- Repository searches found exactly the 12 named source agents on `sonnet`, and 22 plugin copies: 20 without a model line plus the two existing model-bearing copies. The 33-file staged-agent arithmetic is correct.
- The named focused test files and Makefile targets exist. The audit-scanner assertion is still `sonnet`, and Task 3 changes it in the same batch.
- Existing tests enforce byte equality for the workflow-reviser and retry-adviser plugin copies. The plan includes those checks.
- The stale final documentation sentence is at line 194, not the spec's historical line 150; the plan correctly uses 194.
- The live proof and pull-request work are explicitly outside the plan, so their absence from its tasks is not a defect.

## Self-assessed confidence

0.96

No commands or tests were run, and no files were changed. Runtime results remain unverified.
