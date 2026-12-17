# Reviewer 1 brief (persona: analyzer, model class: opus)

You audit a PLAN (a tasklist) against its SPEC before anyone implements it. You are read-only: do not edit, write or run shell commands. Audit the evidence below plus what you can Read, Grep or Glob. Return your card as your final message (the orchestrator saves it). Cite `file:line` for every claim; a claim with no citation is dropped. Tag a claim `[INFERRED]` if you cannot cite it.

Plan: `.dev/tasks/to-do/TASK-WF-design-20261204-170620/TASK-WF-design-20261204-170620.md`
Spec: `.dev/tasks/to-do/TASK-WF-design-20261204-170620/source.md` (section 0, lines 9 to 27, is the owner's decision of 2026-12-04 and supersedes the consent parts of later sections; the plan follows it)

Grade each finding by what changes if the flawed text is corrected. Blocking only when: Decision (a named decision, required behaviour or acceptance check the plan rests on would change, or its stated reason is false), Missing (a required deliverable or step is absent in substance), or Safety (following the text would lose data, break a safety boundary or act outside the declared scope). A real defect that nothing named rests on is Medium. Wording, formatting, a wrong label or citation on a true statement is a Note. A zero-finding result is valid if you state what you checked.

## T1 card excerpt

Root-cause and deviation section of `.dev/reflect/pre-design-20261204171036/t1-card.md` (verbatim):

- F1 (Medium). source.md keeps the superseded consent text (DS-2 to DS-4 rows at lines 33 to 35, section 5, the section 6 draft, section 8 consent phrases, section 10 open decision) next to the new section 0 that supersedes it. The plan follows section 0 but an executor who reads `./source.md` end to end meets two rules. The plan's Task 1 to 6 bodies restate every changed rule.
- F2 (Note). Task 6 adds five tests, not the six of source.md lines 322 to 328: the closeout-command pin is dropped on purpose (issue 1209 changes that line).
- F3 (Note). The plan uses "O9"; the contract has O1 to O8 at lines 309 to 316.
- F4 (Medium, unverified). Task 3 appends to contract line 446 and to the Never bullet at line 457; whether any test pins their exact ends was not found by Grep.
- F5 (Note). Task 8 is conditional on issue 1209 landing and has a no-edit path.
- F6 (Note). The owner's word "closes" is read as the release operation.

Your lens: look for contradictions between plan tasks and the spec's section 0 rules, tasks whose acceptance criteria cannot pass or would break existing tests, wrong line numbers or file names, dependency-order errors, and anything in the plan that edits a file it says it will not edit (the plan must not edit `src/superclaude/commands/closeout.md` or `src/superclaude/skills/sc-closeout-protocol/`).

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-04T17:06:30Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-771-2 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-771-2

Read these ranges yourself (the orchestrator did not inline them; every range exists):

### src/superclaude/core/WORKER-CONTRACT.md:306-316
The owner's dated standing orders O1 to O8.

### src/superclaude/core/WORKER-CONTRACT.md:446-451
Post-merge finish intro and the Cleanup sub-bullet.

### src/superclaude/core/WORKER-CONTRACT.md:457
The Never bullet.

### tests/skills/test_worker_contract.py:5225-5262
`_post_merge_block`, `_PM_ORDER`, start of `_PM_PHRASES`.

### tests/skills/test_worker_contract.py:5337-5420
The Post-merge tests that read the block, and `_PM_MUTATIONS`.

### tests/skills/test_worker_contract.py:5469-5530
`test_post_merge_mutations_fail`, `_PM_WALKTHROUGH`, `test_walkthrough_cases_are_covered_by_phrases`.

## Coverage slice

Requirement rows (inferred, Pass 2; no labeled IDs exist) and the best plan task by word containment (threshold 0.6). Rows 1 to 7.

| Requirement | Source line | Status | Best task (ratio) |
|-------------|-------------|--------|-------------------|
| INF-001 O9 rule | source.md:15 | covered | Task 1 (0.929) |
| INF-002 what stays | source.md:17 | covered | Task 1 (1.0) |
| INF-003 contract text changes | source.md:19 | covered | Task 1 (0.833) |
| INF-004 issue 1209 owns closeout side | source.md:22 | covered | Task 1 (0.615) |
| INF-005 issue 771 owns coordinator side | source.md:23 | covered | Task 6 (0.65) |
| INF-006 hand-over after 1209 lands | source.md:24 | covered | Task 8 (0.733) |
| INF-007 plan consequences for tests | source.md:26 | unmatched by words (0.444) | Task 8 (heuristic miss; Tasks 4 to 6 carry it) |
