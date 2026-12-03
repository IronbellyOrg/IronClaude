## T1 card excerpt

Persona: qa. Excerpt of `t1-card.md`, section "Coverage section (qa lens)":

Pass 1 (regex) parsed 0 requirement IDs: the spec is a prose summary. Pass 2 inferred 10 rows (INF-001 to INF-010), each with a verbatim quote and a spec line; all 10 map to a task (union coverage 1.0000). `coverage_degraded: parsed-sparse` fired, so Tier 1 cannot stop.

The spec is only a summary of issue 782. The full requirement text (rows S04-F4, F5, F8, F10, F12 and the done-when lines) lives in the issue body: F4 maps to Task 4, F5 to Task 3, F8 to Task 2, F10 to Task 1, F12 to Task 5.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-03T08:10Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-782 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-782 (index reports unresolved references, so caller edges may be missing; prefer Grep and Read)

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

### .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/source.md:1-35

Read this whole file (35 lines): it is the spec body.

### .dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md:1-125

Read this whole file: it is the plan under review.

### .dev/issues/782/plan-sources/section-04.md:36-130

Read these lines: rows S04-F4, F5, F8, F10, F12 (the issue's requirement rows).

### .dev/issues/782/accuracy-check.md:1-35

Read this whole file: the verified state of the issue's claims.

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| INF-001 skill with file table and wave table | Task 2, Task 3 | covered | source.md:11 |
| INF-002 command-level Activation | Task 4 | covered | source.md:11 |
| INF-003 stub-first files | Task 1 | covered | source.md:11 |
| INF-004 file table both directions, wave ref exists | Task 5 | covered | source.md:11 |
| INF-005 template named by a wave, writing step names a template | Task 5, Task 3 | covered | source.md:11 |
| INF-008 new skill in dual-surface test | Task 9 | covered | source.md:22 |
| INF-010 test patterns copied | Task 5, Task 6 | covered | source.md:19 |
