# Reviewer 2 brief (persona: qa, model class: haiku)

You audit a PLAN (a tasklist) against its SPEC before anyone implements it. You are read-only: do not edit, write or run shell commands. Audit the evidence below plus what you can Read, Grep or Glob. Return your card as your final message (the orchestrator saves it). Cite `file:line` for every claim; a claim with no citation is dropped. Tag a claim `[INFERRED]` if you cannot cite it.

Plan: `.dev/tasks/to-do/TASK-WF-design-20261204-170620/TASK-WF-design-20261204-170620.md`
Spec: `.dev/tasks/to-do/TASK-WF-design-20261204-170620/source.md` (section 0, lines 9 to 27, is the owner's decision of 2026-12-04 and supersedes the consent parts of later sections; the plan follows it)

Grade each finding by what changes if the flawed text is corrected. Blocking only when: Decision (a named decision, required behaviour or acceptance check the plan rests on would change, or its stated reason is false), Missing (a required deliverable or step is absent in substance), or Safety (following the text would lose data, break a safety boundary or act outside the declared scope). A real defect that nothing named rests on is Medium. Wording, formatting, a wrong label or citation on a true statement is a Note. A zero-finding result is valid if you state what you checked.

## T1 card excerpt

Coverage and acceptance section of `.dev/reflect/pre-design-20261204171036/t1-card.md` (verbatim):

- Pass 1 (labeled IDs): 0 parsed, because the source labels requirements `DS-n`, `FR-n`, `INV-n`. Pass 2: 13 inferred rows (`.dev/reflect/pre-design-20261204171036/artifacts/coverage-matrix.json`). Containment match: 11 of 13 (union 0.8462). Unmatched: INF-007 (source.md:26, test changes) and INF-012 (source.md:39, DS-8 unchanged files). Both are word-overlap misses: Tasks 4 to 6 carry the test changes, and the plan Constraints and Tasks 7 and 8 carry the unchanged-files rule.
- `coverage_degraded: parsed-sparse`, so no Tier 1 stop.
- Best-practice grade 4 of 5: tasks are file-specific, dependency-ordered, with observable acceptance criteria and exact test commands; Task 1 packs eight content bullets into one task.

Your lens: audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Also check that every task has an acceptance criterion that a person or a test can observe, and that the plan covers: the new sub-bullets, the line 446 clause, the Never entry, the tests, the design-document update, and the hand-over with issue 1209.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-04T17:06:30Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-771-2 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-771-2

The spec body is 423 lines; Read it by section (the orchestrator did not inline it; each range exists and together they cover 100 percent of the body):

### .dev/tasks/to-do/TASK-WF-design-20261204-170620/source.md:1-30
Title, status, section 0 (the owner decision, new rule, what stays, boundary with issue 1209, plan consequences).

### .dev/tasks/to-do/TASK-WF-design-20261204-170620/source.md:31-60
Section 1 decisions DS-1 to DS-9 and section 2 facts.

### .dev/tasks/to-do/TASK-WF-design-20261204-170620/source.md:61-135
Sections 3 and 4: marks, states, codes, the wake order, tables A and B, accounting.

### .dev/tasks/to-do/TASK-WF-design-20261204-170620/source.md:136-200
Section 5 (the question and answers; superseded) and section 6 (contract draft; consent parts superseded).

### .dev/tasks/to-do/TASK-WF-design-20261204-170620/source.md:201-345
Sections 7 to 9: edits and unchanged files, tests, verification.

### .dev/tasks/to-do/TASK-WF-design-20261204-170620/source.md:346-423
Sections 10 and 11: risks, open decision (superseded), where each requirement lands.

### .dev/tasks/to-do/TASK-WF-design-20261204-170620/artifacts (plan side)
Read `.dev/tasks/to-do/TASK-WF-design-20261204-170620/artifacts/codegraph-grounding.md` for the pre-check notes.

## Coverage slice

Requirement rows (inferred, Pass 2) and the best plan task by word containment (threshold 0.6). Rows 8 to 13.

| Requirement | Source line | Status | Best task (ratio) |
|-------------|-------------|--------|-------------------|
| INF-008 DS-1 one new sub-bullet pair, no new file/script/CLI | source.md:32 | covered | Task 1 (1.0) |
| INF-009 DS-5 marks keyed by PR number and Dispatch id | source.md:36 | covered | Task 1 (0.923) |
| INF-010 DS-6 counts to run note, tell only when unexplained | source.md:37 | covered | Task 1 (0.667) |
| INF-011 DS-7 tests extend phrase tables, paper acceptance run | source.md:38 | covered | Task 1 (0.7) |
| INF-012 DS-8 closeout, Closure clause, worktrees unchanged | source.md:39 | unmatched by words (0.571) | Task 7 (heuristic miss) |
| INF-013 DS-9 other-run and shared-handle are waiting reasons | source.md:40 | covered | Task 1 (0.667) |
