# Reviewer brief 2 (persona: qa, model class: haiku), UC-1 pre-execution review

Audit this tasklist against its driving spec BEFORE it is implemented. Read-only: you have no shell; do not try to run anything.

Spec: /home/coder/workspaces/worktrees/IronClaude/issue-1057/.dev/tasks/to-do/TASK-WF-design-20261202-055019/source.md
Tasklist: /home/coder/workspaces/worktrees/IronClaude/issue-1057/.dev/tasks/to-do/TASK-WF-design-20261202-055019/TASK-WF-design-20261202-055019.md
Repo root: /home/coder/workspaces/worktrees/IronClaude/issue-1057
Tier 1 card: /home/coder/workspaces/worktrees/IronClaude/issue-1057/.dev/reflect/pre-design-20261202055500/tier1-card.md

## Codegraph run state
index_state: absent. Do not call codegraph. Use Grep, Glob and Read.

## Your lens
Testability and acceptance criteria: can each task's `Acceptance criteria:` be checked by a person or test? Do named tests, files and test functions exist (Glob and Read tests/issue_watch, tests/issue_pipeline, tests/skills, tests/commands, tests/hooks)? Would existing tests break when a task lands (for example tests that assert the old Ready behaviour, or assert key order of END_STATUS against ALLOWED_STATUSES)? Name each such test with file:line.

## Output format (return it as your reply; the orchestrator saves it)
Header lines: persona, model_class, then `## Findings`. Each finding: id, grade (`Blocking (Decision|Missing|Safety)`, `Medium:`, or `Note:`), the task, evidence as file:line you actually Read, and the consequence. Blocking only when correcting it changes a decision, a required behaviour, an acceptance check or a safety boundary. A zero-finding result is valid: then state what you checked. End with `verdict: PASS` or `verdict: FAIL` and `confidence: <0-1>`.
