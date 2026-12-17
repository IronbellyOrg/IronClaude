# Reviewer 3 brief (persona: refactorer, model class: opus)

You audit the PLAN against the SPEC (UC-1, pre-execution). Read-only: return findings, do not edit anything, run no commands. Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-134156/TASK-WF-issueSummary-20261203-134156.md`. Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-134156/source.md`. Grade every finding as Blocking (a decision, a required behaviour, a safety boundary or an acceptance check would change if it were corrected; name which), Medium (a real defect nothing named rests on) or Note (wording only). Cite `file:line` for every claim and tag unsupported ones `[INFERRED]`. Persona lens: structure and risk. Look at task ordering and dependencies, whether any task can break an existing test or a mirrored copy (HOW-WE-WORK.md and its plugin copy, the CLAUDE.md level table, `make verify-sync`), whether any task would grant a new permission, and whether the plan's edits could touch protected text. End with a one-line `reviewer_model_self_report`.

## T1 card excerpt

Grounded observations (from `artifacts/reflect-1/t1-card.md`): WORKER-CONTRACT.md:77 holds "performs every outward action"; :463 holds the default brief line "Outward actions: none; the coordinator performs every push, PR, comment, install and paid run."; :472 already holds the Full Submit variant. The checkout HEAD equals the baseline commit. Open questions: is Task 16's dependency list complete; does the plan tell the executor to re-fetch origin/integration (source.md:38)?

## Grounding hunks

codegraph run state: index_state=fresh (degraded: 108173 unresolved references from an interrupted index run) checked_at=2026-12-03T13:41Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-774 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-774. This is a prose-only review: use Read, Grep and Glob.

### src/superclaude/core/WORKER-CONTRACT.md:77
```text
These bind the coordinator: an Orca coordinator session, whether a person opened it or a script started it. It plans, creates Tasks, starts workers, reads their reports and performs every outward action.
```

### src/superclaude/core/WORKER-CONTRACT.md:297
```text
- The coordinator performs every git and GitHub outward action, and every install, VM or paid run, in its own conversation, only when the user's instruction names that action, and confirms with the person at the moment of action unless that instruction is in its live conversation.
```

Read the plan (Constraints at plan lines 17-25; Task 3 at 50-59; Task 16 at 170-180) and check `tests/skills/test_worker_contract.py` and the HOW-WE-WORK pins under `tests/` with Grep.

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-012 routing guide, plugin copy, level table | Task 3 | covered | plan:50-59 |
| INF-024 validation | Task 16 | covered | plan:170-180 |
| INF-025 exclusions | Constraints | covered | plan:17-25 |
