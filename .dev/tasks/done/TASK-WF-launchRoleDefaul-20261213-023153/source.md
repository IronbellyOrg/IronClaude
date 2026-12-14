# Brief: launch account approves through its admin or maintain role by default

Repo: IronbellyOrg/IronClaude, worktree based on origin/integration. No GitHub issue; owner decided in chat 2026-12-12 and 2026-12-13.

## THE CHANGE (owner decisions, do not reopen them)

1. Flip the default of `approval_launch_account_allowed` from false to true in all three places (re-read each file first; line numbers are from origin/integration on 2026-12-13 and may have moved):
   - src/superclaude/cli/issue_watch/cycle.py:133 (dataclass field and its docstring) and :326 (`raw.get("approval_launch_account_allowed", False)`).
   - src/superclaude/cli/issue_watch/predicates.py:230 (`launch_by_role: bool = False` in ApproverPolicy). Check every other place that builds an ApproverPolicy so none keeps the old default by accident.
2. An explicit `false` in a config must still opt out. A non-boolean value must still be refused with the existing error.
3. DROP the check-config warning `approver_is_launch_account (role_opt_in)` (cycle.py around :711-712): it described the old opt-in and would now print on every setup. Keep the other warning `approver_is_launch_account (static_list)` / `(static_list_ignored)`.
4. These protections must NOT change: an id in `approval_excluded_ids` never approves (predicates.py around :284), and an approval must come strictly after the trigger label (`approval_before_trigger`, predicates.py around :396). The role rule still needs `approver_roles` on; with it off the launch account still does not approve through a role.
5. The same verdict also governs the Implement re-arm check. Read that path, state in the PR description what the new default does there, and cover it with a test.
6. Update everything that pins or describes the old default, or CI fails:
   - docs/designs/issue-watcher-setup.md: rule 3 of section 3.1 (about line 171), the config key table row (about line 130), and the other mentions of the opt-in (about lines 201, 255, 1021). Say the launch account approves through its role when it holds maintain or admin, and that `approval_launch_account_allowed: false` opts out.
   - (Also found by search: docs/designs/issue-watcher.md lines 147, 162, 997, 1016 and docs/designs/issue-watcher-zero-setup-coder-handoff.md line 62 name the opt-in; update them if they describe the old default.)
   - tests: tests/issue_watch/test_cycle.py (about lines 1128, 1202, 1483), tests/issue_watch/test_cli.py (about line 597, the role_opt_in warning test goes with the warning), tests/issue_pipeline/test_membership_parity.py (about line 95), and any status test that pins `launch_account` wording. Search `tests/` for `approval_launch_account_allowed`, `launch_by_role`, `role_opt_in` and `launch_account` to find them all.
   - claim-status and stage-status wording that names `launch_account` (src/superclaude/cli/issue_pipeline/claim_status.py around :111 and src/superclaude/cli/issue_pipeline/cli.py around :800): change it only if it says the launch account is refused by default.
   - Add one test that fails on the old code: with the key absent, a launch account holding admin or maintain is approved; with an explicit false it is not; an excluded id is still refused.

## Constraints

- Use `uv run ...` for every Python command; never stage or commit anything under `.claude/`; `.dev/tasks/` is always staged (`git add .dev/tasks`), `.dev/issues/` is never staged.
- Stay in scope: no other approver rules, no change to the approvers list file, no edit of any config under ~/.config/superclaude, no other project's config.
- Regression gate: `uv run pytest tests/issue_watch tests/issue_pipeline -q`, `make lint`, `make verify-sync` (verify-sync only matters if a primitive under src/superclaude/{skills,agents,commands,hooks,templates} changed).

## PR (a final plan task, executed after implementation passes the scope check)

Open with `/sc:pr-submit --monitor 3 --head <branch> --title "feat(issue-watch): launch account approves through its admin or maintain role by default" --body "..."`. Target IronbellyOrg/IronClaude, base integration only. Pre-PR checks of the project CLAUDE.md first (origin is IronbellyOrg/IronClaude, `git fetch origin`, rebase onto origin/integration if it moved, verify the returned URL). Never touch SuperClaude-Org/SuperClaude_Framework, never pass an Orca link flag, never merge, never force push. PR body states: the three flipped defaults, the dropped warning and why, the unchanged safeguards, the Implement re-arm effect, the test and doc changes. Mention `Refs #753` as plain text, no closing keyword. Finish by printing the PR URL, the monitor verdict and anything left for the owner.
