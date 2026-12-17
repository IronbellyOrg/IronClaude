# Reviewer 3 brief (persona: refactorer, model class: opus)

You audit the PLAN against the SPEC (UC-1, pre-execution). Read-only: return findings, do not edit anything, run no commands. Plan: `.dev/tasks/to-do/TASK-WF-issue774Fixes-20261203-140006/TASK-WF-issue774Fixes-20261203-140006.md`. Spec: `.dev/tasks/to-do/TASK-WF-issue774Fixes-20261203-140006/source.md` (the issue summary plus a "Revision 1" section at its end). Grade every finding as Blocking (a decision, a required behaviour, a safety boundary or an acceptance check would change if it were corrected; name which), Medium (a real defect nothing named rests on) or Note (wording only). Cite `file:line` for every claim and tag unsupported ones `[INFERRED]`. Persona lens: structure and risk. Look at task ordering and dependencies, whether any task can break an existing test or a mirrored copy (HOW-WE-WORK.md and its plugin copy, the level table, `make verify-sync`, `tests/issue_pipeline/test_brief.py`, `tests/skills/test_worker_contract.py`), whether any task would grant a new permission, and whether the plan's edits could touch text that is pinned or protected. End with a one-line `reviewer_model_self_report`.

## T1 card excerpt

From `artifacts/reflect-1/t1-card.md`: this plan was regenerated after a first review whose four blocking findings were: C-001 (the restart cap must be counted across the lineage), C-002 (Task 1's acceptance check forbade the line 199 hunk), C-008 (Task 2 edited WORKER-CONTRACT.md line 463, which `tests/issue_pipeline/test_brief.py:388-408` pins word for word and `brief.py:121-127` uses as a swap key), C-009 (the Never bullet rewrite contradicted lines 406 and 416). Task 2 now adds a prose sentence after the full-submit code block at lines 468-473 instead. Open questions: can the added sentence or any other new text break a test or contradict a kept rule; is every acceptance check runnable?

## Grounding hunks

codegraph run state: index_state=fresh (degraded: 108173 unresolved references from an interrupted index run) checked_at=2026-12-03T13:41Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-774 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-774. This is a prose-only review: use Read, Grep and Glob.

### src/superclaude/core/WORKER-CONTRACT.md:77
```text
These bind the coordinator: an Orca coordinator session, whether a person opened it or a script started it. It plans, creates Tasks, starts workers, reads their reports and performs every outward action.
```

### src/superclaude/core/WORKER-CONTRACT.md:455-473
```text
455-466: the default brief code block (line 463: "Outward actions: none; the coordinator performs every push, PR, comment, install and paid run.")
468: At level `full-submit` the governed brief carries these two lines in place of `Local commit: not authorized` and `Outward actions: none; ...`:
(469-473: the code block with the two full-submit lines; line 472 begins "Outward actions: only the push of your own feature branch ...")
```

Read the plan (Constraints at plan lines 17-25; Task 2 at 41-51; Task 16 at 178-190) and check `tests/skills/test_worker_contract.py`, `tests/issue_pipeline/test_brief.py` and the HOW-WE-WORK pins under `tests/` with Grep.

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-012 routing guide, plugin copy, level table | Task 3 | covered | plan:53-62 |
| INF-024 validation | Task 16 | covered | plan:178-190 |
| INF-025 exclusions | Constraints | covered | plan:17-25 |
