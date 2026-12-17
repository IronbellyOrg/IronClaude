# Tier 1 reflection card (UC-1, pre-execution)

Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-134156/source.md` (45 lines)
Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-134156/TASK-WF-issueSummary-20261203-134156.md` (5 phases, 16 tasks)

## Coverage

Pass 1 (regex `R-\d+|REQ-\d+|SPEC-\d+|T-\d+`): 0 parsed requirements (the source writes R9, R17, R19, R25, R38 without a hyphen, and they are labels of old rows, not requirements). Pass 2: 26 inferred rows. Matching by containment is done by hand here (reviewers re-check); the table maps each inferred requirement to the task that covers it.

| ID | Quote (source.md line) | Task |
|---|---|---|
| INF-001 | "positive Orca proof for restarting a dead worker, no hourly cap, five restarts per worker, sleeping is not dead, and a stalled live worker waits for a person" (source.md:11) | 1 |
| INF-002 | "without changing executable behavior or replacing R38" (source.md:11) | Constraints, 10, 11 |
| INF-003 | "Keep the historical backlog rows with a supersession note" (source.md:11) | 11 |
| INF-004 | "clarify chat yes and closeout approval" (source.md:11) | 11, 12 |
| INF-005 | "record approvers-file-only" (source.md:11) | 12 |
| INF-006 | "the accepted runbook risk" (source.md:11) | 14 |
| INF-007 | "preserve that work and the newer Full Submit exception" (source.md:11) | Constraints, 2, 3 |
| INF-008 | issue-watcher.md lines 3,15,21,43,48,138,836,879 (source.md:19) | 6 |
| INF-009 | cli.py:538 and stage_predicates.py:1,17,25 docstrings (source.md:21) | 10 |
| INF-010 | issue-pipeline-fu1.md lines 9,12,32,62,138-139 (source.md:22) | 7 |
| INF-011 | orchestrator-mode.md lines 11,19 (source.md:23) | 4 |
| INF-012 | HOW-WE-WORK.md 371,374,377, plugin copy, CLAUDE.md level table (source.md:24) | 3 |
| INF-013 | WORKER-CONTRACT.md 196,199,201,442 (source.md:25) | 1 |
| INF-014 | WORKER-CONTRACT.md 23-24,300-301,463 (source.md:26) | 2 |
| INF-015 | preserve 175,389,406,430-434 (source.md:27) | Constraints, 1 |
| INF-016 | technical reference lines 219,270,320,563,701,710-711,1447 (source.md:28) | 5 |
| INF-017 | sc-issue-claim-pipeline-flag.md 21,43,45,66,78,87 (source.md:29) | 8 |
| INF-018 | sc-issue-command.md 66,68 and commands.md 330 (source.md:30) | 9 |
| INF-019 | requirements.md rows R9/R17/R19/R25 and R38(D) (source.md:32) | 11 |
| INF-020 | E1-ryan.md 178,223,388-389 (source.md:33) | 12 |
| INF-021 | coder handoff lines 13,23 (source.md:34) | 13 |
| INF-022 | issue-watcher-setup.md acceptance note and #717 W15 link (source.md:35) | 14 |
| INF-023 | claim.md:191 and test_issue_protocol.py:1039 (source.md:37) | 15 |
| INF-024 | focused tests, full suite, lint, sync-dev, verify-sync (source.md:39) | 16, 3, 10, 15 |
| INF-025 | fixtures, cron changes and the #717 W15 rewrite are excluded (source.md:39) | Constraints |
| INF-026 | "Re-read latest integration before implementing this shared-file change" (source.md:38) | Constraints (partly: it says re-read each line, not re-fetch origin/integration) |

coverage_pct (parsed): null. coverage_pct_union: 26/26 by this map (INF-026 only partly). coverage_degraded: parsed-sparse (inferred 26 > parsed 0).

## Grounded observations (re-read in this run)

- WORKER-CONTRACT.md:196 holds "1 per rolling 60 minutes, 2 per lineage"; :201 holds the restart-budget bullet; :442 holds the Never bullet with "relaunch a dead worker by itself"; :77 holds "performs every outward action"; :463 holds "Outward actions: none; the coordinator performs every push, PR, comment, install and paid run."; :472 already holds the Full Submit variant of that line.
- WORKER-CONTRACT.md:194 (nudge cap) and :188 (lineage definition) use "per lineage"; Task 1 keeps the nudge cap and changes only restarts.
- The checkout HEAD equals the baseline commit 55ee4b49b3ad9f9fe0f9a6f6cbd689503b652ba6.

## Open questions for the reviewers

- Does "five restarts per worker" in Task 1 stay consistent with "lineage" (Task plus replacements) as defined at line 188?
- Task 6 says to replace "never run live" with "live, with a minute schedule"; the source says successful current cycles were not checked. Is the replacement text supported?
- Is Task 16's dependency list complete, and are its pins feasible in the named test files?
- Does the plan tell the executor to re-fetch origin/integration, as source.md:38 asks?
