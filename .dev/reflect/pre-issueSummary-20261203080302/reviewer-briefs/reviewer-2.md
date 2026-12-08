## T1 card excerpt

Persona lens: qa. Own coverage and acceptance: audit the coverage matrix AGAINST the spec body (all 48 lines of source.md, including the Revision 1 section); surface any requirement-bearing span absent from the matrix, and any acceptance criterion that does not demonstrate its task.

Task for you: audit the PLAN against the SPEC (pre-execution review, UC-1). The spec is `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-075553/source.md`; the plan is `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-075553/TASK-WF-issueSummary-20261203-075553.md`. You are read-only: never edit, never run a shell. Use Read, Grep and Glob on those two files and the code they name. This plan REPLACES an earlier plan that a review graded with 6 blocking findings (the spec's "Revision 1" section lists them). The earlier review is in `.dev/reflect/pre-issueSummary-20261203072554/merged-review-card.md`. Do two things.

First, for each of the six earlier blockers (M1 to M6 of that card), decide `resolved`, `open` or `regressed` in the NEW plan by comparing the defect with the new text, and check the claim against the code (for example, whether a margin or a time really works as the plan says).

Second, look for new defects: a requirement of the spec with no task, a task whose acceptance criterion cannot be met or does not test what it claims, a wrong file, symbol, line, environment variable or command, a wrong order or dependency, a contradiction between tasks, or something a task silently depends on. Do not confirm the plan is good; report defects with evidence. A zero-defect answer is allowed, but then say exactly what you checked.

Grade each finding by consequence: Blocking only when correcting it changes a named decision, required behaviour or acceptance check the plan rests on (say which), or a required item is missing, or following the plan would lose or expose data or act outside scope. Medium = a real defect nothing named rests on. Note = form only (wording, a wrong line number on a true statement).

Orchestrator T1 card (excerpt; full text `.dev/reflect/pre-issueSummary-20261203080302/artifacts/t1-card.md`): the orchestrator read the six earlier blockers as resolved except M2's pass rate (open lead), and has four leads for new defects: L1 Task 3 carries too much for one task; L2 Task 3's margin condition (`delivered_at` + 120 s before the sleep's tool result, with a 540 s sleep) may not be satisfiable for the typical worker lag; L3 Task 7's call-time helper may not fit the call sites in `tests/paid/budget.py` and `tests/paid/harness.py` without breaking existing budget tests; L4 Task 8 does not say how the executor learns the plan path for the evidence folder. Treat these as leads, not facts: confirm or reject each from the code, then add your own.

Return a card in this exact shape, nothing else:

```
reviewer: <N> persona: <persona> model_self_report: <one line>
## Earlier blockers
- M1: resolved|open|regressed | <one line with evidence>
(M2 to M6 the same)
## Findings
- id: F1 | grade: Blocking|Medium|Note | where: <plan file:line> | spec: <source.md:line or n/a> | claim: <one line> | consequence: <what changes if corrected> | evidence: <file:line citations you Read, with a short verbatim quote>
## Checked and found sound
- <one line each: what you checked and why it holds>
## Self-assessed confidence: <0.00-1.00>
```

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-03T07:23Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1118 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1118 (do not call codegraph; use Read, Grep, Glob)

### tests/paid/timing.py:185-202 and src/superclaude/cli/asks/store.py:197

`mailbox_arrival` returns the time of the first coordinator tool result that holds the relay message; the ledger row field `delivered_at` is set at `store.py:197` from the relay pass start. Read both files yourself for the exact text.

### tests/paid/budget.py:25-40 and :140-170

The caps, admission ceilings, failed-case limit and the `Budget.record`, `admit`, stop-rule code that Task 7 would change. Read the file yourself.

### tests/paid/test_terminal_asks_real.py:40-45, 58-75, 100-131, 347-397

The marker prompt, evidence folder, ledger helper, `delivered_within_limit` and the C5 case that Tasks 3, 6 and 8 change. Read the file yourself.

### .dev/tasks/to-do/TASK-WF-issueSummary-20261203-075553/source.md:1-48

The whole spec (48 lines): read it in full from that file; every line is in scope for the coverage audit.

## Coverage slice

| Requirement (inferred, source.md line) | Matcher result | Real task |
|---|---|---|
| INF-001 to INF-005 the four findings and the paid run (11) | Tasks 1, 3, 3, 6, 8 | Tasks 1, 2, 3, 4, 5, 6, 8 |
| INF-006 work starts from integration (11) | Task 3 | Constraints |
| INF-007 owner lifted the budget cap (11) | Task 7 | Tasks 7, 8 |
| INF-008 the "Use A" vs "Use A or B?" test (18) | Task 2 | Task 1 |
| INF-009 unit tests for findings 2 to 4 (22) | Task 3 | Tasks 2, 3, 4 |
| INF-010 decide the ASK-RELAY printing before any paid rerun (7) | Task 8 | Constraints, Task 5 |
| INF-011, INF-012 busy window time compared and sizing (35, 36) | Task 3 | Task 3 |
| INF-013 marker first-line comparison (37) | Task 1 | Task 1 |
| INF-014 admission ceilings (38) | none | Task 7 |
| INF-015 cleanup check (39) | Task 8 | Task 8 |
| INF-016 PASS or FAIL for C1 to C6 (40) | Task 8 | Tasks 7, 8 |
| INF-017 exact sleep match fix (44) | Task 1 | Task 2 |
| INF-018 owner approval is the decision (45) | none | Constraints, Task 5 |
| INF-019 rerun procedure (46) | Task 8 | Task 8 |
| INF-020 invalid value raises (47) | Task 7 | Task 7 |
| INF-021 evidence folder (48) | Task 8 | Task 8 |
