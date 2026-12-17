# Codegraph grounding for TASK-WF-issueSummary-20261203-231305

This package replaces TASK-WF-issueSummary-20261203-222101 (surgical repair, three blocking findings). The full grounding record of the first plan is in `.dev/tasks/archive/TASK-WF-issueSummary-20261203-222101/artifacts/codegraph-grounding.md`; its Resolved symbols and Dependents sections stay valid for every task the repair did not touch (Tasks 2 to 9, 12 and 13).

## Run state

- index_state: stale
- token: graph:stale
- checked_at: 2026-12-03T22:21:16Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-900
- access: none (no codegraph lookup tool is listed in the session; the CLI `status` was skipped because `codegraph init --yes` was running for this worktree)
- floor used for every lookup: Grep, Glob, Read

## Resolved symbols

Added by the repair (all ranges Read in this run):

- `scripts/apply_org_rulesets.py`: `PROTECTED_RULESET_IDS` (640-642), the refusal for a repo that lists them (682-683), `_check_same_name` (698-709, a differing same-name ruleset is a problem), `apply_repo` stop on any problem (859-860); the script only creates rulesets (POST), it has no update path.
- `docs/developer-guide/branch-protection.md:204`: the manual `gh api --method PUT .../rulesets/<id> --input <file>` route and the rule that a ruleset, its guide and the test change together.
- `tests/docs/test_branch_protection_rulesets.py`: `_TARGETS` (34-71), `_FULL_ROLE_FILES` (73-76, `protect-main`, `protect-aidev02`), `test_branch_rulesets` pin of review count 0 (98), `test_other_repos_full_role_derived` (134-152, other-repos files must equal `protect-master` apart from name and ref).
- `.github/rulesets/other-repos/`: `protect-main.json`, `protect-main-mirror.json` exist; `protect-aidev02.json` is optional in the test table and absent today.

## Dependents

- Task 11 now depends on `tests/docs/test_branch_protection_rulesets.py` (not named in the first plan) and on the other-repos templates under Form A; those files are applied to other owners' repositories only by their appliers (`_TARGETS`: clay, ryan), never by this plan.
- Task 10 now creates a second CODEOWNERS line for `.github/CODEOWNERS` itself; Task 1 tests a CODEOWNERS-only pull request under both forms.

## Pre-check

The repair keeps 13 tasks and 8 phases; every file the changed tasks name was confirmed present (or, for new files, absent as expected): `.github/rulesets/other-repos/protect-main.json` present, `tests/docs/test_branch_protection_rulesets.py` present, `docs/developer-guide/branch-protection.md` present, `.github/CODEOWNERS` absent (created by Task 10). Not verified: no test was run (plan only); the live IronClaude ruleset ids are read from GitHub by the owner at run time.
