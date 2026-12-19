# Reviewer brief 1: plan review (UC-1, pre-execution, Tier 1 shortened form)

You are a fresh, read-only reviewer. You did not write this plan. Find concrete defects; a zero-finding result is valid if you state what you checked.

## Inputs (Read them yourself)

- Spec (the request the plan answers): `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/.dev/tasks/to-do/TASK-WF-buildI2BRequest-20261215-030114/source.md`
- Plan: `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/.dev/tasks/to-do/TASK-WF-buildI2BRequest-20261215-030114/TASK-WF-buildI2BRequest-20261215-030114.md`
- Wider brief and audit it rests on: `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-planning-skill-build-i2b.md`, `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-iteration-plan-scale-alignment/result.md` (section 4) and `revised-design.md` beside it.
- Code and tests the plan names are under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/` (skill folder `src/superclaude/skills/sc-iteration-plan-protocol/`, tests `tests/skills/test_iteration_plan_protocol.py`, `tests/commands/test_iteration_plan_command.py`, command `src/superclaude/commands/iteration-plan.md`).

Codegraph run state: index_state fresh, checked_at 2026-12-15T03:01:25Z, worktree_root and projectPath `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2`. Grep and Read are the floor; Read a range before you cite it.

## What to check

- Coverage: every item 1 to 10 of the audit change list and every rule of the request is delivered by some task; nothing is silently dropped.
- Order and dependencies: can each task be done and its acceptance criteria met at that point, given what earlier tasks leave behind? In particular: does any task make a test fail that a later task only fixes (a window where the plan's own acceptance command cannot pass)?
- Grounding: files, symbols, test names and data keys the tasks name exist at the current head (Grep/Read them).
- Acceptance criteria: observable, and not contradicted by a text rule the plan itself states (for example a rule that a ref may not cite a design id, against a task that tells the executor to write one).
- Safety: any task that would write to GitHub, stage `.claude/`, edit the finished I-2 package, change Python code or add a size limit.

## Output

Return the findings as text, each with: id, a file:line or task number anchor, what is wrong, what changes if it is corrected, and a grade: `Blocking (Decision)`, `Blocking (Missing)`, `Blocking (Safety)`, `Medium` (real but nothing named rests on it) or `Note` (form only). Grade by consequence, never by label. Then a verdict line `PASS` or `FAIL` (FAIL only for a blocking finding) and a line listing what you checked.
