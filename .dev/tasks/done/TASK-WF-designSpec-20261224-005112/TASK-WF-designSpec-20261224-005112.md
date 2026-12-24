---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261224-005112
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Issue watcher: set up any eligible project with no file in IronClaude (pull request 1)

Source: ./source.md
Goal: The issue watcher serves only repositories of IronbellyOrg and IronbellyGroup, sets up an eligible one with no per-project file in this repository, takes its maintain and admin role holders as approvers, and existing configs stop reading the IronClaude approver lists.

## Constraints

- This plan is pull request 1 only. Do not delete, edit or move anything in `.github/issue-watch-approvers/`, `.github/CODEOWNERS`, `tests/issue_watch/test_approvers_repo_files.py`, `scripts/staging_parity.py`, the `release-pieces.json` data file, or the list reader (`github.read_approvers_source`, the saved copy `approvers-cache.json`). Deleting the three approver list files and then the reader are later pull requests with their own plans, after people have upgraded every computer.
- The pull request refers to issue 1715 without closing it: removing the existing entries, half of the fourth acceptance criterion, stays open until the later pull requests.
- Add no per-project file or entry anywhere in this repository. The two organization names are the only names added.
- Add no new setting, GitHub call, permission, saved file or audit reason. Do not change `predicates.verdict`. Keep the audit words `approvers_commit`, `approvers_age_s` and `approvers_stale`.
- Unreadable data approves nobody.
- The owner accepted on 2026-12-24 that this work touches files outside the issue's allowed paths and passes 600 changed lines.
- Tests make no live GitHub call. Extend existing test files; add none.
- In the task text, "the retired source" means an `approvers_source` whose repository is `IronbellyOrg/IronClaude` (compared ignoring case) and whose branch is exactly `integration`. "Roles only" means a loaded config with neither a local `approvers_file` nor an `approvers_source`. Paths given without a folder are under `src/superclaude/cli/issue_watch/`.

## Phase 1: Only the two organizations are served

## Task 1: Fix the allowed organizations to IronbellyOrg and IronbellyGroup

Implement `./source.md` section 3.8. In `cycle.py` add `ALLOWED_ORGS` and make `load_config` refuse a `repo` owned by anyone else. In `defaults.py` take `BUILTIN_ALLOWED_OWNERS` from that constant and make `load_defaults` refuse an `allowed_owners` value that names any other owner, so the setting can only narrow. In `dispatch.py` rewrite the `foreign_owner` text of `SKIP_REASONS`, and in `cli.py` make `_report` print it on a `foreign_owner` line (F1). Do not query GitHub for fork status and do not change how `repos.list_repos` reads the owner from the worktree's `origin`: IronClaude is itself a fork and must stay served.

Covers: REQ-1715001, REQ-1715002

