# Reviewer 2 brief (persona: qa, model class: haiku)

You audit a PLAN (a tasklist) against its SPEC before anyone implements it. You are read-only: do not edit, write or run shell commands. Audit the evidence below plus what you can Read, Grep or Glob. Return your card as your final message (the orchestrator saves it). Cite `file:line` for every claim; a claim with no citation is dropped. Tag a claim `[INFERRED]` if you cannot cite it.

Plan: `.dev/tasks/to-do/TASK-WF-designRegen-20261204-174057/TASK-WF-designRegen-20261204-174057.md`
Spec: `.dev/tasks/to-do/TASK-WF-designRegen-20261204-174057/source.md` (461 lines). Section 0 (lines 9 to 27) is the owner's decision of 2026-12-04 and supersedes the consent parts of later sections. "Revision 1" (lines 436 to 461) lists the four blocking and eight medium findings of a FAILED first review of an earlier plan for the same spec; this plan was written to fix them. The first plan is archived at `.dev/tasks/archive/TASK-WF-design-20261204-170620/`; its review is `.dev/reflect/pre-design-20261204171036/REPORT.md`.

Grade each finding by what changes if the flawed text is corrected. Blocking only when: Decision (a named decision, required behaviour or acceptance check the plan rests on would change, or its stated reason is false), Missing (a required deliverable or step is absent in substance), or Safety (following the text would lose data, break a safety boundary or act outside the declared scope). A real defect that nothing named rests on is Medium. Wording, formatting, a wrong label or citation on a true statement is a Note. A zero-finding result is valid if you state what you checked. Do not re-raise a finding of the first review unless the new plan still has it.

## T1 card excerpt

Coverage and acceptance section of `.dev/reflect/pre-designRegen-20261204174225/t1-card.md` (verbatim):

- Pass 1 (labeled IDs): 0 parsed. Pass 2: 26 inferred rows (`.dev/reflect/pre-designRegen-20261204174225/artifacts/coverage-matrix.json`), 24 matched by word containment (union 0.9231). Unmatched: INF-007 (source.md:26) and INF-012 (source.md:39), word-overlap misses carried by Tasks 4 and 6 to 8 and the Constraints.
- Every blocking finding F1 to F4 and medium finding F5 to F12 of the first review maps to a task: F1 to Tasks 3 and 4, F2 and F3 to Task 8, F4 to Task 10, F5 and F9 to F12 to Task 1, F6 to Task 3, F7 to Task 8, F8 to Task 9.
- Best-practice grade 4 of 5.

Your lens: audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Check that every task has an acceptance criterion a person or a test can observe, that each of F1 to F12 is really fixed by the task named (read the plan text, not the card), and that the plan covers the new sub-bullets, the line 446 clauses, the Never entry, the O9 order and its test row, the tests, the design-document edit, the paper run, the hand-over with issue 1209 and the 15-file regression run.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-04T17:06:30Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-771-2 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-771-2

The spec body is 461 lines; Read it by section (each range exists and together they cover 100 percent of the body):

### .dev/tasks/to-do/TASK-WF-designRegen-20261204-174057/source.md:1-30
Title, status, section 0.

### .dev/tasks/to-do/TASK-WF-designRegen-20261204-174057/source.md:31-60
Section 1 decisions DS-1 to DS-9 and section 2 facts.

### .dev/tasks/to-do/TASK-WF-designRegen-20261204-174057/source.md:61-135
Sections 3 and 4.

### .dev/tasks/to-do/TASK-WF-designRegen-20261204-174057/source.md:136-200
Sections 5 and 6 (consent parts superseded).

### .dev/tasks/to-do/TASK-WF-designRegen-20261204-174057/source.md:201-345
Sections 7 to 9.

### .dev/tasks/to-do/TASK-WF-designRegen-20261204-174057/source.md:346-461
Sections 10 and 11 and Revision 1.

## Coverage slice

| Rows | Source lines | Status |
|---|---|---|
| INF-008 to INF-013 | source.md:32-40 | covered by Tasks 1, 5, 6, 8; INF-012 is a word-overlap miss carried by Task 5 and the Constraints |
| INF-014 to INF-026 | source.md:442-445, 449-456, 460 | covered by Tasks 1, 3, 4, 8, 9, 10 |
