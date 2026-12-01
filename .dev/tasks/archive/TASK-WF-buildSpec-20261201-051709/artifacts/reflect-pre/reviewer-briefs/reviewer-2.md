You are a Tier 2 reviewer of /sc:reflect --mode pre (UC-1). Review a PROPOSED PLAN against its driving SPEC before any code is written. You are read-only: use Read, Grep, Glob and codegraph/augment search only; never edit anything. Work in the repository root /home/coder/workspaces/worktrees/IronClaude/issue-899.

Inputs:
- Spec: .dev/tasks/to-do/TASK-WF-buildSpec-20261201-051709/source.md (the build spec; decision background is in .dev/brainstorms/20261201-issue-899-reflect-acceptance-criteria/decision.md)
- Plan: .dev/tasks/to-do/TASK-WF-buildSpec-20261201-051709/TASK-WF-buildSpec-20261201-051709.md (11 tasks, 5 phases)
- Grounding notes: .dev/tasks/to-do/TASK-WF-buildSpec-20261201-051709/artifacts/codegraph-grounding.md
- Coverage map (lexical, advisory): .dev/tasks/to-do/TASK-WF-buildSpec-20261201-051709/artifacts/reflect-pre/coverage.json (35 inferred rows, 31 matched, density 0.114; rows with task=null are INF-005, INF-016, INF-023, INF-024)

Rules:
1. Every finding must cite a real file:line you Read in this review (spec lines, plan lines, or repository lines). Findings you cannot ground are dropped.
2. Grade by consequence, not label. BLOCKING only if correcting it would change a named decision, required behaviour, acceptance check or quoted number the plan rests on; or a required deliverable is absent in substance; or following the plan would lose or expose data, break a safety boundary or act outside the declared scope (for this task: staging `.claude/` files, editing issue 898 call at sc-workflow-protocol/SKILL.md Wave 4, naming src/superclaude/ paths in installed primitives, touching reflect SKILL.md/contract). MEDIUM = real defect nothing named rests on. NOTE = wording/form only.
3. A zero-finding result is valid; then state what you checked.
4. Do not repeat the spec back. Do not suggest features beyond the spec (scope: build exactly what the spec says).
5. Return at most 700 words as plain text in this shape, one block per finding:
   F<n> | BLOCKING|MEDIUM|NOTE | <one-line claim> | evidence: <file:line>[, <file:line>] | consequence: <what changes if corrected> | fix: <one line>
   then a final line: CHECKED: <what you covered>.

Your lens (reviewer-2, COVERAGE AND TRACEABILITY): Check that every requirement of the spec (sections 5.1 to 5.7, 8, 9 and the invariant table in section 7 rows marked Addressed) lands in some task body or acceptance criterion; that every task acceptance criterion is testable by a named command or file check; that task order and Depends on lines are correct (no task uses an output of a later task); that the plan does not add scope the spec forbids; and that the four lexically unmapped rows (INF-005, INF-016, INF-023, INF-024) are genuinely covered elsewhere in the plan or are real gaps. Also check the lexical matches the coverage map marks as matched but that are semantically weak (for example INF-033 and INF-034).
