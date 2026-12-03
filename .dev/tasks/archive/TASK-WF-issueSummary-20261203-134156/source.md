# Summary: #774 Docs refresh for the issue watcher and coordinator

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/774
- Type: feature
- Complexity: medium (rubric: `refs/claim.md`; one documentation-consistency workstream, not an executable multi-subsystem change)
- Effort estimate: 8 hours
- spec-route: design - Medium with explicit acceptance criteria, settled owner answers and a docs-only boundary.

## What the issue asks for

Bring watcher and coordinator instructions into agreement with the merged design, without changing executable behavior or replacing R38. Apply the recorded owner answers: positive Orca proof for restarting a dead worker, no hourly cap, five restarts per worker, sleeping is not dead, and a stalled live worker waits for a person. Keep the historical backlog rows with a supersession note, clarify chat yes and closeout approval, and record approvers-file-only and the accepted runbook risk. PR #1130 has already delivered #772's main Full and Research no-commit corrections, but explicitly leaves unconditional watcher-None prose to this issue; preserve that work and the newer Full Submit exception.

## Relevant files and systems (cheatsheet)

Baseline: `origin/integration` at `55ee4b49b3ad9f9fe0f9a6f6cbd689503b652ba6`, fetched on 2026-12-03. Paths and line numbers below refer to that commit, not the older local checkout. The estimate allocates roughly two hours to reconciliation/planning, three to coordinated prose and docstring edits, and three to text pins, sync checks and review. It assumes no executable behavior change or runbook rewrite.

