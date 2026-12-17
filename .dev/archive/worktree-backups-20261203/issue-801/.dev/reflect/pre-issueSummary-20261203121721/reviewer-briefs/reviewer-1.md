# Reviewer 1 brief (persona: analyzer, UC-1 pre-execution)

Audit only; you are read-only. Do not run commands. Write nothing; return your card as your final message.

Task: judge whether the plan covers the spec and would, if executed as written, produce the outcome the spec asks for. Classify nothing as Drift/Regression (UC-1 has no diff); instead list findings with severity.

Files (absolute paths):
- Spec: /home/coder/workspaces/worktrees/IronClaude/issue-801/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-121700/source.md
- Plan: /home/coder/workspaces/worktrees/IronClaude/issue-801/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-121700/TASK-WF-issueSummary-20261203-121700.md
- Tier 1 card (coverage matrix and observations): /home/coder/workspaces/worktrees/IronClaude/issue-801/.dev/reflect/pre-issueSummary-20261203121721/artifacts/tier1-card.md
- Code the plan edits: /home/coder/workspaces/worktrees/IronClaude/issue-801/src/superclaude/core/WORKER-CONTRACT.md (sections WC-18 at about line 361, WC-19 at 346, Issue pipeline duties at 388) and /home/coder/workspaces/worktrees/IronClaude/issue-801/tests/skills/test_worker_contract.py (RULE_PHRASES from line 698, _check_rule at 1201, WC-18 section scans at 1648, 1684).

Codegraph run state: index_state fresh but the contract is Markdown (not indexed); use Grep and Read only (do not call codegraph).

Grounding hunks: see the Tier 1 card sections "Grounded observations" and the three candidate weaknesses A, B, C.

Your lens: coverage and correctness. Does each spec requirement (INF-001 to INF-005) land in a task with checkable acceptance criteria? Would the planned edits break any existing test (read the tests that scan the contract text)? Is anything in the plan unsupported by the spec or contradicted by the code?

Card format (return exactly this): header lines `persona: analyzer`, `model_class: <your class>`; then `## Verdict` (PASS or FAIL for the plan); `## Findings` (each: id, severity Blocking/Medium/Note, file:line citation you Read, what is wrong, what changes if corrected); `## Coverage` (INF-001..005 covered yes/no); `## Self-confidence` (0.00-1.00). Every citation must be a real file:line you Read this session. Tag any claim without a citation [INFERRED]. A zero-finding result is valid if you state what you checked.
