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

## Revision 1

- Replaces package: TASK-WF-issueSummary-20261203-222101 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261203-222101/)
- Review report: .dev/reflect/pre-issuesummary-20261203223840/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-issueSummary-20261203-231305 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261203-231305/)
- Review report: .dev/reflect/pre-issuesummary-20261203223840/re-review-1/report.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
