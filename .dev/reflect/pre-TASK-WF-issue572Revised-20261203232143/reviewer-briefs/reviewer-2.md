# Reviewer 2 brief (persona: qa, UC-1 pre-execution, second review)

You audit a PROPOSED plan against its driving spec BEFORE any work is done. Read-only: never edit or run anything. Return one markdown card as your reply. Use Read, Grep and Glob to check claims against the real repo (worktree root `/home/coder/workspaces/worktrees/IronClaude/issue-572`).

Spec (driving): `.dev/tasks/to-do/TASK-WF-issue572Revised-20261203-231740/source.md`
Plan (under review): `.dev/tasks/to-do/TASK-WF-issue572Revised-20261203-231740/TASK-WF-issue572Revised-20261203-231740.md`

This plan is the regeneration of a first plan that failed review. The spec's section "Blocking findings of the review that the new plan must fix" and "Defects of the first plan that the new plan must not repeat" list what was wrong; the first review is at `.dev/reflect/pre-TASK-WF-issueSummary-20261203223150/REPORT.md`.

Card format: for each finding give `id`, `class` (Drift, Necessary or Note), `claim` (one or two sentences), `grade`, `location` (plan line), `citations` (repo-relative `file:line` ranges you actually Read), and `tag` (`Grounded` or `[INFERRED]`). Grade each finding by what changes if the flaw is corrected:
- `Blocking (decision|missing|safety)`: correcting it changes a named decision, acceptance check, required behaviour or quoted number the plan rests on (Decision); a required deliverable, step or behaviour named by the spec is absent in substance (Missing); or following the plan would lose or expose data or act outside the declared scope (Safety). Name the affected action and the evidence.
- `Medium:` a real weakness that nothing named rests on.
- `Note:` wording or form only.
End with `confidence: <0-1>` and `reviewer_model_self_report: <the model you run as>`. A card with zero findings must say what you checked. Do not invent findings to avoid a zero. Use one grade word per finding (no separate severity field).

Your lens (qa): audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Then check, for each of REQ-001 to REQ-011 and each blocking finding F-01 to F-06 of the spec, whether the plan really fixes it in a task body or acceptance criterion (not only in the Constraints), whether any task depends on a later one, whether any acceptance criterion cannot be observed or checked as written, and whether the plan reaches the gate rules a plan must meet (no checkbox or numbered lines, contiguous tasks, phases with tasks, phase count within 4 to 8 for depth standard).

## T1 card excerpt

Coverage (verbatim from the Tier 1 card): parsed 11 (REQ-001..REQ-011, all matched by id); inferred 6; coverage_pct 1.0; coverage_pct_union 0.9412; unmapped_requirements_union [INF-003] (containment 0.444: the own-PR rule lives in Constraints and REQ-002, not in task wording). Matrix: REQ-001 task 1; REQ-002, 003, 004, 007, 008, 009 tasks 3, 4, 5; REQ-005 task 2; REQ-006 task 4; REQ-010 task 5; REQ-011 task 3; INF-001, INF-002 task 1; INF-003 none; INF-004, INF-005, INF-006 task 3.

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-03T22:20:37Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-572 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-572

### .dev/tasks/to-do/TASK-WF-issue572Revised-20261203-231740/source.md:1-100 (spec body, whole file; read it from disk in full: it is the document the plan is audited against)

(The spec file is 84 lines of markdown: the issue summary, the section "Revision 1: the review of the first plan" with REQ-001 to REQ-011, the six blocking findings F-01 to F-06 with their directions, the five defects not to repeat, and the facts the plan may rely on. Read the whole file.)

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| REQ-001 | Task 1 | covered | plan Task 1 |
| REQ-002, REQ-003, REQ-004, REQ-007, REQ-008, REQ-009 | Tasks 3, 4, 5 | covered | plan Tasks 3 to 5 |
| REQ-005 | Task 2 | covered | plan Task 2 |
| REQ-006 | Task 4 | covered | plan Task 4 |
| REQ-010 | Task 5 | covered | plan Task 5 |
| REQ-011 | Task 3 | covered | plan Task 3 |
| INF-003 | none | partial | plan Constraints |
