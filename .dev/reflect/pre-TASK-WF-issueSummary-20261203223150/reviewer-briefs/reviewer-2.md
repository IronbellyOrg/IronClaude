# Reviewer 2 brief (persona: qa, UC-1 pre-execution)

You audit a PROPOSED plan against its driving spec BEFORE any work is done. Read-only: never edit or run anything. Return one markdown card. Use Read, Grep and Glob to check claims against the real repo (worktree root `/home/coder/workspaces/worktrees/IronClaude/issue-572`).

Spec (driving): `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221804/source.md`
Plan (under review): `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221804/TASK-WF-issueSummary-20261203-221804.md`

Card format: for each finding give `id`, `claim` (one or two sentences), `grade`, `citations` (repo-relative `file:line` ranges you actually Read), and `tag` (`Grounded` or `[INFERRED]`). Grade each finding by what changes if the flaw is corrected:
- `Blocking (decision|missing|safety)`: correcting it changes a named decision, acceptance check, required behaviour or quoted number the plan rests on (Decision); a required deliverable, step or behaviour named by the spec is absent in substance (Missing); or following the plan would lose or expose data or act outside the declared scope (Safety). Name the affected action and the evidence.
- `Medium:` a real weakness that nothing named rests on.
- `Note:` wording or form only.
End with `confidence: <0-1>` and a line `reviewer_model_self_report: <the model you run as>`. A card with zero findings must say what you checked. Do not invent findings to avoid a zero.

Your lens (qa): audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Then check whether the plan's tasks, as ordered, cover every source requirement and whether any task depends on a later one.

## T1 card excerpt

Coverage (verbatim from `reflection-card.yaml`): parsed_count 0 (no R-/REQ-/SPEC-/T- ids in source.md); inferred_count 6; coverage_pct null; coverage_pct_union 0.8333; coverage_degraded parsed-sparse; unmapped_requirements_union [INF-003].
Matrix rows: INF-001 (source.md:11) task 1; INF-002 (source.md:11) task 1; INF-003 (source.md:11) none (0.556); INF-004 (source.md:11) task 6; INF-005 (source.md:11) task 6 (Task 7 is the real retire task); INF-006 (source.md:18) task 4.
Tier 1 finding F3: INF-003 (own PR and worktree off integration) appears only as a Constraint and a last sentence per removal task; no task says a worktree is created.

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-03T22:20:37Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-572 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-572

### .dev/tasks/to-do/TASK-WF-issueSummary-20261203-221804/source.md:1-28
```markdown
# Summary: #572 Evaluate all rf-* and other agents: keep, refactor, simplify or remove

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/572
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 24 hours
- spec-route: brainstorm — complex work across 54 agent files with breaking removals; hands off to `/sc:design`

## What the issue asks for

Record one disposition (keep, refactor, simplify or remove) for every agent file, with its reason and the command or skill that uses it, found by a search that includes skill `refs/` folders. Each removal goes through its own pull request and worktree off `integration`, is listed as a breaking change in the release notes, and is also removed from existing installs by the retire step.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/agents/` (54 files) | The agents to evaluate |
| `plugins/superclaude/agents/` | Mirror that must match |
| `src/superclaude/commands/reflect.md`, `spec-panel*.md`, `skills/sc-reflect-protocol/` | The remaining rf-* callers |
| `src/superclaude/templates/documents/`, `templates/workflow/`, `templates/modularization-template-review/` | Templates that still name rf-* agents |
| `src/superclaude/skills/sc-cli-eval-protocol/` | Now uses the three eval agents |
| `tests/unit/test_cli_install.py` | Installer list of agents (named in the 2026-11-24 comment) |
| Issues #571, #393, #536, #573 | Parent cleanup plan, retry adviser defect, PM agent text, documentation skill findings |

## Analysis

- [analyze-agents.md](analysis/analyze-agents.md)
```

### tests/unit/test_cli_install.py:63-64
```text
rf-analyst.md rf-assembler.md rf-qa-qualitative.md rf-qa.md rf-task-builder.md
rf-task-executor.md rf-task-researcher.md rf-team-lead.md root-cause-analyst.md
```

### plugins/superclaude/agents/ (directory listing, 23 agent files plus __init__.py; no rf-* file)
```text
backend-architect.md business-panel-experts.md deep-research-agent.md deep-research.md devops-architect.md finding-grader.md frontend-architect.md implement-retry-adviser.md learning-guide.md performance-engineer.md pm-agent.md python-expert.md quality-engineer.md refactoring-expert.md repo-index.md requirements-analyst.md root-cause-analyst.md security-engineer.md self-review.md socratic-mentor.md system-architect.md technical-writer.md workflow-reviser.md
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-001 disposition per agent file with reason and user | Task 1 | covered | plan Task 1 |
| INF-002 search includes skill refs/ folders | Task 1 | covered | plan Task 1 |
| INF-003 each removal own PR and worktree off integration | none (containment 0.556) | partial | plan Constraints, Tasks 3-5 |
| INF-004 breaking change in release notes | Task 6 | covered | plan Task 6 |
| INF-005 removed from existing installs by the retire step | Task 7 (matcher chose Task 6) | covered | plan Task 7 |
| INF-006 plugins mirror must match | Task 4 (matcher) | partial | plan Constraints |
