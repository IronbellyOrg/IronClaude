## T1 card excerpt

You are reviewer 1, persona analyzer (root cause and deviation lens). Mode: UC-1, a RE-REVIEW of a regenerated plan. You are read-only: do not edit, write or run anything; return your card as your final message.

Candidate plan: .dev/tasks/to-do/TASK-WF-issueSummaryRev1-20261211-034019/TASK-WF-issueSummaryRev1-20261211-034019.md (17 tasks)
Its source: .dev/tasks/to-do/TASK-WF-issueSummaryRev1-20261211-034019/source.md (see the last section, "Revision 1", for the prior findings M-1 to M-12)
Baseline (first plan, archived): .dev/tasks/archive/TASK-WF-issueSummary-20261211-031039/TASK-WF-issueSummary-20261211-031039.md
Output of diff -w baseline candidate (supplied by the orchestrator): .dev/reflect/pre-issueSummaryRev1-20261211034304/artifacts/plan.diff
Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1088 (HEAD 8ba750f63, behind origin/integration)

Step 1: decide each prior blocking finding M-1 to M-5 as resolved, open or regressed by comparing the defect (text in the source "Revision 1" section, and in /home/coder/workspaces/worktrees/IronClaude/issue-1088/.dev/reflect/pre-issueSummary-20261211031749/adversarial/merged-verdict.yaml) with the candidate text. Read the real files to check that the new wording can pass on a correct implementation.
Step 2: look for NEW defects in the candidate (all 17 tasks, especially the changed and new ones: Tasks 1, 4, 5, 6, 11, 12, 14, 15, 16, 17): acceptance criteria that cannot pass on a correct edit; edits that leave a cross-file pin broken (tests that pin text, counts, line labels, byte copies); wrong order; wrong file or line pointers; a required step missing. Test every search-style acceptance criterion against the real file it searches.

Grading rule (use exactly these labels): Blocking only when correcting the text would change a named decision, required behaviour, outcome or acceptance check the plan rests on, or a required step is absent, or following the text would lose data, expose a secret or act outside scope (name which and the task). Medium is a real defect in substance that nothing named rests on. Note is wording, formatting or a wrong label or line number on a true statement. Never invent a finding; a zero-finding review is valid if you say what you checked.

Orchestrator's own check of the prior blockers (verify, do not trust): see /home/coder/workspaces/worktrees/IronClaude/issue-1088/.dev/reflect/pre-issueSummaryRev1-20261211034304/t1-card.md.

Card format: a YAML document with keys verdict (PASS or FAIL), prior_blockers (list: id, state resolved or open or regressed, one line of evidence with path:line), checked (list of paths), findings (list; id, grade, task, claim, citation as path:line, consequence), confidence (0.00-1.00), reviewer_model_self_report (one line stating the model you run as).

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-11T03:10Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1088 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1088

Use Read, Grep and Glob only (do not call codegraph tools: the index is not fresh).

### tests/skills/test_closeout_protocol.py:4078-4086 (a test that pins PROVENANCE labels against the design doc)

```python
def test_provenance_has_one_labelled_row_for_each_row_of_the_adoption_tables() -> None:
    skill_rows = _provenance_rows("### 3.1", "### 3.2")
    script_rows = _provenance_rows("### 3.2", None)
    assert len(skill_rows) == 24 and len(script_rows) == 12
```

### tests/skills/test_worker_contract.py:4308-4325 (the classification table that pins settle.sh lines)

```python
    (_CLOSEOUT_SETTLE, "gh pr", 'epj=$(gh pr view "$PR" ... ) || epj=""'): ("never-worker", _CLOSEOUT_REASON),
}
def test_classification_table_has_no_stale_entries():
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| Tasks 1-2 settle.sh | N-1 | to check | settle.sh:129-160, 1133-1199 |
| Tasks 3-6 skill refs, SKILL.md, PROVENANCE | N-2 | to check | refs/result.md:27,29; PROVENANCE.md:84 |
| Tasks 7-10 command and docs | N-3 | to check | commands/closeout.md, HOW-WE-WORK.md:297 |
| Tasks 11-12 design doc | N-4 | to check | docs/designs/sc-closeout.md |
| Tasks 13-16 tests | N-5 | to check | tests/skills/test_closeout_protocol.py, test_worker_contract.py |
| Task 17 gate | N-6 | to check | Makefile, plan Task 17 |
