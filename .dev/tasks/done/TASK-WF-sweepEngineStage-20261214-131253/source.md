Sweep Engine stage 2 (issue 1347, which replaces closed issue 757): plan the work in this order: X-006 live send check, cron install, change watcher and the one wake send, contract text.

Inputs read for this plan: issue 1347 and issue 1210 (IronbellyOrg/IronClaude), docs/developer-guide/sweep-engine.md (follow-ups FU-1 to FU-9), .dev/brainstorms/20261204-issue-757-sweep-outside-session/design-spec.md (sections 6 to 9 become module internals; sections 10.1 to 10.4 are replaced by the engine tick) and merged-requirements.md (section 8, contract Edits 1 to 9; Edit 5 held until live check LC7 and open decision OD-2), and the investigation .dev/status-report/20261214/inv-757.md of the coordinator checkout.

Requirements (issue 1347 "Done when", plus the owner's brief of 2026-12-14):

- S1. Live send check X-006: prove that a process started by cron, outside any Orca session, can send one `status` message with `orca orchestration send --to run:<id>` to a scratch Run, and record the result. The plan builds the runbook and checks; it does not run the check.
- S2. Cron cutover (FU-4): the engine's documented cron line is installed so the engine tick runs the sweep module without a model, `crontab -l` shows the line and `superclaude engine status` reports healthy; the coordinator's in-chat recurring prompt is retired. The plan writes the runbook and does not install anything.
- S3. Quiet ticks (FU-2): a quiet tick produces no report file and spends no model tokens; every consumer of `report_path` is checked first.
- S4. Change watcher (FU-1): a third engine module reads the sweep payload in process, declares its own allowlist of exactly one message, and has its own tests; with the tests in `tests/engine` passing, including new tests for the quiet tick and the single wake.
- S5. The one wake send (FU-7, the send only): one `status` message whose first body line is `[SWEEP-CHANGE] <event id>`, sent only on a real change; the send is built so that a refused or uncertain send is retried, never lost and never doubled silently.
- S6. Contract text: the wording of WC-16 and "Liveness supervision" (Edits 1 to 9 of merged-requirements.md section 8) lands in the same pull request as the cron cutover, with `uv run pytest tests/skills/test_worker_contract.py -q` passing. Edit 5 stays held.
- S7. The chain map rows that cite 757 point at 1347.
- S8. Every live check, every step that installs a cron line, sends a wake or needs the owner's go is an owner gate in the plan; the plan and its executor never perform them. No push, no pull request, no issue write.

Not in this plan (named so nothing is dropped silently): the merged-pull-request check and the claim-without-worktree check (design Phase B, owner decision OD-6), dropping the implement-finished watcher (Phase C, OD-4), the timeout on every terminal read (FU-9), splitting probes.py (FU-3), removing re-exports (FU-5), helper fixes (FU-6), fail-open for every exception (FU-8), the ask net joining the tick and switching its Orca automation off (the rest of FU-7), Edit 5 and the 3 and 45 minute waits (LC7 and OD-2).

## Revision 1

- Replaces package: TASK-WF-sweepEngineStage-20261214-025726 (archived under .dev/tasks/archive/TASK-WF-sweepEngineStage-20261214-025726/)
- Review report: .dev/reflect/pre-sweepEngineStage-20261214-030300/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-sweepEngineStage-20261214-030656 (archived under .dev/tasks/archive/TASK-WF-sweepEngineStage-20261214-030656/)
- Review report: .dev/reflect/pre-sweepEngineStage-20261214-030300/review-2.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-sweepEngineStage-20261214-031115 (archived under .dev/tasks/archive/TASK-WF-sweepEngineStage-20261214-031115/)
- Review report: .dev/reflect/pre-sweepEngineStage-20261214-030300/repair-brief-4.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 4

- Replaces package: TASK-WF-sweepEngineStage-20261214-130533 (archived under .dev/tasks/archive/TASK-WF-sweepEngineStage-20261214-130533/)
- Review report: .dev/reflect/pre-sweepEngineStage-20261214-030300/review-4.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 5

- Replaces package: TASK-WF-sweepEngineStage-20261214-130857 (archived under .dev/tasks/archive/TASK-WF-sweepEngineStage-20261214-130857/)
- Review report: .dev/reflect/pre-sweepEngineStage-20261214-030300/review-5.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
