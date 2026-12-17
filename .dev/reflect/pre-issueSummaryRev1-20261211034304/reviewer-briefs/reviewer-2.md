## T1 card excerpt

You are reviewer 2, persona qa (coverage and acceptance lens). Mode: UC-1, a RE-REVIEW of a regenerated plan. You are read-only: do not edit, write or run anything; return your card as your final message.

Candidate plan: .dev/tasks/to-do/TASK-WF-issueSummaryRev1-20261211-034019/TASK-WF-issueSummaryRev1-20261211-034019.md (17 tasks)
Its source: .dev/tasks/to-do/TASK-WF-issueSummaryRev1-20261211-034019/source.md (its whole body is in your grounding hunks by path; the last section, "Revision 1", lists the prior findings M-1 to M-12)
Baseline (first plan, archived): .dev/tasks/archive/TASK-WF-issueSummary-20261211-031039/TASK-WF-issueSummary-20261211-031039.md
Output of diff -w baseline candidate: .dev/reflect/pre-issueSummaryRev1-20261211034304/artifacts/plan.diff
Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1088 (HEAD 8ba750f63, behind origin/integration)

Your job: (1) audit the coverage matrix AGAINST the spec body: confirm that REQ-1088001 to REQ-1088005 appear on Covers lines, and that no requirement-bearing span of the spec (including the issue summary narrative and the Revision 1 section) is dropped; (2) test every acceptance criterion of every task: is it observable, and can it pass on a correct implementation? Read the files a criterion searches or runs and test it (especially the `-k` selectors of Task 15 and Task 16's pytest line against the real test names and parametrize ids in tests/skills/test_closeout_protocol.py, and the search criteria of Tasks 1, 3, 4, 5, 6, 7, 9, 11, 12); (3) decide each prior blocking finding M-1 to M-5 (text in the source "Revision 1" section) as resolved, open or regressed.

Grading rule (use exactly these labels): Blocking only when correcting the text would change a named decision, required behaviour, outcome or acceptance check the plan rests on, or a required step is absent, or following the text would lose data, expose a secret or act outside scope (name which and the task). Medium is a real defect in substance that nothing named rests on. Note is wording, formatting or a wrong label or line number on a true statement. Never invent a finding; a zero-finding review is valid if you say what you checked.

Card format: a YAML document with keys verdict (PASS or FAIL), prior_blockers (list: id, state resolved or open or regressed, one line of evidence with path:line), checked (list of paths), findings (list; id, grade, task, claim, citation as path:line, consequence), confidence (0.00-1.00), reviewer_model_self_report (one line stating the model you run as).

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-11T03:10Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1088 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1088

Use Read, Grep and Glob only (do not call codegraph tools: the index is not fresh).

### .dev/tasks/to-do/TASK-WF-issueSummaryRev1-20261211-034019/source.md:1-70 (the whole spec; Read it from disk)

The spec is the summary of issue 1088 (closeout settles three items; the owner dropped the work report entry step; closeout settles two items) with the criteria block REQ-1088001 to REQ-1088005 (lines 50-57) and the Revision 1 section (lines 59 to the end).

### tests/skills/test_closeout_protocol.py:3194-3203 (GOOD_LINES today)

```python
GOOD_LINES = (
    "ISSUE settled n=12 links=closing how=closed_now note=posted\n"
    "ENTRY already_final key=acme__widgets__12 how=issue_open\n"
    "TASK none_found\n"
)
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| REQ-1088001 | M-1 | covered by Tasks 1, 3, 5, 7, 14, 15, 16, 17 | source.md:52 |
| REQ-1088002 | M-2 | covered by Tasks 2, 3, 4, 15 | source.md:53 |
| REQ-1088003 | M-3 | covered by Tasks 7, 8, 9, 13, 17 | source.md:54 |
| REQ-1088004 | M-4 | covered by Tasks 4, 5, 16 | source.md:55 |
| REQ-1088005 | M-5 | covered by Tasks 5, 6, 8 to 17 | source.md:56 |
