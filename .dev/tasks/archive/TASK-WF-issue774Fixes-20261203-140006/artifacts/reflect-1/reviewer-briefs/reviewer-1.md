# Reviewer 1 brief (persona: analyzer, model class: sonnet)

You audit the PLAN against the SPEC (UC-1, pre-execution). Read-only: return findings, do not edit anything, run no commands. Plan: `.dev/tasks/to-do/TASK-WF-issue774Fixes-20261203-140006/TASK-WF-issue774Fixes-20261203-140006.md`. Spec: `.dev/tasks/to-do/TASK-WF-issue774Fixes-20261203-140006/source.md` (the issue summary plus a "Revision 1" section at its end). Grade every finding as Blocking (a decision, a required behaviour, a safety boundary or an acceptance check would change if it were corrected; name which), Medium (a real defect nothing named rests on) or Note (wording only). Cite `file:line` for every claim and tag unsupported ones `[INFERRED]`. Persona lens: root cause and contradictions. This plan was regenerated after a first review failed; check that each of the four prior blockers (C-001 to C-009 in the Revision 1 section) is fixed, and look for new contradictions between a task, the Constraints, another task or the live text of the file the task edits. End with a one-line `reviewer_model_self_report`.

## T1 card excerpt

From `artifacts/reflect-1/t1-card.md`: Pass 2 found the same 26 inferred rows as before, all mapped to Tasks 1 to 16 or the Constraints; INF-026 (re-read latest integration) now maps to the fetch step in the Constraints. The four prior blockers moved to: lineage unit in Constraints and Task 1; line 199 hunk allowed in Task 1's diff check; line 463 left unchanged in Task 2 with the Full Submit sentence added after the code block at lines 468-473; Never bullet limited to the restart ladder with lines 406 and 416 kept. Open questions: do the prior blockers stay fixed without creating a new blocker; are the Medium defects of the first review gone; is any new defect introduced?

## Grounding hunks

codegraph run state: index_state=fresh (degraded: 108173 unresolved references from an interrupted index run) checked_at=2026-12-03T13:41Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-774 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-774. This is a prose-only review: use Read, Grep and Glob.

### src/superclaude/core/WORKER-CONTRACT.md:188-201
```text
188: **The ladder.** A lineage is the original Task plus every replacement; caps count per lineage.
194: | L2 nudge | ... | 1 per incident, 2 per lineage; ...
196: | L4 restart with resume note | ... | 1 per rolling 60 minutes, 2 per lineage; WC-6's three-failed-starts rule also applies, whichever is stricter |
201: - Restart budget: per lineage, 1 restart per rolling 60 minutes and 2 in total. The cause classes are `idle`, `context-exhausted`, `exited` and `unreachable-then-exited`; the same class twice means no plain restart. ...
```

### src/superclaude/core/WORKER-CONTRACT.md:442
```text
- **Never:** ... relaunch a dead worker by itself (WC-6 and the person decide); ...
```

### src/superclaude/core/WORKER-CONTRACT.md:463-473
```text
463: Outward actions: none; the coordinator performs every push, PR, comment, install and paid run.
468: At level `full-submit` the governed brief carries these two lines in place of `Local commit: not authorized` and `Outward actions: none; ...`:
472: Outward actions: only the push of your own feature branch and the pull request through /sc:pr-submit --monitor 3 ...
```

Read the plan (Constraints at plan lines 17-25; Tasks 1 to 16) and the spec yourself; read `tests/issue_pipeline/test_brief.py`, `src/superclaude/cli/issue_pipeline/brief.py` and `tests/skills/test_worker_contract.py` where a task touches them.

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-001, INF-013 restart rules | Task 1 | covered | plan:29-39 |
| INF-014 outward-action summaries | Task 2 | covered | plan:41-51 |
| INF-007, INF-015 preserve delivered work | Constraints | covered | plan:17-25 |
| INF-026 re-read latest integration | Constraints | covered (fetch step) | plan:21 |
