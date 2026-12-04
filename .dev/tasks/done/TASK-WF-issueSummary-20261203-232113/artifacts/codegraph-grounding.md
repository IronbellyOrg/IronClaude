# Codegraph grounding for TASK-WF-issueSummary-20261203-232113

This package is the second repair of the first plan (surgical route, two fix cycles). The grounding records of the packages it replaced are `.dev/tasks/archive/TASK-WF-issueSummary-20261203-222101/artifacts/codegraph-grounding.md` (Resolved symbols and Dependents for the whole plan, plus the first Pre-check) and `.dev/tasks/archive/TASK-WF-issueSummary-20261203-231305/artifacts/codegraph-grounding.md` (what the first repair added). Both stay valid for every task the two repairs did not touch (Tasks 2 to 9, 12 and 13).

## Run state

- index_state: stale
- token: graph:stale
- checked_at: 2026-12-03T22:21:16Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-900
- access: none (no codegraph lookup tool is listed in the session; the CLI `status` was skipped because `codegraph init --yes` was running for this worktree)
- floor used for every lookup: Grep, Glob, Read

## Resolved symbols

Added by the second repair (Read in this run): `docs/developer-guide/branch-protection.md:36-38` (the create route `gh api --method POST repos/IronbellyOrg/IronClaude/rulesets --input <file>`), `:41` (each call prints the new ruleset with its id), `:204` (the PUT route for an existing ruleset); `tests/docs/test_branch_protection_rulesets.py:127` (pins the POST string in the guide).

## Dependents

Task 11 (owner commands under Form B) and the Task 12 runbook step now name both the PUT route (existing rulesets: `protect-master`, `protect-integration`) and the POST route (the new `protect-approvers-path` ruleset).

## Pre-check

Run after review 3 of 3 passed: every file the repaired tasks name was confirmed present, or absent as expected for files the plan creates (`.github/CODEOWNERS`, `.github/issue-watch-approvers/`, `.github/rulesets/protect-approvers-path.json`, `tests/issue_watch/test_approvers_repo_files.py`). Not verified: no test was run (plan only); the live IronClaude ruleset ids and whether GitHub accepts the path-restriction ruleset type on this plan (Task 1 settles both).
