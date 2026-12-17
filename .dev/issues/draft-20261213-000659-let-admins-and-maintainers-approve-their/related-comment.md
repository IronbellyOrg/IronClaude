New work was described with `/sc:issue --create` that overlaps with this issue: make the watcher's launch account approve through its admin or maintain role by default, without the local opt-in.

What the new description adds:

- The default of `approval_launch_account_allowed` changes from `false` to `true`, so a launch account that holds the admin or maintain role approves through its role when the key is absent. An explicit `false` still opts out. The owner rule is dated 2026-12-12.
- Rule 3 and the config key table in `docs/designs/issue-watcher-setup.md` change with it, as do the claim-status and stage-status wording that names `launch_account` and the tests that pin the old default.
- The two other protections stay: an id in `approval_excluded_ids` never approves, and an approval must come strictly after the trigger label (`approval_before_trigger`).
- One decision is left to the plan: whether the `check-config` warning `approver_is_launch_account (role_opt_in)` stays when the key is on by default.
- Shared impact to assess: the same verdict also governs Implement re-arming (`predicates.py`, `implement_mover`).
- Why it came up: on 2026-12-12 issue 1319 was held at `not_approved` with detail `launch_account` although the launch account holds the admin role. The owner worked around it by setting the key to `true` in the local IronClaude watcher config.

What this issue already covers:

It built the role-based approver rule and the launch-account opt-in key, shipped switched off for the launch account, and was closed on 2026-12-08. Changing the default and its wording was not part of it.

Source: /sc:issue --create 3728269575ae6c5f

<!-- sc:issue:create-related -->
