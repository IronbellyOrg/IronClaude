# Reviewer 1 brief (persona: analyzer, UC-1 pre-execution, second review)

You audit a PROPOSED plan against its driving spec BEFORE any work is done. Read-only: never edit or run anything. Return one markdown card as your reply. Use Read, Grep and Glob to check claims against the real repo (worktree root `/home/coder/workspaces/worktrees/IronClaude/issue-572`).

Spec (driving): `.dev/tasks/to-do/TASK-WF-issue572Revised-20261203-231740/source.md`
Plan (under review): `.dev/tasks/to-do/TASK-WF-issue572Revised-20261203-231740/TASK-WF-issue572Revised-20261203-231740.md`

This plan is the regeneration of a first plan that failed review. The spec's section "Blocking findings of the review that the new plan must fix" lists what was wrong; the first review is at `.dev/reflect/pre-TASK-WF-issueSummary-20261203223150/REPORT.md`.

Card format: for each finding give `id`, `class` (Drift, Necessary or Note), `claim` (one or two sentences), `grade`, `location` (plan line), `citations` (repo-relative `file:line` ranges you actually Read), and `tag` (`Grounded` or `[INFERRED]`). Grade each finding by what changes if the flaw is corrected:
- `Blocking (decision|missing|safety)`: correcting it changes a named decision, acceptance check, required behaviour or quoted number the plan rests on (Decision); a required deliverable, step or behaviour named by the spec is absent in substance (Missing); or following the plan would lose or expose data or act outside the declared scope (Safety). Name the affected action and the evidence.
- `Medium:` a real weakness that nothing named rests on.
- `Note:` wording or form only.
End with `confidence: <0-1>` and `reviewer_model_self_report: <the model you run as>`. A card with zero findings must say what you checked. Do not invent findings to avoid a zero. Use one grade word per finding (no separate severity field).

Your lens (analyzer): look for defects in the plan's concrete claims. For each of Tasks 1 to 5, check that every file, line number, symbol and test the task names exists and says what the task claims, and that every acceptance command could actually pass in the planned order: run each acceptance search in your head against the repository as it would be after that task's edits (the agents still waiting for removal are excluded by the pathspecs) and look for any remaining match that the task does not clear. Pay particular attention to Task 5's change to `tests/audit/test_dnsp_all_agents_fail_bypass.py` and to Tasks 3 and 4's deletion of review-severity fixture rows (is the row count and the byte-copy requirement right?).

## T1 card excerpt

From the Tier 1 inline card (verbatim): F1: each removal task states the own-pull-request rule only through the Constraints Delivery bullet and the Covers line; no task body names the worktree step (why INF-003 matched no task). F2: the first review's blocking findings are each addressed by a named change in Tasks 3 to 5; the orchestrator pre-checked 27 paths and 48 line numbers. F3 (unverified): that every acceptance search in Tasks 3 to 5 can print nothing in the planned order.

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-03T22:20:37Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-572 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-572

### tests/audit/fixtures/rf-team-lead-fix-cycles-rule.txt:1-1
```text
- **Fix Cycles**: If a phase pipeline returns blocking findings, invoke another pipeline with a FIX request (minor findings are recorded as notes), max 2 cycles per phase. If max cycles exhausted, HALT and ask user with the open blocking findings — do NOT proceed with unresolved blocking findings.
```

### tests/skills/test_review_severity_rule.py:283-287
```python
def test_e_every_cap_edits_row_holds():
    rows = _rows("review_severity_cap_edits.yaml")
    assert len(rows) == 58
    bad = _failing_rows("review_severity_cap_edits.yaml")
    assert not bad, "cap-edits rows not applied:\n" + "\n".join(bad)
```

### src/superclaude/cli/install_retired_data.py:31-31
```python
RETIRED_AGENTS = {}
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| REQ-001 | Task 1 | covered | plan Task 1 |
| REQ-002 to REQ-004, REQ-007 to REQ-009 | Tasks 3, 4, 5 | covered | plan Tasks 3 to 5 |
| REQ-005 | Task 2 | covered | plan Task 2 |
| REQ-006 | Task 4 | covered | plan Task 4 |
| REQ-010 | Task 5 | covered | plan Task 5 |
| REQ-011 | Task 3 | covered | plan Task 3 |
| INF-003 own PR and worktree per removal | none | partial | plan Constraints |
