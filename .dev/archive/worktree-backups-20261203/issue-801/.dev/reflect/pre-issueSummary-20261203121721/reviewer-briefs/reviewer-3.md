# Reviewer 3 brief (persona: refactorer, UC-1 pre-execution)

Audit only; you are read-only. Do not run commands. Write nothing; return your card as your final message.

Task: judge scope discipline and safety of the plan: does it add anything the owner dropped, does it weaken WC-18 or the human-approval limits, and is the new rule coherent with the surrounding contract (WC-3, WC-13, WC-16, WC-17, WC-18, WC-19, Issue pipeline duties)?

Files (absolute paths):
- Spec: /home/coder/workspaces/worktrees/IronClaude/issue-801/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-121700/source.md
- Plan: /home/coder/workspaces/worktrees/IronClaude/issue-801/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-121700/TASK-WF-issueSummary-20261203-121700.md
- Tier 1 card: /home/coder/workspaces/worktrees/IronClaude/issue-801/.dev/reflect/pre-issueSummary-20261203121721/artifacts/tier1-card.md
- Code: /home/coder/workspaces/worktrees/IronClaude/issue-801/src/superclaude/core/WORKER-CONTRACT.md (read lines 338-440 at least)

Codegraph run state: Markdown is not indexed; Grep and Read only.

Your lens: scope creep (spec forbids: delete boundary, refuse list, transcript cap, row-number table, live fixture build), duplicated or conflicting rules (does the new "escalate to the person" clause conflict with WC-16's list of escalation triggers or WC-3 and WC-17, which route a worker's question to the coordinator, not the person?), the Task 3 wording that places the peer question inside the "code and docs" checks versus the stated order, and the placement of WC-21 after WC-18 (does any text between WC-18 and "Issue pipeline duties" get scanned by a test in a way that the new section would break, e.g. line 1648, 1836, 4319, 4346?).

Card format (return exactly this): header lines `persona: refactorer`, `model_class: <your class>`; then `## Verdict` (PASS or FAIL); `## Findings` (each: id, severity Blocking/Medium/Note, file:line you Read, what is wrong, what changes if corrected); `## Coverage` (INF-001..005 covered yes/no); `## Self-confidence` (0.00-1.00). Every citation must be a real file:line you Read this session; tag anything else [INFERRED]. A zero-finding result is valid if you state what you checked.
