---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-launchRoleDefaul-20261213-023153
version: "1"
priority: Medium
created_date: "2026-12-13"
---

# Launch account approves through its admin or maintain role by default

Source: ./source.md
Goal: The issue watcher's launch account (the account the watcher is logged in as) approves through its maintain or admin role when the key `approval_launch_account_allowed` is absent, an explicit `false` still opts out, the `role_opt_in` warning is gone, the excluded-ids and approval-before-trigger protections are unchanged, and a pull request on IronbellyOrg/IronClaude (base integration) carries the change.

## Constraints

- The owner decided this in chat on 2026-12-12 and 2026-12-13; there is no GitHub issue. Do not reopen the decisions in the source.
- Stay in scope: no other approver rule, no change to the approvers list file, no edit of any config under ~/.config/superclaude, no other project's config.
- Run every Python command through `uv run`; never use bare python or pip. Never stage or commit anything under `.claude/`. `.dev/tasks/` is always staged (`git add .dev/tasks`); `.dev/issues/` is never staged.
- Line numbers in this plan come from the checkout on 2026-12-13 and may have moved; re-read each file before editing.
- No primitive under src/superclaude/{skills,agents,commands,hooks,templates} changes in this plan, so `make sync-dev` is not needed.

## Phase 1: Flip the default in the source

## Task 1: Flip the three defaults and drop the role_opt_in warning

Edit `src/superclaude/cli/issue_watch/cycle.py`: in the `Config` dataclass change `approval_launch_account_allowed: bool = False` (about line 133) to `True` and rewrite its docstring to say the launch account approves through its maintain or admin role unless the key is `false`; in `load_config` change `raw.get("approval_launch_account_allowed", False)` (about line 326) to default `True`, keeping the `type(launch_allowed) is not bool` refusal and its message `approval_launch_account_allowed must be true or false`. In `roster_report` (about lines 711-712) delete the `if config.approval_launch_account_allowed:` branch that appends `warning: approver_is_launch_account (role_opt_in)`; keep the `static_list` and `static_list_ignored` warning. Update the `approver_policy` docstring (about line 665) that says the role route needs the key to be true. Edit `src/superclaude/cli/issue_watch/predicates.py`: change `launch_by_role: bool = False` in `ApproverPolicy` (about line 230) to `True`.

Every place that builds an `ApproverPolicy` in `src/` is covered by these edits: `cycle.approver_policy` (passes `config.approval_launch_account_allowed` explicitly) and `ApproverSnapshot.static` in predicates.py (about line 269, which uses the field default and so follows the new default). `claim_status.py` (about line 111) and `issue_pipeline/cli.py` (about line 800) only print `launch_account: known|unknown` and say nothing about a refusal, so they stay unchanged. Do not touch the `excluded` branch of `verdict` (about line 287), the `approval_before_trigger` check in `approval_of` (about line 395), or the rule that `role_rule` must be `on` for any role approval.

Acceptance criteria:
- With the key absent, `cycle.load_config(...).approval_launch_account_allowed` is `True`; with an explicit `false` it is `False`; with a non-boolean value (`"true"`, `1`, `0`, `None`, `"on"`) `load_config` still raises `config_invalid` naming `approval_launch_account_allowed`.
- `predicates.ApproverPolicy("", frozenset(), frozenset(), frozenset()).launch_by_role` is `True`, and `predicates.verdict` for a launch-account id that holds a role with `role_rule="on"` and `role_state="ok"` returns allowed with source `role`; an id in `excluded_ids` still returns `excluded`; with `role_rule="off"` the launch account is not allowed (its reason is now `not_member`, because the `launch_account` refusal only fires when `launch_by_role` is false).
- `cycle.roster_report` never emits `role_opt_in`; the `static_list` and `static_list_ignored` warnings and `launch_account: unknown` still appear under the same conditions as before.
- `grep -rn role_opt_in src/` prints nothing.

## Phase 2: Tests

## Task 2: Update the existing tests that pin the old default

Depends on: Task 1

