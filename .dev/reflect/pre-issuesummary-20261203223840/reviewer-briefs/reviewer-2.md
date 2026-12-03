# Reviewer 2 brief (persona: qa, UC-1 pre-execution)

## T1 card excerpt

Verbatim slice of `.dev/reflect/pre-issuesummary-20261203223840/t1-card.md` (the "Coverage / acceptance" section):

The coverage matrix is `.dev/reflect/pre-issuesummary-20261203223840/artifacts/coverage-matrix.json`. The spec has no labeled requirement ids (parsed_count 0), so Pass 2 inferred 11 quote-pinned rows (INF-001 to INF-011); all 11 quotes matched their cited spec lines. Ten rows map to a task by containment. INF-006 ("it must build on the combined list", source.md:13) has no containment match (ratio 0.5556), but it is covered in substance by the plan's Constraints (plan:20) and by Task 6, which passes `allow_empty=config.approver_roles` (plan:94). coverage_pct_union 0.9091; S_dev_density 0.0909; coverage_degraded parsed-sparse.

The deterministic matches are loose in places: INF-001 maps to Task 1 (ratio 0.6) although the CODEOWNERS and ruleset work is in Tasks 10 and 11 (plan:140-155); INF-010 maps to Task 5 although tests are spread over every task.

The summary points to the issue's own text for the "Done when" list, which is not in source.md. Against that list the plan covers: repo-branch read (Tasks 3, 6, 7), reviewed list changes (Tasks 1, 10, 11), fail-closed tests (Task 6, plan:97-98), generator change (Task 9), migration written down (Task 12), Coder issue (Task 13, draft only, plan:180).

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

`plan` means `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-222101/TASK-WF-issueSummary-20261203-222101.md`.

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-03T22:21:16Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-900 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-900

### .dev/tasks/to-do/TASK-WF-issueSummary-20261203-222101/source.md:1-36

```markdown
# Summary: #900 Issue watcher: read each project's approvers list from a protected file in the IronClaude repo, not from a local file

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/900
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 30 hours
- spec-route: brainstorm — Complex security change across watcher, rulesets, audit and migration, with three open owner decisions (trusted branch, stale time, ruleset form)

## What the issue asks for

The watcher's list of accounts that may approve work is a local file anyone running as the same user can edit. The issue moves the list into the IronClaude repo on a protected branch, protected by CODEOWNERS and a ruleset. The watcher reads it each cycle through `approvers_source`, records the commit SHA, and refuses approvals when the read fails or the list is bad. The generator stops writing a local file, and both projects are migrated.

Issue 753 (PR #1167, merged 2026-12-03) already made maintainers and admins approvers through a role read each cycle (`approver_roles: "on"`), and made an empty approvers file valid when roles are on. That does not move the static list, so 900 is still needed, but it must build on the combined list. Line numbers in the issue text are out of date (see the accuracy check).

Plan status: no tasklist or plan exists for #900 (no `.dev/tasks` package or `.dev/issues/900` plan files; only `scout.md` and `clickup.json`). Plans for #753 exist under `.dev/issues/753/` and are the closest reference.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/issue_watch/cycle.py` | `validate_approvers` (338), `approvers_summary` (407), `validate_setup` (416), `approver_policy` (425), snapshot build (751, 911); config key `approvers_file` |
| `src/superclaude/cli/issue_watch/generate.py` | `ensure_config` (174); skip `approvers_file_exists` (192); writes `approver_roles`/`approvers_file` (225-230) |
| `src/superclaude/cli/issue_watch/predicates.py` | `ApproverSnapshot` (234), `verdict` (266), `approval_of` (334) |
| `src/superclaude/cli/issue_watch/github.py` | `argv_role_holders` (354); where the new one-read-per-cycle fetch fits |
| `src/superclaude/cli/issue_watch/audit.py` | Audit format to extend with the commit SHA and `approvers_stale` |
| `src/superclaude/cli/issue_watch/cli.py` | `check-config` (240-258) |
| `.github/rulesets/protect-master.json`, `protect-integration.json` | 0 required reviews, no code-owner review, role bypass; must change for the list path |
| `scripts/apply_org_rulesets.py` | Applies the ruleset files |
| `.github/CODEOWNERS`, `.github/issue-watch-approvers/` | Do not exist yet; to create |
| `tests/issue_watch/`, `tests/org_rulesets/` | Tests to extend |
| Issues #753, #722, #928, #839, #817, #815 | Related work and limits |

## Analysis

- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/900/analysis/analyze-issue_watch.md`
- Accuracy check: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/900/accuracy-check.md`
```

### .dev/reflect/pre-issuesummary-20261203223840/artifacts/coverage-matrix.json

Artifact ref preserved verbatim for the evidence validator; read it from that path (11 inferred rows, containment matches, S_dev_density 0.0909).

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-001: list in the IronClaude repo on a protected branch, CODEOWNERS and a ruleset | - | mapped to Task 1 (0.6); substantively Tasks 10, 11 | source.md:11; plan:30, plan:140-155 |
| INF-002: read each cycle via `approvers_source`, record the commit SHA | - | mapped to Task 6 (0.625); also Tasks 3, 7 | source.md:11; plan:59, plan:94 |
| INF-003: refuse approvals when the read fails or the list is bad | - | mapped to Task 8 (0.6667); substantively Tasks 6, 7 | source.md:11; plan:94, plan:106 |
| INF-004: generator stops writing a local file | - | mapped to Task 9 (0.8) | source.md:11; plan:127-136 |
| INF-005: both projects are migrated | - | mapped to Task 13 (0.6667); substantively Task 12 | source.md:11; plan:165-184 |
| INF-006: build on the combined list (issue 753) | - | unmapped by containment (0.5556); covered by Constraints | source.md:13; plan:20 |
| INF-007: audit format extended with the commit SHA and `approvers_stale` | - | mapped to Task 5 (0.8333) | source.md:25; plan:79-86 |
| INF-008: rulesets must change for the list path | - | mapped to Task 1 (0.9091); substantively Task 11 | source.md:27; plan:151-161 |
| INF-009: CODEOWNERS and `.github/issue-watch-approvers/` to create | - | mapped to Task 10 (0.6667) | source.md:29; plan:140-149 |
| INF-010: tests to extend | - | mapped to Task 5 (1.0); tests appear in every task | source.md:30 |
| INF-011: three open owner decisions | - | mapped to Task 1 (0.7); decisions in Constraints | source.md:7; plan:19 |
