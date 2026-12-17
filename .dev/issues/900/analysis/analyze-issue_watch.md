# Analyze (deep): src/superclaude/cli/issue_watch/ approver handling for #900

Scope: `cycle.py`, `generate.py`, `predicates.py`, `github.py`, `cli.py`, `first_run.py`, `audit.py` and `.github/rulesets/` on origin/integration (d06928211). Read-only pass with git show and grep; codegraph was not used.

## Current approver flow

1. Config key `approvers_file` is required (`cycle.py:293`); `approver_roles` is `"off"` or `"on"` (`cycle.py:286`).
2. `validate_setup` (`cycle.py:416`) calls `validate_approvers(config.approvers_file, allow_empty=config.approver_roles)` (`cycle.py:338`). Checks: lstat regular file, O_NOFOLLOW open, same inode, owner equals euid, not group/other-writable, size cap, UTF-8, each line a decimal id.
3. `approver_policy` (`cycle.py:425`) and the roster read (`github.py:354` `argv_role_holders`, collaborators filtered by permission) combine static ids with maintain/admin holders into `predicates.ApproverSnapshot` (`predicates.py:234`). `verdict` (`predicates.py:266`) decides; `approval_of` (`predicates.py:334`) calls it.
4. Cycle builds the snapshot at `cycle.py:751` and `cycle.py:911` (`ApproverSnapshot.static(...)`).
5. `generate.ensure_config` (`generate.py:174`) skips with `approvers_file_exists` (`generate.py:192`), writes `approver_roles: "on"` and `approvers_file` (`generate.py:225-230`).

## Findings for #900

- Single seam: the static id set enters through `validate_approvers`. Replacing the local path with a fetched, cached text only touches `validate_setup`, `approvers_summary`, `cli.py:240-258` and the two snapshot build points. The line parser and size cap can be reused by splitting the text-parse part out of the file-checking part.
- The owner/mode/symlink checks protect a local file. For the new design they apply only to the cached copy in the state directory.
- Fail-closed already has a model: a role read failure gives `approver_roles_unreadable` warnings and `approver_roles_on_unreadable`. `approvers_stale` should follow that audit shape (`cycle.py` around lines 2065-2083, `audit.py`).
- Call budget: role reads use `github.ROLE_READ_TOTAL_S`; one more read per cycle for the list file should use the same shared budget helper (`_tf_shared`, `cycle.py:781`). Coordinate with #817 and #815.
- Generator: the module docstring and tests assume a local approvers file is written; step 7 changes `Outcome`, the skip reasons and tests in `tests/issue_watch/`.
- Rulesets: `.github/rulesets/protect-integration.json` and `protect-master.json` have `required_approving_review_count: 0`, `require_code_owner_review: false`, bypass actor RepositoryRole 5. No CODEOWNERS file and no `.github/issue-watch-approvers/` exist. `scripts/apply_org_rulesets.py` applies the files.

## Risks

- Security-sensitive: a wrong fetch path could trust a branch an agent can write; the ref must be a named branch read through the API, never a worktree.
- With roles on, an empty or missing list is already valid, so fail-closed for the file must not make the role-only setups break; decide whether `approvers_source` is required when roles are on.
- Ruleset form on the Free/Pro plan is unverified (three open owner decisions in the issue).

## Not checked

Tests under `tests/issue_watch/` were not read line by line; no live GitHub call was made.