Edit these files so they describe the new default; each existing refusal test either passes the explicit opt-out (`launch_by_role=False` on `ApproverPolicy`, or `approval_launch_account_allowed=False` on the config) or changes its expectation to the new result.
- `tests/issue_watch/test_cycle.py`: `test_load_config_launch_account_allowed_values__t_cfg` (about line 1128) must expect `True` for the absent key, `True` for explicit `true` and `False` for explicit `false`; `test_approver_policy_fields__t_cfg` (about line 1183) must pass `approval_launch_account_allowed=False` for the opted-out half and expect `launch_by_role is True` for the plain config (about line 1202); `test_approver_policy_source_mode_drops_the_launch_account_from_the_list__issue900` (about line 1483) and `test_policy_with_launch_account_drops_a_live_host_id_in_source_mode_only__issue900` (about line 1523) pin reason `launch_account` and need either a config with `approval_launch_account_allowed=False` or the reason `not_member` (the launch account is dropped from the list and has no role rule on); `test_approver_policy_source_mode_leaves_the_role_route_to_an_opted_in_host__issue900` (about line 1496) no longer needs the opt-in override and may be renamed.
- `tests/issue_watch/test_cli.py`: delete `test_check_config_launch_account_warning_names_its_path__t_cfgcmd` (about line 597), which asserts the dropped `role_opt_in` line; the `static_list` warning stays covered by `test_check_config_warns_when_an_approver_is_the_launch_account__r33` (about line 394). Add one assertion in a test that sets `owner_account_id` with the key absent that `role_opt_in` is not in the output.
- `tests/issue_pipeline/test_membership_parity.py`: the row `launch_account_admin_not_listed` (about line 94) builds the policy through `policy_of`, which uses the default; with the default now true its `on` expectation becomes `ALLOWED_ROLE` and its `off` expectation `NOT_MEMBER`. Add a second row or an explicit `launch_by_role=False` variant of `policy_of` so the opt-out refusal (`launch_account`) stays in the table for every consumer the file runs (`verdict`, `approval_of`, `implement_mover`, `stage_predicates.evaluate`, `claim_status`).
- Run `uv run pytest tests/issue_watch tests/issue_pipeline -q` and fix every other failure that comes from the flipped default. The files that build an `ApproverPolicy` or name the `launch_account` reason are `tests/issue_pipeline/test_claim_status.py`, `tests/issue_pipeline/test_stage_predicates.py`, `tests/issue_pipeline/test_stage_status.py`, `tests/issue_watch/test_github.py`, `tests/issue_watch/test_predicates.py` (its `_snap` helper defaults `launch_by_role=False` on purpose and its table row at about line 1112 may stay), `tests/issue_watch/test_first_run.py` and `tests/issue_watch/test_security_invariants.py`; the printed `launch_account: known|unknown` status lines are unchanged and their tests need no edit.

Acceptance criteria:
- `uv run pytest tests/issue_watch tests/issue_pipeline -q` has no failure that comes from the flipped default, and no test asserts a `role_opt_in` line as present.
- The parity table in `tests/issue_pipeline/test_membership_parity.py` still holds a row where the launch account is refused with reason `launch_account` under an explicit opt-out, for both role rule settings, and a row where it is allowed through its role by default.
- No edited test weakens the excluded-id or approval-before-trigger checks: `tests/issue_watch/test_predicates.py` and `tests/issue_watch/test_cycle.py` tests for `excluded` and `approval_before_trigger` pass unmodified.

## Task 3: Add the regression tests for the new default and the Implement re-arm path

Depends on: Task 1

Add tests that fail on the old code.
- In `tests/issue_watch/test_cycle.py` (next to the config tests at about line 1128 and using `make_config` and `ApproverSnapshot` from `tests/issue_watch/conftest.py` and `superclaude.cli.issue_watch.predicates`): one parametrized test over the config built with the key absent, the key `False` and an excluded launch account. With the key absent and a launch account id that holds maintain or admin (`approver_roles=True`, `role_state="ok"`, `role_ids` holding the id), `verdict` returns allowed with source `role`; with `approval_launch_account_allowed=False` it returns `launch_account`; with the id also in `approval_excluded_ids` it returns `excluded` even with the key absent.
- In the same file, near the Status-mover tests (about lines 6374-6452, which use `_world`, `_claimed_run`, `_run`, `_decisions`): a re-arm test where the key is absent, `approver_roles=True`, the roster read by the fake world (see `role_reply` in `tests/issue_watch/conftest.py`) lists the launch account as admin, and the newest Project Status move to `Implement` was made by the launch account's id. It must end `launched` and leave `rearmed == {9: CYCLE_NOW}`. A second case with `approval_launch_account_allowed=False` must end `implement_mover_unauthorized` and leave the store untouched, as `test_a_move_not_made_by_an_approver_ends_implement_mover_unauthorized_and_leaves_the_store__i891` (about line 6412) does. Read `_Cycle._rearm` (`cycle.py` about line 1527) first: the advance-marker check (`implement_coordinator_move`) runs before the Status-mover check, so the watcher's own moves are still skipped.
- If the fake world cannot serve a roster for that path, cover the re-arm verdict one level down instead: add a table test of `predicates.implement_mover` in `tests/issue_watch/test_predicates.py` with a default-built `ApproverPolicy`, and say in the test docstring that `cycle._Cycle._rearm` passes `self.snapshot` to it unchanged.

