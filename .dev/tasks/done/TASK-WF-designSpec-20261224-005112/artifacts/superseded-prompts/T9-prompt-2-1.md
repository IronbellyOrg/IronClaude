3068169e52b137516b523266a2f234155f0e45bb
Review one task for spec compliance.

Task brief: ## Task 9: Update the design record and the command guide

Depends on: Task 6, Task 7, Task 8

Update `docs/designs/issue-watcher.md` (the config table, the approver rule, the `check-config` warning table near lines 1022 to 1026, the first-run steps, the skip reasons, the allowed owners and the `run-all` overall lines) and the `check-config` row of `docs/user-guide/cli-groups.md` to match `./source.md` sections 3 and 4.

Covers: REQ-1715003

Acceptance criteria:
- T9.AC1: Both documents describe roles-only configs as the generated shape, the refusal of any other list source, the two allowed organizations, the stop on an unreadable role list (exit 3, or exit 5 for a rate limit), the `approvers` first-run step, the new launch-account warning and the unhealthy sweep for a refused config, matching the code of this branch.
- T9.AC2: Neither document lists `no_approvers_in_repo` or `approvers_read_failed` as a current skip reason.
- T9.AC3: The `allowed_owners` example in `docs/designs/issue-watcher-zero-setup-coder-handoff.md` names both organizations (R1:F2).
- T9.AC4: `uv run pytest`, `make lint` and `make verify-sync` pass with all changes of this plan in place.
Global constraints: ## Constraints

- This plan is pull request 1 only. Do not delete, edit or move anything in `.github/issue-watch-approvers/`, `.github/CODEOWNERS`, `tests/issue_watch/test_approvers_repo_files.py`, `scripts/staging_parity.py`, the `release-pieces.json` data file, or the list reader (`github.read_approvers_source`, the saved copy `approvers-cache.json`). Deleting the three approver list files and then the reader are later pull requests with their own plans, after people have upgraded every computer.
- The pull request refers to issue 1715 without closing it: removing the existing entries, half of the fourth acceptance criterion, stays open until the later pull requests.
- Add no per-project file or entry anywhere in this repository. The two organization names are the only names added.
- Add no new setting, GitHub call, permission, saved file or audit reason. Do not change `predicates.verdict`. Keep the audit words `approvers_commit`, `approvers_age_s` and `approvers_stale`.
- Unreadable data approves nobody.
- The owner accepted on 2026-12-24 that this work touches files outside the issue's allowed paths and passes 600 changed lines.
- Tests make no live GitHub call. Extend existing test files; add none.
- In the task text, "the retired source" means an `approvers_source` whose repository is `IronbellyOrg/IronClaude` (compared ignoring case) and whose branch is exactly `integration`. "Roles only" means a loaded config with neither a local `approvers_file` nor an `approvers_source`. Paths given without a folder are under `src/superclaude/cli/issue_watch/`.
Start sha: 3068169e52b137516b523266a2f234155f0e45bb
Diff against the start snapshot: 
diff --git a/docs/designs/issue-watcher-zero-setup-coder-handoff.md b/docs/designs/issue-watcher-zero-setup-coder-handoff.md
index 103433b89..aff732884 100644
--- a/docs/designs/issue-watcher-zero-setup-coder-handoff.md
+++ b/docs/designs/issue-watcher-zero-setup-coder-handoff.md
@@ -38,7 +38,7 @@ Content for the template to save at `~/.config/superclaude/issue-watch-defaults.
   "trigger_label": "issue-watch:trigger",
   "approval_field": "Approved",
   "approval_option": "Yes",
-  "allowed_owners": ["IronbellyOrg"],
+  "allowed_owners": ["IronbellyOrg", "IronbellyGroup"],
   "projects": {}
 }
 ```
