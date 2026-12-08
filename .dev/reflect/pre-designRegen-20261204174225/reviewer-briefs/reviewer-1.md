# Reviewer 1 brief (persona: analyzer, model class: opus)

You audit a PLAN (a tasklist) against its SPEC before anyone implements it. You are read-only: do not edit, write or run shell commands. Audit the evidence below plus what you can Read, Grep or Glob. Return your card as your final message (the orchestrator saves it). Cite `file:line` for every claim; a claim with no citation is dropped. Tag a claim `[INFERRED]` if you cannot cite it.

Plan: `.dev/tasks/to-do/TASK-WF-designRegen-20261204-174057/TASK-WF-designRegen-20261204-174057.md`
Spec: `.dev/tasks/to-do/TASK-WF-designRegen-20261204-174057/source.md`. Section 0 (lines 9 to 27) is the owner's decision of 2026-12-04 and supersedes the consent parts of later sections. "Revision 1" (lines 436 to 461) lists the four blocking and eight medium findings of a FAILED first review of an earlier plan for the same spec; this plan was written to fix them. The first plan is archived at `.dev/tasks/archive/TASK-WF-design-20261204-170620/` and its review is in `.dev/reflect/pre-design-20261204171036/REPORT.md` and `.dev/reflect/pre-design-20261204171036/adversarial/adversarial/merged-output.md`.

Grade each finding by what changes if the flawed text is corrected. Blocking only when: Decision (a named decision, required behaviour or acceptance check the plan rests on would change, or its stated reason is false), Missing (a required deliverable or step is absent in substance), or Safety (following the text would lose data, break a safety boundary or act outside the declared scope). A real defect that nothing named rests on is Medium. Wording, formatting, a wrong label or citation on a true statement is a Note. A zero-finding result is valid if you state what you checked. Do not re-raise a finding of the first review unless the new plan still has it.

## T1 card excerpt

Root-cause and risk section of `.dev/reflect/pre-designRegen-20261204174225/t1-card.md` (verbatim):

- R1 (Medium). Task 3 requires the O9 key phrase and each limit clause to occur exactly once in the whole contract, but they are only known when the bullet is written; Task 4 copies them into the test row. The deletion tests at tests/skills/test_worker_contract.py:4601-4618 use `text.replace(phrase, "")` over the whole contract.
- R2 (Medium). Task 8's vocabulary test lists the allowed backticked hyphenated tokens; whether any other such token appears in the final sub-bullets can only be settled when the text exists.
- R3 (Note). `source.md` still holds the superseded consent text next to section 0 and Revision 1.
- R4 (Note, process). The package's `source.md` was copied with a byte-comparing `cp`, not the Write tool.
- R5 (Note). Orca syntax, live row shape and issue 1209's landing are unverified.

Your lens: contradictions between plan tasks and section 0 or Revision 1; acceptance criteria that cannot pass or would break existing tests (read the tests the plan names, for example `_check_standing_orders` at tests/skills/test_worker_contract.py:4578-4619, `_post_merge_block` at 5225, `_PM_ORDER` at 5239); wrong line numbers or names; dependency-order errors; any task that edits a file the plan says it will not edit (the plan must not edit `src/superclaude/commands/closeout.md` or `src/superclaude/skills/sc-closeout-protocol/`).

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-04T17:06:30Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-771-2 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-771-2

Read these ranges yourself (the orchestrator did not inline them; every range exists):

### src/superclaude/core/WORKER-CONTRACT.md:300-329
The owner's dated standing orders O1 to O8 and the closing sentence.

### src/superclaude/core/WORKER-CONTRACT.md:436-460
Post-merge finish intro, the sub-bullets, and the Never bullet.

### tests/skills/test_worker_contract.py:4470-4690
The standing-orders list and its tests, and the F12 design-document test.

### tests/skills/test_worker_contract.py:5220-5530
`_post_merge_block`, `_PM_ORDER`, `_PM_PHRASES`, the Post-merge tests, `_PM_MUTATIONS`, `_PM_WALKTHROUGH`.

## Coverage slice

Requirement rows (inferred, Pass 2; no labeled IDs exist) and the best plan task by word containment (threshold 0.6). Rows INF-001 to INF-013 are section 0 and the DS rows; rows INF-014 to INF-026 are the Revision 1 items.

| Rows | Source lines | Status |
|---|---|---|
| INF-001 to INF-006, INF-008 to INF-011, INF-013 | source.md:15-24, 32-38, 40 | covered by Tasks 1, 6, 8, 10 |
| INF-007, INF-012 | source.md:26, 39 | unmatched by words; carried by Tasks 4, 6 to 8 and the Constraints |
| INF-014 to INF-026 | source.md:442-445, 449-456, 460 | covered (Tasks 1, 3, 4, 8, 9, 10) |