Acceptance criteria:
- Each new test fails when the three defaults are put back to `False` (check by temporarily reverting the defaults in a scratch run, then restoring them).
- The default test asserts three outcomes: key absent and role held gives allowed through source `role`; explicit `false` gives reason `launch_account`; an excluded id gives reason `excluded`.
- The re-arm test asserts the key-absent case launches and re-arms, and the explicit-false case ends `implement_mover_unauthorized` with no store change.

## Phase 3: Documentation

## Task 4: Update the design docs that describe the opt-in

Depends on: Task 1

Edit the following, all under `docs/designs/`, to say the launch account approves through its role when it holds maintain or admin (the role rule `approver_roles` must be on), that `approval_launch_account_allowed: false` opts out, and that the `role_opt_in` warning no longer exists.
- `docs/designs/issue-watcher-setup.md`: the config key table row (about line 130, default becomes `true`, description says `false` opts out); rule 3 of section 3.1 (about line 171); the check-config line list (about line 201: remove the `role_opt_in` sentence, keep `static_list` and `static_list_ignored`); the sentence about the launch account in the `approvers_source` bullet (about line 255, "can still approve by role when the config sets ... `true`"); the risk table row (about line 1021, which names `(role_opt_in)` and says the launch account does not approve through its role unless opted in).
- `docs/designs/issue-watcher.md`: the config key table row (about line 147), the verdict description (about line 162, "refused unless `approval_launch_account_allowed` is true"), the approver sentence (about line 997), and the warning table row `role_opt_in` (about line 1016, delete the row).
- `docs/designs/issue-watcher-zero-setup-coder-handoff.md`: the launch-level guard paragraph (about line 62: it says the launch account does not approve through its role and mentions `role_opt_in`).
- Leave `docs/designs/issue-pipeline-fu1.md` (about line 49, about hand-listing the host id in the approvers file) and `docs/testing/` unchanged: they do not describe the role default.

Acceptance criteria:
- `grep -rn role_opt_in docs/designs src tests` prints nothing, except where a doc says in one sentence that the warning was removed (none is required).
- Each edited place states the new default and the `false` opt-out; none still says the launch account is refused through its role "unless" the key is `true`.
- The doc rows state that the excluded-ids rule and the approval-after-trigger rule are unchanged, in rule 3 of section 3.1 of `docs/designs/issue-watcher-setup.md`.

## Phase 4: Gate and pull request

## Task 5: Run the gate and open the pull request with the monitor

Depends on: Task 2, Task 3, Task 4

Run `uv run pytest tests/issue_watch tests/issue_pipeline -q`, `make lint` and `make verify-sync`; report a failure that cannot be fixed instead of working around it. Stage `.dev/tasks` (`git add .dev/tasks`) and the changed files under `src/`, `tests/` and `docs/designs/`; never stage `.claude/` and never stage `.dev/issues/`. Commit with a conventional message ending with the attribution line the session gives, on the current branch `ironbelly/launch-role-default`. Run the pre-PR checks of the project CLAUDE.md: `git remote get-url origin` and `gh repo view IronbellyOrg/IronClaude --json nameWithOwner -q .nameWithOwner` both name IronbellyOrg/IronClaude, `git fetch origin`, and if `git log HEAD..origin/integration` shows commits rebase onto `origin/integration` (never force push). Then run `/sc:pr-submit --monitor 3 --head ironbelly/launch-role-default --title "feat(issue-watch): launch account approves through its admin or maintain role by default" --body "<body>"`.

The PR body states: the three flipped defaults (`Config.approval_launch_account_allowed`, the `load_config` default, `ApproverPolicy.launch_by_role`); the dropped `role_opt_in` warning and why (it described the old opt-in and would print on every setup); the unchanged safeguards (`approval_excluded_ids` wins, approval strictly after the trigger label, `approver_roles` must be on, an explicit `false` and a non-boolean value behave as before); the Implement re-arm effect (`implement_mover` judges the Status mover with the same `verdict` over the same snapshot, so a launch account holding maintain or admin now counts as an approver's move to Implement and re-arms a claimed issue, while the advance-marker check `implement_coordinator_move` still skips the watcher's own moves, and `false` restores `implement_mover_unauthorized`); the test and doc changes; and `Refs #753` as plain text with no closing keyword. The PR goes to IronbellyOrg/IronClaude with base integration only.

Acceptance criteria:
- The three gate commands pass, or the PR body and the final report list each failure that could not be fixed.
- The returned PR URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`; if it points anywhere else, stop and report it without acting on that PR. Nothing is pushed to, fetched from or opened on SuperClaude-Org/SuperClaude_Framework, no Orca link flag is passed, nothing is merged and nothing is force pushed.
- The final report prints the PR URL, the verdict of the monitor and anything left for the owner.
