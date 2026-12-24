---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261224-190810
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Issue watcher: make the role report show lost approval, and close three leftovers

Source: ./source.md
Goal: `check-config --roles` names the people who would stop approving, the stop on an unreadable role list is pinned by tests, and the skip wording, two code comments and the setup guide are correct.

## Constraints

- Change only `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/first_run.py`, `src/superclaude/cli/issue_watch/dispatch.py`, files under `tests/issue_watch/` and `docs/designs/issue-watcher-setup.md`.
- Change no approval rule and do not edit `src/superclaude/cli/issue_watch/predicates.py`. Add no per-project entry anywhere.
- Keep the report's line names, order and format, and keep every reason code.
- Change no wording that an existing test pins.
- Meaning of the loss report, as sent by the coordinator on 2026-12-24 (it reports Decide's recommendation with high confidence; it is not an owner decision): "a real before-and-after. Change only _roster_read_lines in cycle.py, not predicates.py, and keep the output lines and their format. Before = roles off with the list as it is read today. After = for a config on the old shared list, roles on and no list; for a local file, roles on and the list kept; build it with the existing approver_policy function. Keep this separate from the no_approver_evidence check, which is about the config as it is now."

## Phase 1: The role report

## Task 1: Compare the list as read today with what role approval leaves

In `_roster_read_lines` of `src/superclaude/cli/issue_watch/cycle.py`, the gain and loss loop judges `before` with the role rule off and `after` with it on, both over the same list, so nobody can ever lose. Keep `before` as it is. Judge `after` against a second snapshot: the same role read, with a policy built by the existing `approver_policy` function from an empty list when `config.approvers_source` is set (the old shared list, which role approval drops) and from `static_ids` otherwise, with the role rule `on`. `config.approvers_source` is already None once roles are on, so such a config is unchanged. Leave the first snapshot in place for the `no_approver_evidence` and launch-account warnings. Update the comment above the loop. Add the test to `tests/issue_watch/test_cli.py` beside the source-mode tests, and write it before the code change so it is seen to fail.

Covers: REQ-1734001, REQ-1734002

Acceptance criteria:
- A new test uses an old-shared-list config with roles off and `check-config --roles`, with five accounts: listed with the role (no gain or loss line), listed without the role (one loss line), listed, without the role and in `approval_excluded_ids` (no line), a role holder who is not listed (one gain line), and the launch account, listed and holding the role (a gain line by default, no line when `approval_launch_account_allowed` is false). It asserts both count lines for both settings, and it failed on the loss line before the code change.
- `test_check_config_roles_reports_who_gains_authority__t_cfgcmd` in `tests/issue_watch/test_cli.py` and the first-run test in `tests/issue_watch/test_first_run.py` that expects `approver_loses_authority_count: 0` pass unchanged.
- The callers `roster_report` (the only caller of `_roster_read_lines`), `check_config_command` in `src/superclaude/cli/issue_watch/cli.py` and `first_run` in `src/superclaude/cli/issue_watch/first_run.py` need no change, and the warning lines they print are the same as before.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:325
- `uv run pytest tests/issue_watch/test_cli.py tests/issue_watch/test_first_run.py -q` passes.

## Phase 2: Stop-order tests

## Task 2: Make the roles-only stop tests notice a changed order

In `tests/issue_watch/test_cycle.py`, extend `test_a_roles_only_cycle_stops_when_the_role_list_cannot_be_read`: before the first run, store an old `pending` entry for an issue number other than 9 with the existing `_seed` helper. The code order in `_Cycle._steps` of `src/superclaude/cli/issue_watch/cycle.py` (cleanup, then the stop, then the issue search) is already correct and does not change. Replace the assertion that there are no decision lines with one that the only decision line is the cleanup of the seeded entry, and assert that the issue search command (`_discover_argv(world)`) was not run.

Covers: REQ-1734001, REQ-1734002

Acceptance criteria:
- For every parameter case, the stopped cycle writes exactly one decision line, the `pending_orphan` cleanup of the seeded entry, and `_discover_argv(world)` is not among the commands run.
- On a real run the seeded entry is stored as `abandoned`; on a dry run the stored entry stays `pending`.
- The rest of the test, including the approval after the wait, still passes.
- Temporarily moving the `self._sweep()` call below the pending stop makes the test fail, and so does temporarily running `self._discover()` before that stop. `./artifacts/t2-order-mutations.log` records both failing runs, and `git diff` shows no change to `cycle.py` from these two trials afterwards.
- `uv run pytest tests/issue_watch/test_cycle.py -q` passes.

## Phase 3: Small leftovers

## Task 3: Reword the skip message for an owner this computer leaves out

In `src/superclaude/cli/issue_watch/dispatch.py`, the `foreign_owner` entry of `SKIP_REASONS` opens by saying the owner is not `IronbellyOrg` or `IronbellyGroup`, which is false when this computer's `allowed_owners` leaves one of the two out. Replace the text with: "this computer does not serve the repo's owner: only IronbellyOrg or IronbellyGroup can be served, and this computer's allowed_owners setting may leave one of the two out; a personal repository, another organization or a fork held outside them is refused (the owner comes from the repo list or from the repo named in the config)". The only reader of the text is the `run-all` report in `src/superclaude/cli/issue_watch/cli.py`.

Covers: REQ-1734001, REQ-1734002

Acceptance criteria:
- `test_run_all_says_why_an_owner_is_refused` in `tests/issue_watch/test_cli.py` keeps its five pinned phrases and also asserts that the reason text starts with `this computer does not serve the repo's owner`.
- The reason code `foreign_owner` is unchanged and `tests/issue_watch/test_dispatch.py` and `tests/issue_watch/test_repos.py` pass unchanged.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:596
- `uv run pytest tests/issue_watch -q` passes.

## Task 4: Give each first-run step its own comment number

In `first_run` of `src/superclaude/cli/issue_watch/first_run.py`, two step comments are numbered 4. Renumber the dry-run, lock and restart comments to 5, 6 and 7, which matches the numbered list in the module docstring. Change no code.

Covers: REQ-1734001, REQ-1734002

Acceptance criteria:
- The step comments in `first_run` read 1 to 7 once each, in order.
- The diff of `first_run.py` touches comment lines only, and `uv run pytest tests/issue_watch/test_first_run.py -q` passes.

## Phase 4: Guide

## Task 5: Correct the setup guide

Depends on: Task 1

In `docs/designs/issue-watcher-setup.md`, section 3.3 (the bullet that starts `When readable:`): say that, for a config with roles off (R1:F4), the loss lines compare who can approve today with who could with role approval on; that for a config naming the retired IronClaude list with roles off, the after side has no list, so the loss lines name the listed people who would stop approving; and that with a local `approvers_file` the list is kept. Say too that without `owner_account_id` the report does not know the signed-in account, which the watcher counts as a launch account, so a gain or loss line for that account can be wrong (R1:F3). Remove the sentence saying these lines do not show the loss for the retired list. Say there that once roles are on, the report cannot show this loss, because the list is no longer read, so a person reads the `approvers_file_id_without_role` lines with the installed version before upgrading (section 3.8). In section 12, the bullet that starts "Under `run-all`, the sweep writes no `cycle` line": remove the `dispatch.py` line numbers and the sentence about line numbers moving, and name the code instead (`run_sweep` in `dispatch.py`, with the skip reason or condition already written beside each case).

Covers: REQ-1734001, REQ-1734002

Acceptance criteria:
- Section 3.3 matches what the report from Task 1 prints, and contains the sentence about reading the `approvers_file_id_without_role` lines before upgrading, with a pointer to section 3.8.
- No `dispatch.py` line number remains anywhere in the guide, and every function, Python file and reason code the changed bullet names exists in `src/superclaude/cli/issue_watch/` (F1).
- The diff of the guide touches only those two bullets.
- `uv run pytest tests/issue_watch -q` passes.
