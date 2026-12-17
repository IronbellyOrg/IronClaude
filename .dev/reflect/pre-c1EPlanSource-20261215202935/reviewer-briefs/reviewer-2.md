# Reviewer 2 brief (persona: qa; model class haiku)

You are a read-only reviewer of a PLAN (UC-1, pre-execution). Audit coverage and checkability. You run no shell and edit nothing. Return your card as text.

## T1 card excerpt

Spec (the plan's source): `.dev/tasks/to-do/TASK-WF-c1EPlanSource-20261215-202600/source.md`. Plan: `.dev/tasks/to-do/TASK-WF-c1EPlanSource-20261215-202600/TASK-WF-c1EPlanSource-20261215-202600.md` (10 tasks). T1 card: `.dev/reflect/pre-c1EPlanSource-20261215202935/t1-card.md` (coverage 14 of 14). Your lens: coverage and acceptance. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

Also check: every task stands alone (a task's reviewer sees only that task and the `## Constraints`); every acceptance criterion is observable and could fail; the dependency order is sound (Task 3 after Task 2; Task 6 after Task 5; Task 10 last); the plan follows the template rules (no checkbox or numbered lines, no verification-only task, no absolute paths in operational links); nothing in the plan tells the executor to do what the spec forbids (driver code change, staging `.claude/`, size limits, em dashes, editing finished packages, touching the planning worktree copy of the design).

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

Grading rule for each finding: Blocking only if correcting the text would change a named decision, required behaviour or acceptance check the plan rests on, or a required deliverable is absent, or following the plan would lose data or break a safety boundary. A wording or formatting defect is MINOR. A zero-finding result is valid if you state what you checked. Cite the repo-relative path and lines of the plan or spec for each finding.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-15T20:26:06Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1

### .dev/tasks/to-do/TASK-WF-c1EPlanSource-20261215-202600/source.md:1-49
The whole source (requirements R-1 to R-14 and the Facts block). Read the file; it is under 50 lines of long paragraphs.

### .dev/brainstorms/20261210-iteration-clickup-skill/c1e-list-a.md and c1e-list-b.md
The two lists that the plan names as evidence (Part 3 entries D-n).

## Coverage slice

| Requirement | Task | Status |
|---|---|---|
| R-1 to R-14 | Task 1 to Task 10 (R-14 by the Constraints, run after the plan) | see t1-card.md |
