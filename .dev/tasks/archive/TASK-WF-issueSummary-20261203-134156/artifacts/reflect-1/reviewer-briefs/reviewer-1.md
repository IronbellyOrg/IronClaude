# Reviewer 1 brief (persona: analyzer, model class: sonnet)

You audit the PLAN against the SPEC (UC-1, pre-execution). Read-only: return findings, do not edit anything, run no commands. Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-134156/TASK-WF-issueSummary-20261203-134156.md`. Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-134156/source.md`. Grade every finding as Blocking (a decision, a required behaviour, a safety boundary or an acceptance check would change if it were corrected; name which), Medium (a real defect nothing named rests on) or Note (wording only). Cite `file:line` for every claim and tag unsupported ones `[INFERRED]`. Persona lens: root cause and contradictions. Look for places where a task contradicts the spec, the constraints, another task, or the live text of the file it edits. End with a one-line `reviewer_model_self_report`.

## T1 card excerpt

Grounded observations (from `artifacts/reflect-1/t1-card.md`):
- WORKER-CONTRACT.md:196 holds "1 per rolling 60 minutes, 2 per lineage"; :201 holds the restart-budget bullet; :442 holds the Never bullet with "relaunch a dead worker by itself"; :77 holds "performs every outward action"; :463 holds "Outward actions: none; the coordinator performs every push, PR, comment, install and paid run."; :472 already holds the Full Submit variant of that line.
- WORKER-CONTRACT.md:194 (nudge cap) and :188 (lineage definition) use "per lineage"; Task 1 keeps the nudge cap and changes only restarts.
- The checkout HEAD equals the baseline commit 55ee4b49b3ad9f9fe0f9a6f6cbd689503b652ba6.
Open questions: (1) Does "five restarts per worker" in Task 1 stay consistent with "lineage" (Task plus replacements) as defined at line 188? (2) Task 6 says to replace "never run live" with "live, with a minute schedule"; the source says successful current cycles were not checked. Is the replacement text supported? (3) Is Task 16's dependency list complete? (4) Does the plan tell the executor to re-fetch origin/integration, as source.md:38 asks?

## Grounding hunks

codegraph run state: index_state=fresh (degraded: 108173 unresolved references from an interrupted index run) checked_at=2026-12-03T13:41Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-774 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-774. This is a prose-only review: use Read, Grep and Glob.

### src/superclaude/core/WORKER-CONTRACT.md:188-201
```text
188: **The ladder.** A lineage is the original Task plus every replacement; caps count per lineage.
194: | L2 nudge | ... | 1 per incident, 2 per lineage; a nudge with no turn start still counts |
196: | L4 restart with resume note | Reconcile, stop the worker, settle it, set the old Task `failed --result cancelled`, create a new Task | Only with an Orca stall proof, or a person-directed cancellation with confirmed quiescence (WC-6), and only within the restart budget | 1 per rolling 60 minutes, 2 per lineage; WC-6's three-failed-starts rule also applies, whichever is stricter |
201: - Restart budget: per lineage, 1 restart per rolling 60 minutes and 2 in total. ...
```

### src/superclaude/core/WORKER-CONTRACT.md:442
```text
- **Never:** ... relaunch a dead worker by itself (WC-6 and the person decide); ...
```

### src/superclaude/core/WORKER-CONTRACT.md:463-472
```text
463: Outward actions: none; the coordinator performs every push, PR, comment, install and paid run.
472: Outward actions: only the push of your own feature branch and the pull request through /sc:pr-submit --monitor 3 that the launch prompt names, ...; the coordinator performs every other push, merge, comment, install and paid run.
```

Read the plan's Constraints and Tasks 1 to 16 (plan lines 17-190) and the spec (`source.md`, 45 lines) yourself.

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-001, INF-013 restart rules | Task 1 | covered | plan:29-37 |
| INF-014 outward-action summaries | Task 2 | covered | plan:39-48 |
| INF-007, INF-015 preserve delivered work | Constraints | covered | plan:17-25 |
| INF-026 re-read latest integration | Constraints | partial | plan:17-25 |