diff --git a/docs/designs/issue-watcher.md b/docs/designs/issue-watcher.md
index 799d4a9d2..06a9c2131 100644
--- a/docs/designs/issue-watcher.md
+++ b/docs/designs/issue-watcher.md
@@ -140,11 +140,12 @@ JSON, because Python 3.10 has no `tomllib` (`pyproject.toml:16` `requires-python
 | `project_id` | string | yes | none | Matches `^PVT_[A-Za-z0-9_-]{1,64}$` [PROPOSAL; Projects v2 node-id prefix is UNVERIFIED, FU-3] |
 | `owner_account_id` | int | no | absent | If present, an `int` (not `bool`) in 1..10^20−1; a mismatch with `gh api user` `.id` is exit 2 `account_id_mismatch` at cycle time |
 | `worktree` | string | yes | none | Absolute path, existing directory (`worktree_invalid`) |
-| `approvers_file` | string | one of the two | none | Absolute path; file rules below (`approvers_invalid`). Exactly one of `approvers_file` and `approvers_source` is given (issue 900) |
-| `approvers_source` | object | one of the two | none | `{repo, branch, path}`: the list is read once per cycle from `path` (under `.github/issue-watch-approvers/`, ending `.txt`) on the branch `branch` of `repo` (issue 900; `setup` section 3.7). The text rules below apply to the text read; the file checks (owner, mode, symlink) apply only to the saved copy `approvers-cache.json` |
+| `approvers_file` | string | when `approver_roles` is `"off"` and there is no `approvers_source` | none | Absolute path; file rules below (`approvers_invalid`). Never given together with `approvers_source`. With `approver_roles` `"on"` a config may give neither key (roles only, the generated shape, issue 1715) |
+| `approvers_source` | object | no | none | Retired (issue 1715). `{repo, branch, path}`: the only value accepted is repo `IronbellyOrg/IronClaude`, branch `integration` and a `path` under `.github/issue-watch-approvers/` ending `.txt`; anything else is `config_invalid`. With `approver_roles` `"on"` it is ignored; with `"off"` the list is read once per cycle (`setup` section 3.7). The text rules below apply to the text read; the file checks (owner, mode, symlink) apply only to the saved copy `approvers-cache.json` |
 | `approval_excluded_ids` | list of int | no | empty | Account ids whose approval never counts; wins over every other source |
-| `approver_roles` | string | no | `"off"` | `"off"` or `"on"`. `"on"`: holders of the maintain or admin role approve, and the approvers file may hold no ids |
+| `approver_roles` | string | no | `"off"` | `"off"` or `"on"`. `"on"`: holders of the maintain or admin role approve, the approvers file may hold no ids, and no list is needed |
 | `approval_launch_account_allowed` | bool | no | `true` | By default the launch account approves through its role like any role holder; `false` opts out |
+| `repo` | string | no | `IronbellyOrg/IronClaude` | `owner/name`, and the owner is `IronbellyOrg` or `IronbellyGroup`, compared ignoring case (`cycle.ALLOWED_ORGS`, issue 1715) |
 | `state_dir` | string | no | `${XDG_STATE_HOME:-$HOME/.local/state}/superclaude/issue-watch/` | Absolute after expansion; not on a deny-listed filesystem (`state_dir_unwritable` is exit 6 only when writing fails; a network FS is exit 2 `config_invalid`) |
 
 Unknown keys are rejected (exit 2), so a typo such as `enable` cannot silently leave the poller on its default. Timeouts, caps and the lease are module constants, not config (section 14): the spec makes them [PROPOSAL] values for the owner to confirm after the shadow run, not operator knobs.
@@ -159,9 +160,9 @@ Unknown keys are rejected (exit 2), so a typo such as `enable` cannot silently l
 | Content | One ID per line matching `^[1-9][0-9]{0,19}$`; lines that are blank or start with `#` are ignored; any other line makes the file invalid |
 | Non-empty | At least one ID after filtering, unless `approver_roles` is `"on"`, when a file with no ID is valid (`validate_approvers(path, allow_empty=...)`; the validator refuses an empty file only when the key is off); duplicates collapse into a `frozenset[int]` |
 
-**Approver rule (issue 753).** The approvers file is no longer the only list of who can approve. `predicates.verdict(snapshot, actor_id)` is the one membership function, used by `approval_of`, `implement_mover_check`, the `stage-status` plan-approval route and `claim-status`. In order: an id that is not a positive integer is `invalid_actor`; an id in `approval_excluded_ids` is refused (`excluded`; exclusions win over every other source); an id in the approvers file is allowed (source `static`); the launch account is refused (`launch_account`) only when `approval_launch_account_allowed` is false (the default is true, so it otherwise follows the role rule below; with `approver_roles` off it is `not_member`); with `approver_roles` `"on"` an id in the snapshot's role holders is allowed (source `role`), and a snapshot that could not be read refuses with `roles_unreadable` (fail closed); every other id is `not_member`. The snapshot (`ApproverSnapshot`, built by `github.approver_snapshot`) is read once per watcher cycle and once per verb run and held in memory only. It is two `gh api` list calls of `repos/<owner>/<name>/collaborators`, one for each of `permission=maintain` and `permission=admin` (`-F affiliation=all -F per_page=100`, paged; `argv_role_holders`), so the staleness bound is one cron period plus the 240 s cycle deadline and the cost is 2 extra calls per cycle, at most 10. The operator view of this rule is `docs/designs/issue-watcher-setup.md` section 3.
+**Approver rule (issue 753).** The approvers file is no longer the only list of who can approve. `predicates.verdict(snapshot, actor_id)` is the one membership function, used by `approval_of`, `implement_mover_check`, the `stage-status` plan-approval route and `claim-status`. In order: an id that is not a positive integer is `invalid_actor`; an id in `approval_excluded_ids` is refused (`excluded`; exclusions win over every other source); an id in the approvers file is allowed (source `static`); the launch account is refused (`launch_account`) only when `approval_launch_account_allowed` is false (the default is true, so it otherwise follows the role rule below; with `approver_roles` off it is `not_member`); with `approver_roles` `"on"` an id in the snapshot's role holders is allowed (source `role`), and a snapshot that could not be read refuses with `roles_unreadable` (fail closed); every other id is `not_member`. With no local approvers file (roles only, or the retired source) the launch accounts are dropped from the listed ids, so the launch account approves only through its own role. A generated config has no list. The snapshot (`ApproverSnapshot`, built by `github.approver_snapshot`) is read once per watcher cycle and once per verb run and held in memory only. It is two `gh api` list calls of `repos/<owner>/<name>/collaborators`, one for each of `permission=maintain` and `permission=admin` (`-F affiliation=all -F per_page=100`, paged; `argv_role_holders`), so the staleness bound is one cron period plus the 240 s cycle deadline and the cost is 2 extra calls per cycle, at most 10. When the read fails on a config with no list, the cycle writes the warning, cleans up old entries and stops before it looks for an issue: exit 3 `approvers_unreadable`, or for a rate limit exit 5 with the wait stored. With a list the cycle goes on. The operator view of this rule is `docs/designs/issue-watcher-setup.md` section 3.
 
-`check-config` prints the file's mtime (UTC ISO 8601; in source mode `approvers_source`, `approvers_commit` and `approvers_origin` instead, setup runbook section 3.3), then the lines of `cycle.roster_report`: the entry count (`approvers_file static_ids: <n>`, in source mode `approvers_source static_ids: <n>`), `approver_roles: off|on`, the launch-account line and, with `--roles` or when the key is on, the role read and the transition report (setup runbook section 3.3). It prints no ID from the file except in the lines `approvers_file_id_without_role`, `approver_gains_authority` and `approver_loses_authority`.
+`check-config` prints the file's mtime (UTC ISO 8601; in source mode `approvers_source`, `approvers_commit` and `approvers_origin` instead, setup runbook section 3.3), then the lines of `cycle.roster_report`: the entry count (`approvers_file static_ids: <n>`, in source mode `approvers_source static_ids: <n>`; with no list the line `approvers: maintain and admin role holders only` instead, and no file time), `approver_roles: off|on`, the launch-account line and, with `--roles` or when the key is on, the role read and the transition report (setup runbook section 3.3). A config that names the retired source with roles on prints `note: approvers_source ignored (retired IronClaude list)`. It prints no ID from the file except in the lines `approvers_file_id_without_role`, `approver_gains_authority` and `approver_loses_authority`.
 
 ### 4.3 Exit codes (spec section 8)
 
@@ -170,7 +171,7 @@ Unknown keys are rejected (exit 2), so a typo such as `enable` cannot silently l
 | 0 | Cycle complete (any number of launches), `disabled`, `disabled_mid_cycle`, `not_enabled` | `cycle_complete`, `disabled`, `disabled_mid_cycle`, `not_enabled`; every skip reason |
 | 1 | An unexpected exception out of the cycle, written by `once` only ([PROPOSAL]) | `cycle_crashed` |
 | 2 | Usage, config, platform, origin, Orca probe | `config_invalid`, `approvers_invalid`, `platform_unsupported`, `worktree_invalid`, `origin_mismatch`, `orca_not_found`, `account_id_mismatch` |
-| 3 | GitHub auth, scope, timeout, non-JSON, approvers list unreadable (issue 900) | `login_invalid`, `gh_auth_failed`, `gh_timeout`, `gh_non_json`, `project_read_failed`, `approvers_unreadable` |
+| 3 | GitHub auth, scope, timeout, non-JSON, approvers list unreadable (issue 900), or the role list unreadable on a config with no list (issue 1715) | `login_invalid`, `gh_auth_failed`, `gh_timeout`, `gh_non_json`, `project_read_failed`, `approvers_unreadable` |
 | 4 | Discovery truncated or duplicated | `truncated`, `discovery_duplicate` |
 | 5 | Rate limited | `rate_limited`, `rate_limit_clamped` |
 | 6 | Store or lock | `store_invalid`, `store_missing`, `lock_missing`, `lock_invalid`, `state_dir_unwritable` |
@@ -355,7 +356,7 @@ Each step lists the external calls it may make and its failure exit. "Stop" mean
 
 | # | Step | Calls | On failure | FR |
 |---|---|---|---|---|
-| 1 | Platform check (`sys.platform == "linux"`), `load_config`, `enabled` (skipped in dry-run), `validate_approvers`, worktree absolute and a directory, network-FS check of `state_dir` via `/proc/self/mountinfo` | 0 | 2 (`platform_unsupported`, `config_invalid`, `approvers_invalid`, `worktree_invalid`); `enabled: false` exits 0 `not_enabled` | FR-001, FR-027, FR-013 |
+| 1 | Platform check (`sys.platform == "linux"`), `load_config`, `enabled` (skipped in dry-run), `validate_approvers` (only when there is a local approvers file), worktree absolute and a directory, network-FS check of `state_dir` via `/proc/self/mountinfo` | 0 | 2 (`platform_unsupported`, `config_invalid`, `approvers_invalid`, `worktree_invalid`); `enabled: false` exits 0 `not_enabled` | FR-001, FR-027, FR-013 |
 | 2 | `store.lock()` | 0 | 75 `lock_held` (held, or inode changed); 6 `lock_missing`/`lock_invalid` | FR-017 |
 | 3 | `store.disabled()` | 0 | 0 `disabled` | FR-018 |
 | 4 | `store.load()`; migrate lower version; check `next_permitted_at` | 0 | 6 `store_missing`/`store_invalid`; 5 `rate_limited` if now < `next_permitted_at` | NFR-011, FR-028 |
@@ -990,11 +991,11 @@ This section records what the zero-setup work added. The per-status commands, th
 
 ### 19.1 The `run-all` loop and its caps
 
-`superclaude issue-watch run-all` (module `dispatch.py`) runs one sweep over every Orca repository and starts one `once` child per enabled repository. Caps: the whole sweep stops starting children after about 270 seconds (`LOOP_CAP_S`, read again right before each child starts, so slow setup cannot push a child past it; a child that starts just under the cap still runs up to 255 s, so one sweep can last about 525 s and the locks skip one cron tick), one child is killed after 255 seconds (`CHILD_TIMEOUT_S`, longer than the 240 second cycle deadline), and the sweep stops after the first child that reports `launched:` or `attempted:`, so one sweep starts at most one agent. The start repository rotates between sweeps (file `<state dir>/issue-watch/rotation.json`). A second sweep exits 75 through the lock file `<state dir>/issue-watch/run-all.lock`. When a child ends with the plain reason `rate_limited` the loop writes `<state dir>/issue-watch/account-rate-wait.json` and starts no child until that time; the clamped reason `rate_limit_clamped` writes nothing. `--dry-run` lists each repository and its decision, takes no lock and writes no config, rotation file or label. Exit codes: 0 clean, 1 a child failed or the repository list could not be read, 2 a configuration problem of the loop itself, 75 another sweep holds the lock.
+`superclaude issue-watch run-all` (module `dispatch.py`) runs one sweep over every Orca repository and starts one `once` child per enabled repository. Caps: the whole sweep stops starting children after about 270 seconds (`LOOP_CAP_S`, read again right before each child starts, so slow setup cannot push a child past it; a child that starts just under the cap still runs up to 255 s, so one sweep can last about 525 s and the locks skip one cron tick), one child is killed after 255 seconds (`CHILD_TIMEOUT_S`, longer than the 240 second cycle deadline), and the sweep stops after the first child that reports `launched:` or `attempted:`, so one sweep starts at most one agent. The start repository rotates between sweeps (file `<state dir>/issue-watch/rotation.json`). A second sweep exits 75 through the lock file `<state dir>/issue-watch/run-all.lock`. When a child ends with the plain reason `rate_limited` the loop writes `<state dir>/issue-watch/account-rate-wait.json` and starts no child until that time; the clamped reason `rate_limit_clamped` writes nothing. `--dry-run` lists each repository and its decision, takes no lock and writes no config, rotation file or label. Exit codes: 0 clean, 1 a child failed, a config was refused or the repository list could not be read, 2 a configuration problem of the loop itself, 75 another sweep holds the lock. The overall line is the first of these that applies: `sweep: error <reason>`; `sweep: unhealthy (a config was refused)` (a config was skipped as `config_invalid` or `config_unreadable`); `sweep: waiting until <time>`; `sweep: unhealthy (a child failed)`; `sweep: clean`. Only repositories of `IronbellyOrg` and `IronbellyGroup` are served: any other owner is `skipped foreign_owner`, printed with its reason text, and a config of an owner this computer leaves out is skipped the same way before any first-run retry.
 
 ### 19.2 Configuration folder, defaults file, generator and first run
 
-Each repository has its own file `~/.config/superclaude/issue-watch.d/<name>.json`; its approvers list is the file `.github/issue-watch-approvers/<name>.txt` on the `integration` branch of the IronClaude repo, named by the config key `approvers_source` (issue 900). The central defaults file `~/.config/superclaude/issue-watch-defaults.json` (module `defaults.py`; built-in values apply when it is absent) holds the approver logins (still accepted, no longer used by generation), the trigger label, the `Approved` field name and option, the allowed owner and a map of repository to Project id. The generator (`generate.py`) writes a missing config from reads only (launch account, the one Project, and the approvers list file, read once and checked; it makes no read of the repository's roster), mode 600, with `enabled: false` and `"approver_roles": "on"` (the watcher reads the role holders itself in every cycle). It writes no approvers file; a repository whose list file is absent on the branch is skipped with `no_approvers_in_repo`, one whose list cannot be read or is invalid with `approvers_read_failed`. A config that exists is never overwritten. The first-run check (`first_run.py`) enables the config only after six steps pass in order: config, label, state, dry run, lock test (a second cycle ends 75 while the lock is held) and restart test (the state reloads and `dispatch.json` is unchanged). Its report is `<state dir>/first-run.txt`. The config has a `repo` key (strict `owner/name`); every GitHub read and the coordinator's `stage-status --repo` use it, so a repository other than IronClaude is read as itself.
+Each repository has its own file `~/.config/superclaude/issue-watch.d/<name>.json`; it holds no approvers list, and nothing is added to the IronClaude repository for a project (issue 1715). The central defaults file `~/.config/superclaude/issue-watch-defaults.json` (module `defaults.py`; built-in values apply when it is absent) holds the approver logins (still accepted, no longer used by generation), the trigger label, the `Approved` field name and option, the allowed owners and a map of repository to Project id. The allowed owners are `IronbellyOrg` and `IronbellyGroup`; the file may leave one out and naming any other owner is `config_invalid`. The generator (`generate.py`) writes a missing config from two reads (launch account, the one Project; no roster read and no list read), mode 600, with `enabled: false`, `"approver_roles": "on"` and `"approval_launch_account_allowed": true` (the watcher reads the role holders itself in every cycle). A config that exists is never overwritten. The first-run check (`first_run.py`) enables the config only after seven steps pass in order: config, approvers, label, state, dry run, lock test (a second cycle ends 75 while the lock is held) and restart test (the state reloads and `dispatch.json` is unchanged). The `approvers` step fails when nobody can be shown to be able to approve (`approvers_unreadable` when the role list could not be read, else `no_approver_evidence`) and is retried hourly. Its report is `<state dir>/first-run.txt`. The config has a `repo` key (strict `owner/name`); every GitHub read and the coordinator's `stage-status --repo` use it, so a repository other than IronClaude is read as itself.
 
 ### 19.3 Writers
 
@@ -1002,7 +1003,7 @@ Only two modules may write to GitHub: `issue_pipeline/complete.py` (the completi
 
 ### 19.4 The `Approved` issue field is the approval (R35)
 
-The approval is the organization issue field `Approved` set to `Yes`, not a label. The watcher reads the issue's field-change events, turns each into a label-style event with the pseudo label `issue-field:Approved`, and runs the existing approval logic on it. Only a person who passes the approver rule of section 4.2 counts: someone on the approvers list (a local file, or the file read from the repo in source mode) or, with `approver_roles` `"on"`, someone who holds the maintain or admin role, and never an id in `approval_excluded_ids`. The launch account counts through its role like any role holder, unless the config sets `approval_launch_account_allowed` to false. The event id is the event time in whole epoch seconds, so two approval events on one issue within one second share an id. The old label `issue-watch:approved` is no longer read.
+The approval is the organization issue field `Approved` set to `Yes`, not a label. The watcher reads the issue's field-change events, turns each into a label-style event with the pseudo label `issue-field:Approved`, and runs the existing approval logic on it. Only a person who passes the approver rule of section 4.2 counts: someone on an approvers list (a local file, or the retired file read from the repo with roles off) or, with `approver_roles` `"on"`, someone who holds the maintain or admin role, and never an id in `approval_excluded_ids`. The launch account counts through its role like any role holder, unless the config sets `approval_launch_account_allowed` to false. The event id is the event time in whole epoch seconds, so two approval events on one issue within one second share an id. The old label `issue-watch:approved` is no longer read.
 
 ### 19.5 Approval-void rule and the Task 4 observation
 
@@ -1021,16 +1022,17 @@ The ship gate is the constant `GOVERNED_LEVELS_ALLOWED` in `launch.py`, one bool
 | `level_gated` | The issue's Pipeline asks for a level above None while the ship gate is closed (`GOVERNED_LEVELS_ALLOWED` set back to `False`; it is `True` as committed, so this word does not occur now); nothing launched. |
 | `warning: approver_is_launch_account (static_list)` | The approvers file lists the account the watcher launches with, so that account could approve its own issue; printed by `check-config` and in `first-run.txt`; a warning only. |
 | `warning: approver_is_launch_account (static_list_ignored)` | The same, with `approvers_source` (issue 900): the list is shared by every host, so the watcher drops the launch account from it and that account does not approve by the list; printed with the same lines; a warning only. Neither form is printed when the launch account is in `approval_excluded_ids`. |
+| `warning: approver_is_launch_account (role)` | A config with no list (issue 1715): the account named by `owner_account_id` can approve through its own role. |
 | `launch_account: unknown`, `warning: owner_account_id_unset` | `owner_account_id` is not set, so the check cannot name the launch account (the second line only when `approver_roles` is on). |
-| `approver_roles_read: readable (<n> holders)`, `approver_roles_read: token cannot list`, `approver_roles_read: unreadable (<kind>)` | The result of the role read of `check-config --roles` (or of `check-config` with `approver_roles` on). The transition lines `approvers_file_ids_without_role`, `approver_gains_authority` and `approver_loses_authority` follow a readable read; `transition: incomplete (<kind>)` follows any other. |
-| `warning: no_approver_evidence`, `warning: approver_roles_on_unreadable` | Nobody can be shown to be able to approve (no ids on the file, and the roster gives nobody or could not be read); the key is on and the roster was not readable. |
-| `approver_roles_unreadable` (audit warning) | One line per cycle when the key is on and the role read failed, with `role_read_kind` and, for a rate limit, `wait_s`. The cycle does not stop; role-only approvals are refused. `status` shows the latest (`approver_roles_warning`). |
+| `approver_roles_read: readable (<n> holders)`, `approver_roles_read: token cannot list`, `approver_roles_read: unreadable (<kind>)` | The result of the role read of `check-config --roles` (or of `check-config` with `approver_roles` on). The transition lines `approver_gains_authority` and `approver_loses_authority` follow a readable read, and `transition: incomplete (<kind>)` follows any other. A config with a list also prints `approvers_file_ids_without_role` (a count, or `unknown (<kind>)`) before them; a config with no list never prints that line. |
+| `warning: no_approver_evidence`, `warning: approver_roles_on_unreadable` | Under the config's own roles setting none of the listed ids and role holders can be shown to be able to approve; the key is on and the roster was not readable. |
+| `approver_roles_unreadable` (audit warning) | One line per cycle when the key is on and the role read failed, with `role_read_kind` and, for a rate limit, `wait_s`. Role-only approvals are refused; with a list the cycle goes on, and a config with no list stops (exit 3, or 5 for a rate limit). `status` shows the latest (`approver_roles_warning`). |
 | `status_moved_by_person` | `complete` found the Status already moved by someone else, left it alone and only commented. |
 | `refused:bad_outcome`, `bad_issue`, `bad_project_id`, `bad_repo`, `bad_run`, `bad_summary` | `complete` was given an invalid argument and wrote nothing. |
 | `refused:project_missing`, `project_ambiguous`, `status_option_missing` | The Project, or its `In review` option, could not be found exactly once; nothing was changed. |
 | `failed:*` | A GitHub call of `complete` failed; run it again. |
 
-Loop skip reasons (`SKIP_REASONS` in `dispatch.py`) include `config_invalid`, `not_enabled`, `worktree_invalid`, `origin_mismatch`, `label_missing`, `approved_field_missing` and the Project reasons; each repository that is skipped is printed with its word.
+Loop skip reasons (`SKIP_REASONS` in `dispatch.py`) include `foreign_owner`, `config_unreadable`, `config_invalid`, `not_enabled`, `worktree_invalid`, `origin_mismatch`, `label_missing`, `approved_field_missing` and the Project reasons; each repository that is skipped is printed with its word.
 
 ### 19.8 Guard refusals and version 2
 
diff --git a/docs/user-guide/cli-groups.md b/docs/user-guide/cli-groups.md
index df961dc11..a1951fd63 100644
--- a/docs/user-guide/cli-groups.md
+++ b/docs/user-guide/cli-groups.md
@@ -71,7 +71,7 @@ Polls GitHub for approved issues and starts one Orca claim session for each. Run
 
 | Subcommand | What it does |
 |------------|--------------|
-| `check-config` | Validates the configuration, the worktree and the approvers list (a local file, or with `approvers_source` the list file read once from the IronClaude repo on GitHub); writes nothing. `--roles` (new since 6.1.0) also reads the repository roster from GitHub and reports who gains or loses authority. |
+| `check-config` | Validates the configuration, the worktree and any approvers list (a local file; or, with `approver_roles` off, the retired `approvers_source` list read once from the IronClaude repo on GitHub); writes nothing. With `approver_roles` on a config needs no list: one with no list prints `approvers: maintain and admin role holders only`, and a retired `approvers_source` still named there is ignored with a note. `--roles` (new since 6.1.0) also reads the repository roster from GitHub and reports who gains or loses authority. |
 | `init-state` | Creates the state directory, store and lock; refuses if a store exists. |
 | `once` | Runs one poll cycle and exits with its code. `--dry-run` reads and decides but writes no store and never calls Orca. |
 | `status` | Reports health, counts, stale entries and retry commands (read-only). It also prints the newest discovery count (`last discovery:`, with a warning at 80 or more issues) and the skip decisions in the audit tail per reason (`skips in audit tail:`), each with an evidence word (`complete`, `limited`, `partial`, `missing` or `error`). `--json` prints JSON and adds `last_discovery` and `skip_counts`. |
@@ -79,6 +79,8 @@ Polls GitHub for approved issues and starts one Orca claim session for each. Run
 | `slo` (new since 6.1.0) | Reports the four service-level numbers over every audit file (read-only). `--json` prints JSON. Exit `0` whenever the report could be computed (it is a report, not an alert), `2` for an invalid configuration, `6` for an unreadable or missing store. |
 | `run-all` (new since 6.1.0) | Runs one sweep over every Orca repository: one `once` child per enabled repository. `--dry-run` lists the repositories and the decision for each, takes no lock and writes or starts nothing. Other options: `--config-dir PATH` (holds `issue-watch-defaults.json` and `issue-watch.d/`; default `~/.config/superclaude`), `--state-dir PATH` (loop lock, rotation file and account rate wait; default `~/.local/state/superclaude`), `--worktrees-dir PATH` (holds `<repo>/Coordinator` for each repository; the default is the fixed path `/home/coder/workspaces/worktrees`, so pass your own on any other host), `--orca TEXT` and `--superclaude TEXT` (absolute paths, for a timer that has no `PATH`). |
 
+**Which projects are served, and what stops them.** Only repositories of `IronbellyOrg` and `IronbellyGroup` are served. A configuration that `run-all` generates has no approvers list: `approver_roles` is `"on"`, and the people with the maintain or admin role approve. The only `approvers_source` still accepted is the retired list in the IronClaude repository; any other is `config_invalid`. Before `run-all` switches a new project on, its first run has an `approvers` step that fails when nobody can be shown to be able to approve. `check-config` warns `approver_is_launch_account (role)` when, on a configuration with no list, the account in `owner_account_id` can approve through its own role. On a configuration with no list, a cycle that cannot read the role list looks for no issue and ends with exit 3 (`approvers_unreadable`), or exit 5 for a rate limit. A sweep that skips a refused configuration ends `sweep: unhealthy (a config was refused)`, exit 1.
+
 A first run looks like this (all from the command's own examples):
 
 ```bash

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/docs/designs/issue-watcher.md b/docs/designs/issue-watcher.md
index ccdaee68d..06a9c2131 100644
--- a/docs/designs/issue-watcher.md
+++ b/docs/designs/issue-watcher.md
@@ -1024,7 +1024,7 @@ The ship gate is the constant `GOVERNED_LEVELS_ALLOWED` in `launch.py`, one bool
 | `warning: approver_is_launch_account (static_list_ignored)` | The same, with `approvers_source` (issue 900): the list is shared by every host, so the watcher drops the launch account from it and that account does not approve by the list; printed with the same lines; a warning only. Neither form is printed when the launch account is in `approval_excluded_ids`. |
 | `warning: approver_is_launch_account (role)` | A config with no list (issue 1715): the account named by `owner_account_id` can approve through its own role. |
 | `launch_account: unknown`, `warning: owner_account_id_unset` | `owner_account_id` is not set, so the check cannot name the launch account (the second line only when `approver_roles` is on). |
-| `approver_roles_read: readable (<n> holders)`, `approver_roles_read: token cannot list`, `approver_roles_read: unreadable (<kind>)` | The result of the role read of `check-config --roles` (or of `check-config` with `approver_roles` on). The transition lines `approvers_file_ids_without_role`, `approver_gains_authority` and `approver_loses_authority` follow a readable read; `transition: incomplete (<kind>)` follows any other. |
+| `approver_roles_read: readable (<n> holders)`, `approver_roles_read: token cannot list`, `approver_roles_read: unreadable (<kind>)` | The result of the role read of `check-config --roles` (or of `check-config` with `approver_roles` on). The transition lines `approver_gains_authority` and `approver_loses_authority` follow a readable read, and `transition: incomplete (<kind>)` follows any other. A config with a list also prints `approvers_file_ids_without_role` (a count, or `unknown (<kind>)`) before them; a config with no list never prints that line. |
 | `warning: no_approver_evidence`, `warning: approver_roles_on_unreadable` | Under the config's own roles setting none of the listed ids and role holders can be shown to be able to approve; the key is on and the roster was not readable. |
 | `approver_roles_unreadable` (audit warning) | One line per cycle when the key is on and the role read failed, with `role_read_kind` and, for a rate limit, `wait_s`. Role-only approvals are refused; with a list the cycle goes on, and a config with no list stops (exit 3, or 5 for a rate limit). `status` shows the latest (`approver_roles_warning`). |
 | `status_moved_by_person` | `complete` found the Status already moved by someone else, left it alone and only commented. |
diff --git a/docs/user-guide/cli-groups.md b/docs/user-guide/cli-groups.md
index d322864aa..a1951fd63 100644
--- a/docs/user-guide/cli-groups.md
+++ b/docs/user-guide/cli-groups.md
@@ -71,7 +71,7 @@ Polls GitHub for approved issues and starts one Orca claim session for each. Run
 
 | Subcommand | What it does |
 |------------|--------------|
-| `check-config` | Validates the configuration, the worktree and any approvers list (a local file; or, with `approver_roles` off, the retired `approvers_source` list read once from the IronClaude repo on GitHub); writes nothing. With `approver_roles` on a config needs no list, so it prints `approvers: maintain and admin role holders only`, and a retired `approvers_source` still named there is ignored with a note. `--roles` (new since 6.1.0) also reads the repository roster from GitHub and reports who gains or loses authority. |
+| `check-config` | Validates the configuration, the worktree and any approvers list (a local file; or, with `approver_roles` off, the retired `approvers_source` list read once from the IronClaude repo on GitHub); writes nothing. With `approver_roles` on a config needs no list: one with no list prints `approvers: maintain and admin role holders only`, and a retired `approvers_source` still named there is ignored with a note. `--roles` (new since 6.1.0) also reads the repository roster from GitHub and reports who gains or loses authority. |
 | `init-state` | Creates the state directory, store and lock; refuses if a store exists. |
 | `once` | Runs one poll cycle and exits with its code. `--dry-run` reads and decides but writes no store and never calls Orca. |
 | `status` | Reports health, counts, stale entries and retry commands (read-only). It also prints the newest discovery count (`last discovery:`, with a warning at 80 or more issues) and the skip decisions in the audit tail per reason (`skips in audit tail:`), each with an evidence word (`complete`, `limited`, `partial`, `missing` or `error`). `--json` prints JSON and adds `last_discovery` and `skip_counts`. |
@@ -79,6 +79,8 @@ Polls GitHub for approved issues and starts one Orca claim session for each. Run
 | `slo` (new since 6.1.0) | Reports the four service-level numbers over every audit file (read-only). `--json` prints JSON. Exit `0` whenever the report could be computed (it is a report, not an alert), `2` for an invalid configuration, `6` for an unreadable or missing store. |
 | `run-all` (new since 6.1.0) | Runs one sweep over every Orca repository: one `once` child per enabled repository. `--dry-run` lists the repositories and the decision for each, takes no lock and writes or starts nothing. Other options: `--config-dir PATH` (holds `issue-watch-defaults.json` and `issue-watch.d/`; default `~/.config/superclaude`), `--state-dir PATH` (loop lock, rotation file and account rate wait; default `~/.local/state/superclaude`), `--worktrees-dir PATH` (holds `<repo>/Coordinator` for each repository; the default is the fixed path `/home/coder/workspaces/worktrees`, so pass your own on any other host), `--orca TEXT` and `--superclaude TEXT` (absolute paths, for a timer that has no `PATH`). |
 
+**Which projects are served, and what stops them.** Only repositories of `IronbellyOrg` and `IronbellyGroup` are served. A configuration that `run-all` generates has no approvers list: `approver_roles` is `"on"`, and the people with the maintain or admin role approve. The only `approvers_source` still accepted is the retired list in the IronClaude repository; any other is `config_invalid`. Before `run-all` switches a new project on, its first run has an `approvers` step that fails when nobody can be shown to be able to approve. `check-config` warns `approver_is_launch_account (role)` when, on a configuration with no list, the account in `owner_account_id` can approve through its own role. On a configuration with no list, a cycle that cannot read the role list looks for no issue and ends with exit 3 (`approvers_unreadable`), or exit 5 for a rate limit. A sweep that skips a refused configuration ends `sweep: unhealthy (a config was refused)`, exit 1.
+
 A first run looks like this (all from the command's own examples):
 
 ```bash

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=T9.AC1 at=docs/user-guide/cli-groups.md:74 anchor="Both documents describe roles-only configs as the generated shape" chk=ynnn family=guide-coverage fix=add short statements of the missing items to the command guide's issue-watch section first=A1 origin=new: The command guide does not describe the generated shape, the refused sources, the two organizations, the stop on an unreadable role list, the approvers first-run step, the launch-account warning or the unhealthy sweep.
F1.2 sev=blocking trigger=B2 ac=T9.AC1 at=docs/designs/issue-watcher.md:1027 anchor=src/superclaude/cli/issue_watch/cycle.py:794 chk=nynn family=roles-only-output fix=say that a config with no list prints no approvers_file_ids_without_role line first=A1 origin=late: The warning table says that line follows a readable role read; a config with no list never prints it.
F1.3 sev=blocking trigger=B2 ac=T9.AC1 at=docs/user-guide/cli-groups.md:74 anchor=src/superclaude/cli/issue_watch/cycle.py:724 chk=nynn family=roles-only-output fix=say that a config with no list prints the role-holders-only line first=A1 origin=new: A config with roles on that still has a local file prints approvers_file static_ids instead.

Saved-probe re-check hit locations (may be empty): 
74:| `check-config` | Validates the configuration, the worktree and any approvers list (a local file; or, with `approver
82:**Which projects are served, and what stops them.** Only repositories of `IronbellyOrg` and `IronbellyGroup` are serv


Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F2.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
