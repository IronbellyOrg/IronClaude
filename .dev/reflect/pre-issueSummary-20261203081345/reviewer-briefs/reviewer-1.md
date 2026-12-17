## T1 card excerpt

Persona: analyzer. Excerpt of `t1-card.md`, section "Deviation section (analyzer lens)":

One deliberate departure from the issue text is correct and recorded: the issue says a test reads `SKILL.md` for an Activation section, but accuracy-check row 2 shows no `SKILL.md` has one and 25 command files do; the plan puts Activation in the command and tests it there (plan:19, Task 4, Task 6). This is a Necessary deviation with its rationale in the Constraints.

Candidate findings (grades are the T1 author's, to be challenged):

- F1, Medium. Plan:41 (Task 2) tells the executor to attribute wave refs to "the nearest of 786, 788 to 795 and 799 to 801 that the issue 716 review assigns". The executor has no such mapping in the package, so it will guess issue numbers.
- F2, Medium. Constraint at plan:19 says to edit only under `src/superclaude/` and `tests/`, but Task 8 (plan:111) also writes `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.
- F3, Medium. No task adds the command to the user docs (`docs/user-guide/commands.md:103-105` list closeout, sweep, worktrees; `CHANGELOG.md` records new commands). Whether a test requires it is UNVERIFIED.
- F4, Note. Plan:52 has a garbled clause.
- F5, Note. Wave names are provisional.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-03T08:10Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-782 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-782 (index reports unresolved references, so caller edges may be missing; prefer Grep and Read)

### .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:1-125

Read this whole file: it is the plan under review.

### src/superclaude/skills/sc-closeout-protocol/SKILL.md:28-45

Read these lines: the "Files of this skill" table the plan copies.

### tests/skills/test_closeout_protocol.py:3416-3437

Read these lines: the two-way file-table test the plan copies.

### tests/skills/test_worker_contract.py:86-92 and 895-906

Read these lines: the exact-text pin and the tuple Task 7 edits.

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| INF-006 never-as-worker list | Task 7 | covered | test_worker_contract.py:895 |
| INF-009 Activation in the command | Task 4, Task 6 | covered | plan:19 |
| INF-007 HOW-WE-WORK row and copy | Task 8 | covered | plan:107-115 |
