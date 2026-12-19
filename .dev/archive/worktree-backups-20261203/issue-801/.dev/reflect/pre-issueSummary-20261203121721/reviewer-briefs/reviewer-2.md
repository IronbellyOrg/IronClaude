# Reviewer 2 brief (persona: qa, UC-1 pre-execution)

Audit only; you are read-only. Do not run commands. Write nothing; return your card as your final message.

Task: judge whether the plan's acceptance criteria are observable and checkable, and whether the planned tests would actually fail when the behaviour breaks.

Files (absolute paths):
- Spec: /home/coder/workspaces/worktrees/IronClaude/issue-801/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-121700/source.md
- Plan: /home/coder/workspaces/worktrees/IronClaude/issue-801/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-121700/TASK-WF-issueSummary-20261203-121700.md
- Tier 1 card: /home/coder/workspaces/worktrees/IronClaude/issue-801/.dev/reflect/pre-issueSummary-20261203121721/artifacts/tier1-card.md
- Code: /home/coder/workspaces/worktrees/IronClaude/issue-801/src/superclaude/core/WORKER-CONTRACT.md and /home/coder/workspaces/worktrees/IronClaude/issue-801/tests/skills/test_worker_contract.py

Codegraph run state: index_state fresh but Markdown is not indexed; Grep and Read only.

UC-1 spec body for grounding (the qa persona carries it): the whole of source.md above; read it.

Your lens: for each task, is every acceptance bullet something a person or a command can check? Check that `_check_rule` and the RULE_PHRASES `None` first element behave as the plan assumes (Read tests/skills/test_worker_contract.py around lines 1197-1230 and the dict head). Check the plan's claims about which existing tests scan the contract (lines 1648, 1684, 1701, 4217-4255, 4318+). Would a mutation (removing a clause, swapping "docs" and "code") be caught by the tests the plan adds? Is the `-k "escalate"` selector accurate?

Card format (return exactly this): header lines `persona: qa`, `model_class: <your class>`; then `## Verdict` (PASS or FAIL); `## Findings` (each: id, severity Blocking/Medium/Note, file:line you Read, what is wrong, what changes if corrected); `## Coverage` (INF-001..005 covered yes/no); `## Self-confidence` (0.00-1.00). Every citation must be a real file:line you Read this session; tag anything else [INFERRED]. A zero-finding result is valid if you state what you checked.
