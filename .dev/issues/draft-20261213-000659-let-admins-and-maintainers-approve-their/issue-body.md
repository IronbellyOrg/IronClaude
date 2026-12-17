<!-- /sc:issue feature template (simple). -->

## Feature Summary

Let the issue watcher's launch account approve issues it launched when it holds the repository admin or maintain role. The owner rule of 2026-12-12 changes the default, not the other approver rules.

## Problem Statement

On 2026-12-12, issue #1319 was held at `not_approved` with `approver_detail launch_account` even though the launch account held the admin role. The owner worked around this by setting `approval_launch_account_allowed` to `true` in the local IronClaude watcher config.

## User Story

As a repository admin or maintainer, I want to approve an issue I launched through my role, so the watcher can proceed without requiring a local opt-in.

## Proposed Solution

Change the default of `approval_launch_account_allowed` to `true` so a launch account holding admin or maintain can approve through its role. Update rule 3 and the config key table in `docs/designs/issue-watcher-setup.md`, the claim-status and stage-status wording naming `launch_account`, and tests that pin the old default. Decide whether `check-config` should retain its `approver_is_launch_account (role_opt_in)` warning when this becomes the default.

## Acceptance Criteria

- [ ] With the key absent, eligible launch accounts holding admin or maintain may approve through their role; explicit `false` still opts out.
- [ ] An ID in `approval_excluded_ids` never approves, and approval must be strictly after the trigger label (`approval_before_trigger` remains enforced).
- [ ] Rule 3, the config key table, claim-status and stage-status wording, and old-default tests reflect the new default.
- [ ] Decide and consistently implement and document whether the `role_opt_in` warning stays under the new default.

## Out of Scope

Other approvers' rules, the approvers list file, and Coder and other projects' configs.

## Components Affected (from `/sc:analyze`)

- VERIFIED `src/superclaude/cli/issue_watch/cycle.py:133`, `:326`, `:675`, `:711`: the config and parsed defaults are false, the policy receives the config value, and the role opt-in warning depends on it (read with `git grep origin/integration`).
- VERIFIED `src/superclaude/cli/issue_watch/predicates.py:284`, `:291`, `:396`: exclusion precedes role admission; the launch-account check and trigger ordering enforce the current safeguards (read with `git show origin/integration`). The same verdict also governs Implement re-arming (`predicates.py`, `implement_mover`); assess that shared impact rather than changing other approver rules.
- VERIFIED `src/superclaude/cli/issue_pipeline/claim_status.py:111` and `src/superclaude/cli/issue_pipeline/cli.py:800`: status outputs name `launch_account` (read with `git grep origin/integration`).
- VERIFIED `docs/designs/issue-watcher-setup.md:130`, `:171`, `:201`, `:255`, `:1021`: multiple descriptions refer to the existing opt-in (read with `git grep origin/integration`).
- VERIFIED `tests/issue_watch/test_cycle.py:1128`, `:1202`, `:1483`, `tests/issue_watch/test_cli.py:597`, `tests/issue_pipeline/test_membership_parity.py:95`: tests cover defaults, policy, warnings and membership parity (read with `git grep origin/integration`).
- Codegraph: index_state=fresh, checked_at=2026-12-13T01:02:28Z; degraded: graph:unlisted (MCP lookup tools unavailable; CLI status only, so analysis used git grep and git show against origin/integration). Auggie unavailable.

## Related Issues/PRs

- Overlaps #753 (CLOSED): launch-account approval through admin or maintain role and reconsideration of the warning are already covered.
- #716 (OPEN): coordinator work is adjacent to the watcher, but does not request this change.
- #655 (CLOSED): orchestrator design covers the watcher approval gate but proposes removing it instead.
- #900 (OPEN): protected approvers-list work touches the same approval area but not this default.

## Priority

Medium: planned feature to change the watcher approval default; the owner has a configuration workaround.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: integration (Assumption: integration is the intended feature PR base).

Allowed files: `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/predicates.py`, `src/superclaude/cli/issue_pipeline/claim_status.py`, `src/superclaude/cli/issue_pipeline/cli.py`, `docs/designs/issue-watcher-setup.md`, and tests under `tests/issue_watch/` and `tests/issue_pipeline/`. Assumption: fewer than 250 changed lines. Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.

Commands, in order: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Update the parsed and constructed config defaults in `cycle.py`, preserving explicit false and the existing exclusion, role and trigger checks in `predicates.py`; assess shared verdict callers, including Implement re-arming.
- Step 2: Decide the warning's treatment, then align `check-config`, claim and stage status, setup documentation and affected tests, including references beyond the key table and rule 3.

Drawback: role-qualified launch accounts gain approval authority by default, including where the shared verdict is used. Rollback: revert the change; explicitly setting the key to false opts out of launch-account role approval.

## Test plan

- Tests to add or change: in `tests/issue_watch/test_cycle.py`, replace `test_load_config_launch_account_allowed_values__t_cfg`'s absent-key expectation and cover explicit false; add a default-config test proving admin and maintain launch-account approvals (fails before the change), excluded IDs, non-role holders, and approval ordering. Update `tests/issue_watch/test_cli.py`, `tests/issue_watch/test_predicates.py`, and `tests/issue_pipeline/test_membership_parity.py` and status tests where affected; exercise shared re-arm behavior.
- Regression gate: `make test`, `make lint`, and `make verify-sync`.
- How a reviewer verifies:
  - [ ] `uv run pytest tests/issue_watch/test_cycle.py tests/issue_watch/test_predicates.py tests/issue_watch/test_cli.py tests/issue_pipeline/test_membership_parity.py tests/issue_pipeline/test_claim_status.py tests/issue_pipeline/test_stage_status.py -v` passes, including the new default and safeguards.
  - [ ] `make test`, `make lint`, and `make verify-sync` pass; `git diff --cached --name-only` lists only allowed files.

<!-- sc:issue:create template=issue-feature-simple -->
