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

Your lens (reviewer-1, FEASIBILITY AGAINST REAL CODE): For each task, check that the anchors and assumptions it makes are true in the repository today and that the described change would work: the ID_REGEX line and Step 1B.2b wording in sc-reflect-protocol; the inventory two-way test, chain-flag test and six-row count in tests/skills/test_issue_protocol.py; the claim.md Wave 4 and Wave 5 text; chains.md rows and what other tests read chains.md; quality-gates.md schema-min list and the checkbox/numbered-line patterns; the template comment; whether Task 3 grammar (extraction rules, exit codes, atomic writes, hash definitions) is implementable and self-consistent (for example: can every listed exit code be reached; does a zero-item block verify; does a REQ-<N><ddd> token with N=899 and ordinal 001 parse as ONE token under the regex; do the 3-digit ordinals collide for some N). Also check whether tests the plan says must still pass really read the files the plan edits.