Acceptance criteria:
- With no defaults file, `list_repos` as `run_sweep` calls it keeps repositories of `IronbellyOrg` and of `IronbellyGroup`, in any letter case.
- A repository of another organization, a personal repository, and a fork held by an owner outside the two (for example a person's fork of IronClaude) are skipped `foreign_owner`; `IronbellyOrg/IronClaude`, a fork held inside, is kept. The `run-all` output line of that skip prints the reason text, which names both organizations and these three refused kinds and says that this computer's `allowed_owners` setting may also leave the owner out (R1:N1), and a test checks that output (F1).
- A config whose `repo` is outside the two organizations is `config_invalid`, with a message naming both, for a hand-written config too.
- `allowed_owners` naming only one of the two narrows the sweep to it; naming any other owner, alone or beside them, is `config_invalid`. The names are compared ignoring case, and a test loads a lower-case name (R1:F4).
- `run_sweep` also skips, as `foreign_owner`, a loaded config whose `repo` owner is not in `allowed_owners`, ignoring case, and a test checks it (R1:F3).
- A test in `tests/issue_watch/test_defaults.py` loads `OWNERS` from `scripts/worktree_cleanup.py` and finds the same names as `cycle.ALLOWED_ORGS`, ignoring case. The script is not changed.
- The `Approved` field and Project checks of `dispatch._precheck` are unchanged: a repository of an allowed organization still needs both.
- Tests that use another owner in a config or defaults file are updated, among them `_OTHER_REPO` (`test_cycle.py:6191`), `test_cycle.py:1190`, `test_pending_list_cli.py:297` and the expectations of `test_defaults.py:24-44`. `uv run pytest tests/issue_watch tests/issue_pipeline` passes.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:583

## Phase 2: A config with no list is valid everywhere

## Task 2: Accept a roles-only config in the loader and in every reader of the list

Depends on: Task 1

Implement `./source.md` sections 3.1 and 3.2. In `cycle.py` add `RETIRED_SOURCE_BRANCH`, the `Config.retired_source_ignored` field and the `Config.roles_only` property, change `load_config`, `validate_setup`, `load_approvers` and `approver_policy` as those sections give them, and update the comment on `drop_launch_from_static` in `predicates.py`. Set `defaults.APPROVERS_BRANCH` from the new constant. In `cli.py` change `check_config_command` and its docstring, and in `src/superclaude/cli/issue_pipeline/cli.py` change `_static_approver_ids`, so that no reader passes a missing path to `validate_approvers` or `approvers_summary`. The loader and the readers change together because a loaded roles-only config crashes any reader that was not updated.

Covers: REQ-1715002, REQ-1715004

Acceptance criteria:
- The loader follows this table: no list key with `approver_roles` `"on"` loads as roles only; no list key with roles `"off"` or absent is `config_invalid`; both list keys together are `config_invalid`; a local `approvers_file` behaves as before; the retired source with roles on loads with `approvers_source` None, `approvers_file` None and `retired_source_ignored` True; the retired source with roles off or absent is kept and read as before; any other `approvers_source`, including the same repository on `master` or `Integration` and the watched repository when it is not IronClaude, is `config_invalid` with roles on and with roles off. `ironbellyorg/ironclaude` on `integration` counts as the retired source.
- The refusal for no list contains both `approvers_file must be` and `approvers_source`, so `test_cycle.py:236` and `:399` still pass.
- A full cycle on a config that names the retired source with roles on makes no approvers-list call and ignores a fresh `approvers-cache.json` in its state directory, so an edit of that local file adds no approver.
- On a roles-only config, `check-config`, `stage-status`, `claim-status` and `once --dry-run` run with no traceback, a maintain holder's approval is accepted by `stage-status`, `claim-status` and `once --dry-run`, `check-config` prints no `approvers_file mtime` and no `approvers_commit` line, and a full cycle runs.
- `check-config` on an ignored source exits 0 and prints `note: approvers_source ignored (retired IronClaude list)`.
- With no local file the account the watcher runs as is never a list approver. On a roles-only config a launch account that holds only write is refused, one that holds admin is accepted, and with `approval_launch_account_allowed` false it is refused, also in `stage-status` and `claim-status` when `owner_account_id` is absent.
- An account that approved as maintain and is missing from the next cycle's role list is refused in that cycle.
- Existing project configs that name the IronClaude list are thereby moved over to repository roles with no edit; the three list files are not touched.
- The other callers of `load_config` still work: `first_run`, `_enable`, `failed_step`, `ensure_config`, `run_sweep`, `_opened_this_sweep`, `_child_next_permitted`, `_load_pending_inputs`, `_load_stage_inputs` and `_load_claim_inputs`. Tests that expected a list to be read with roles on now expect it ignored, including `tests/issue_watch/test_generate.py` at the source assertion near line 122 and at line 332, which reads `approvers_source.path`; the source-mode tests with roles off still pass unchanged.
- `uv run pytest tests/issue_watch tests/issue_pipeline` passes, with new tests for the table rows and the cases above.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:325

## Phase 3: The operator can see who approves

## Task 3: Report roles-only approvers and warn when nobody can approve

Depends on: Task 2

Implement `./source.md` section 3.3 in `roster_report` and `_roster_read_lines` of `cycle.py`. These lines are printed by `check-config` (`cli.py`) and copied into `first-run.txt` by `first_run.py`.

Covers: REQ-1715002

Acceptance criteria:
- On a roles-only config the first line is `approvers: maintain and admin role holders only` in place of the `static_ids` line, and the two lines about listed ids without a role are not printed. Configs with a list print what they print today, except the warning change below.
- `warning: no_approver_evidence` is printed when `predicates.verdict` allows none of the listed ids and role holders together, judged with the config's own roles setting (not the forced-on copy that `check-config --roles` uses), also when no role read is made. A local list holding only ids from `approval_excluded_ids` with roles off gives the warning.
- A local list with a usable id gives no such warning when the role read fails.
- On a roles-only config, `warning: approver_is_launch_account (role)` is printed when the role list is readable, `owner_account_id` is set and that account can approve by role; it is not printed when the account is excluded, when `approval_launch_account_allowed` is false, or when it holds only write.
- `uv run pytest tests/issue_watch` passes, with new tests in `test_cycle.py` or `test_cli.py` for each case above.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:325

## Phase 4: A role outage is loud

## Task 4: Stop a roles-only cycle when the role list cannot be read

Depends on: Task 2

Implement `./source.md` section 3.4 in `_Cycle._steps` of `cycle.py`. Use the `_LastResult` wrapper and `github.rate_limit_wait` the way `_login_step` does, and `record.set_next_permitted` to store the wait. Today a failed role read only writes the `approver_roles_unreadable` warning and the cycle goes on.

Covers: REQ-1715002, REQ-1715003

Acceptance criteria:
- On a roles-only config, every role-read failure except a rate limit writes the existing warning, runs `_sweep`, then ends with exit 3 and reason `approvers_unreadable`: no issue is looked for and nothing is launched.
- A rate-limited role read with a reset header stores that time, ends with exit 5 and the reason `rate_limit_wait` returns (`rate_limited` or `rate_limit_clamped`), writes one warning whose `wait_s` is the same wait, looks for no issue and launches nothing.
- After either stop, the next cycle with a good read (after the stored wait) approves the same issue; unreadable role data is never counted as approval.
- A config with a list behaves as today: warning, cycle continues, listed ids approve.
- A dry run follows the same path, so `first_run` and `once --dry-run` see the same result.
- `uv run pytest tests/issue_watch` passes, with new tests in `test_cycle.py` for the cases above.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:583

## Phase 5: No watcher is switched on that nobody can approve for

## Task 5: Add the `approvers` step to the first run

Depends on: Task 3

Implement `./source.md` section 3.5 in `first_run.py`: after the `roster_report` lines and before the trigger label step, fail when those lines hold `warning: no_approver_evidence`. Add `"approvers"` to `first_run.STEPS` after `"config"`.

Covers: REQ-1715002

Acceptance criteria:
- A refused role list (403) or a timeout on a roles-only config fails the step `approvers` with reason `approvers_unreadable`, and so does a rate-limited read; the config stays `enabled: false` and no trigger label is created.
- An empty role list, a role list holding only the launch account with `approval_launch_account_allowed` false, and a local list holding only excluded ids each fail the step with reason `no_approver_evidence`. The launch-account case needs `owner_account_id` in the config, which generated configs always hold.
- The step passes when the launch account is the only admin and the opt-out is not set, and when a local list has a usable id although the role read fails.
- `dispatch.run_sweep` retries a failed `approvers` step hourly like the other later steps, not on every sweep as it does for `config`.
- A config that is already enabled still runs no first run.
- `test_first_run.py:192-196` lists an account other than the launch account (its only listed id today is the launch account, which is dropped), and the rule is not weakened to keep it green.
- `uv run pytest tests/issue_watch` passes; the step lists asserted in `test_first_run.py` include `approvers`.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:583

## Phase 6: Setup needs nothing from IronClaude

## Task 6: Generate a project config with no approver list

Depends on: Task 1, Task 4, Task 5

Implement `./source.md` section 3.6. In `generate.py`, `ensure_config` stops reading `.github/issue-watch-approvers/<name>.txt`, writes no `approvers_source`, writes `"approval_launch_account_allowed": true` beside the existing `"approver_roles": "on"`, and its module docstring says so. Delete the skip reasons `no_approvers_in_repo` and `approvers_read_failed` from `dispatch.SKIP_REASONS`.

Covers: REQ-1715001

Acceptance criteria:
- A contributor or administrator can set up an eligible project with no change to the IronClaude repository: for a repository named `Brandnew` of an allowed organization with one Project and no list anywhere, `ensure_config` returns `generated` after exactly two GitHub reads (account, Projects), and the file holds `approver_roles` `"on"`, `approval_launch_account_allowed` true, `enabled` false, mode 600, and neither list key.
- For a project other than IronClaude, no recorded command names `IronbellyOrg/IronClaude`.
- A sweep test in `tests/issue_watch/test_dispatch.py` sets up a new project end to end: generated, first run passed, enabled, with no approvers-list reply available, once for each allowed organization.
- An existing config is still never rewritten.
- `ensure_config`'s caller `run_sweep` still works; the list-read cases in `tests/issue_watch/test_generate.py` are removed or replaced, and `uv run pytest tests/issue_watch` passes.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:583

## Phase 7: A refused config is loud

## Task 7: Report the sweep as unhealthy when a config is refused

Implement `./source.md` section 3.7: `_report` in `cli.py` and `_enabled` in `dispatch.py`. Today `_report` judges health from child runs only, so a sweep that skips a refused config still says `sweep: clean`.

Covers: REQ-1715002

Acceptance criteria:
- A sweep that skips a config as `config_invalid` or `config_unreadable` ends with `sweep: unhealthy (a config was refused)` and exit 1, also when the same sweep is waiting on a rate limit.
- A JSON config with no `enabled` key is skipped `not_enabled`, not `config_unreadable`, and keeps the sweep healthy.
- A sweep error is still reported first. `not_enabled` and the eligibility skips (for example `no_project` and `foreign_owner`) stay healthy, and a failed child still gives the existing unhealthy line.
- `uv run pytest tests/issue_watch` passes, with new tests in `test_cli.py` or `test_dispatch.py` for these rules.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:583

## Phase 8: The documents match the code

## Task 8: Rewrite the approver and eligibility parts of the setup guide and its upgrade runbook

Depends on: Task 6, Task 7

Update `docs/designs/issue-watcher-setup.md` as `./source.md` section 6 says: sections 0.1, 2, 3 to 3.3, 3.7, 3.8 and the reason and exit codes. The facts for the new section 3.8 are in `.dev/brainstorms/20261223-191039-issue-1715-watcher-no-project-file/merged-requirements.md`, headings "Migration order", "Answers to the ten questions" (questions 4, 6 and 8) and "Risks and unverified points".

Covers: REQ-1715003, REQ-1715004

Acceptance criteria:
- The guide states who is eligible: a repository of `IronbellyOrg` or `IronbellyGroup` (a computer may narrow this and never widen it; personal repositories, other organizations and forks held outside the two are refused; the owner is read from the local `origin`, so a transfer that leaves the old owner there is not detected (R1:F6)), with the `Approved` field, one Project or one named in the defaults file, an Orca record, a Coordinator worktree and write access. It states that eligible projects switch themselves on after a passing first run.
- It states that everyone GitHub reports as maintain or admin can approve, including through a team or the organization; that the account the watcher runs as can approve through its own role unless `approval_launch_account_allowed` is false; that a separate agent account gets write access only or goes in `approval_excluded_ids`; and the accepted risk that agents sharing the owner's login can approve.
- It holds a table of what a local edit can and cannot do, including that a hand-added `approvers_file` still adds approvers.
- It says what happens when GitHub cannot be read: during setup, during a cycle with roles only, and during a cycle with a list.
- Section 3.8 gives the migration of the three existing list files in order, with each gate: name the computers and allow one watcher per login; take a baseline with `check-config --roles` and `run-all --dry-run` that records each computer's `allowed_owners` (R1:F5); settle each listed id without a role; upgrade every computer, require `run-all --dry-run` to exit 0 after each upgrade (R1:F5) and check each enabled config for `no_approver_evidence`; the owner confirms the written list of computers before the lists are deleted. It gives the way back to the old version and says it works only while the lists exist.
- No sentence in the guide tells a reader to add a list file to IronClaude or an owner to `allowed_owners` beyond the two, and the guide no longer names the skip reasons `no_approvers_in_repo` or `approvers_read_failed` as current.

## Task 9: Update the design record and the command guide

Depends on: Task 6, Task 7, Task 8

Update `docs/designs/issue-watcher.md` (the config table, the approver rule, the `check-config` warning table near lines 1022 to 1026, the first-run steps, the skip reasons, the allowed owners and the `run-all` overall lines) and the `check-config` row of `docs/user-guide/cli-groups.md` to match `./source.md` sections 3 and 4.

Covers: REQ-1715003

Acceptance criteria:
- Both documents describe roles-only configs as the generated shape, the refusal of any other list source, the two allowed organizations, the stop on an unreadable role list (exit 3, or exit 5 for a rate limit), the `approvers` first-run step, the new launch-account warning and the unhealthy sweep for a refused config, matching the code of this branch.
- Neither document lists `no_approvers_in_repo` or `approvers_read_failed` as a current skip reason.
- The `allowed_owners` example in `docs/designs/issue-watcher-zero-setup-coder-handoff.md` names both organizations (R1:F2).
- `uv run pytest`, `make lint` and `make verify-sync` pass with all changes of this plan in place.