| Path or system | Why it matters |
|---|---|
| `docs/designs/issue-watcher.md:3,15,21,43,48,138,836,879` | Remaining stale live-status header, five-minute cadence, approval-label terminology, person-opened role and unconditional None flow. The loader-table claim that any approval key is rejected is wrong. Preserve correct field explanation at 980 and rejected-proposal history at 1015. |
| `src/superclaude/cli/issue_watch/cycle.py:247-254` | Reference behavior only: default pseudo label accepted, other approval values rejected. No executable edit requested. |
| `src/superclaude/cli/issue_pipeline/cli.py:538`; `src/superclaude/cli/issue_pipeline/stage_predicates.py:1,17,25` | Stale docstrings and channel descriptions. Explain organization issue field plus internal pseudo-label representation, not a new event model. The issue's cli.py line 267 is obsolete. |
| `docs/designs/issue-pipeline-fu1.md:9,12,32,62,138-139` | None-only baseline and approval-label descriptions need current qualification or explicit dating. Its APPROVER-RULE at 60 is already approvers file only. Keep recorded old event observations historical. |
| `docs/user-guide/orchestrator-mode.md:11,19` | Says You open it and session you opened; table also assigns every outward action to coordinator. Align with person-or-script origin and existing permission rules. |
| `src/superclaude/core/HOW-WE-WORK.md:371,374,377`; `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | Origin at 371 is already correct. Outward-action and never-worker summaries need narrow Full Submit qualification and person's go. Guide and plugin copy are identical at the baseline; retain alignment. Keep `src/superclaude/core/CLAUDE.md` level-table copy aligned if shared table text changes, not by rewriting unrelated tables. |
| `src/superclaude/core/WORKER-CONTRACT.md:196,199,201,442` | Main remaining contract contradiction: old hourly/two-lineage budget versus Never relaunch. Apply S12's five-per-worker/no-hourly-limit clarification, sleeping/dead distinction and live-stall person gate, preserving WC-6. |
| `src/superclaude/core/WORKER-CONTRACT.md:23-24,300-301,463` | A5 now permits the governed Full Submit agent's narrowly scoped own commit/push/PR run, never merge or coordinator reuse of that go. The generic brief at 463 was added to this issue by S18 and still says coordinator performs every outward action. Keep its ordinary-worker prohibition and distinguish the Full Submit variant. |
| `src/superclaude/core/WORKER-CONTRACT.md:175,389,406,430-434` | Preserve #1131 ack screen check, #1134 WC-21, #1130 separate Status/relaunch rule and #1133 hand-back rounds/stops. Old issue line numbers point into different rules now. PR #1135 did not edit this file. |
| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:219,270,320,563,701,710-711,1447` | Overbroad outward-action summaries, unconditional None flow and person-opened roles. Some old statements are explicitly NORMATIVE, so they cannot all be dismissed as already historical. Qualify current prose or explicitly date research quotations. Preserve genuine historical records. |
| `docs/designs/sc-issue-claim-pipeline-flag.md:21,43,45,66,78,87` | All remaining unconditional watcher-always-None assertions deferred by PR #1130. Amend or date them; preserve conditional None rules. |
| `docs/designs/sc-issue-command.md:66,68`; `docs/user-guide/commands.md:330` | Remaining watcher-always-None statements. Shared Full description in issue-command design at 44 is already corrected. |
| `src/superclaude/cli/issue_watch/launch.py:176-210` | Reference implementation selects Pipeline and Status. Ready carries no stage; other prompts interpolate level and stage. No launch behavior change requested. |
| `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:40,43,45,51,64,105-106` | Keep R9/R17/R19/R25 with the owner-selected one-line supersession note. R38(D) at 64 needs chat yes counts as typed go; manual gates are not removed. Preserve R38's design boundary and make any Full Submit cross-reference narrow. |
| `.dev/iterations/iteration-3/epics/E1-ryan.md:178,223,388-389` | Replace pending approver choice with approvers file only; state asks person then closeout/cleanup after yes; remove obsolete hourly restart and unanswered backlog choice. The overlap with #772 is now delivered/split, not a fresh owner question. |
| `docs/designs/issue-watcher-zero-setup-coder-handoff.md:13,23` | Qualify Nothing manual and update the old five-minute example. The current host's active run-all crontab schedule was read as `* * * * *`; no schedule was edited. |
| `docs/designs/issue-watcher-setup.md:675,759,772,827-832` | Link section 14.1 versus 17 contradiction to #717 W15; no runbook rewrite here. S17 accepts R19 for now, while 759/772 still say acceptance pending. Restrict any edit to the acceptance note and ownership link. Live-test records now exist but retry testing remains partial. |
| `src/superclaude/commands/issue.md:16`; issue skill, claim refs, launch prompt and `docs/designs/issue-watcher-status-pipelines.md:19-24` | Main Full clarification and Research no-local-commit fix already delivered by #1130. Full runs all steps of the selected chain, including implementation only when reached. Do not reintroduce watcher-stage-only wording. |
| `src/superclaude/skills/sc-issue-protocol/refs/claim.md:191`; `tests/skills/test_issue_protocol.py:1024-1039,2499-2536` | Residual stops-after-implementation message is too broad for Research/Debug, and line 1039 pins it. Reconcile narrowly if included; preserve new shared Full/manual-watcher checks. Issue's test lines 878-880 are obsolete. |
| GitHub #772/#1130; #1125; #1131/#1133/#1134/#1135 | #772 is closed, main Full work is delivered and the wait was lifted. #1125 adds A5, three later PRs changed the contract, and #1135 only adds sweep validation. Re-read latest integration before implementing this shared-file change. |
| Tests, generated copies and live verification | Future validation: focused issue-protocol and contract text tests, relevant issue-pipeline tests, full suite, lint, sync-dev and verify-sync. Never stage generated `.claude/` mirrors. Fixtures, cron changes and #717 W15 rewrite are excluded. This check ran no tests and launched no claim. |

## Analysis

[Standard-depth watcher and coordinator documentation analysis](analysis/analyze-designs.md).

[Claim-by-claim accuracy check](accuracy-check.md) records the out_of_date verdict, owner answers and merged-PR effects. Codegraph/Auggie MCP tools were unavailable; the fresh local graph covers an older checkout, so integration evidence came from Git blobs, text search and Read. The minute schedule is verified only on this host; successful current cycles, deployment elsewhere and real per-stage Full operation were not checked. Preserve the end-of-work restart boundary for unfinished live observations rather than requesting a restart as part of this docs task.
