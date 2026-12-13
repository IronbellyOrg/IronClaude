560c0283c986b833ae2f9afe9369cbf0e6f3f676
Review one task for spec compliance.

Task brief: ## Task 4: Update the design docs that describe the opt-in

Depends on: Task 1

Edit the following, all under `docs/designs/`, to say the launch account approves through its role when it holds maintain or admin (the role rule `approver_roles` must be on), that `approval_launch_account_allowed: false` opts out, and that the `role_opt_in` warning no longer exists.
- `docs/designs/issue-watcher-setup.md`: the config key table row (about line 130, default becomes `true`, description says `false` opts out); rule 3 of section 3.1 (about line 171); the check-config line list (about line 201: remove the `role_opt_in` sentence, keep `static_list` and `static_list_ignored`); the sentence about the launch account in the `approvers_source` bullet (about line 255, "can still approve by role when the config sets ... `true`"); the risk table row (about line 1021, which names `(role_opt_in)` and says the launch account does not approve through its role unless opted in).
- `docs/designs/issue-watcher.md`: the config key table row (about line 147), the verdict description (about line 162, "refused unless `approval_launch_account_allowed` is true"), the approver sentence (about line 997), and the warning table row `role_opt_in` (about line 1016, delete the row).
- `docs/designs/issue-watcher-zero-setup-coder-handoff.md`: the launch-level guard paragraph (about line 62: it says the launch account does not approve through its role and mentions `role_opt_in`).
- Leave `docs/designs/issue-pipeline-fu1.md` (about line 49, about hand-listing the host id in the approvers file) and `docs/testing/` unchanged: they do not describe the role default.

Acceptance criteria:
T4.AC1: `grep -rn role_opt_in docs/designs src tests` prints nothing, except where a doc says in one sentence that the warning was removed (none is required).
T4.AC2: Each edited place states the new default and the `false` opt-out; none still says the launch account is refused through its role "unless" the key is `true`.
T4.AC3: The doc rows state that the excluded-ids rule and the approval-after-trigger rule are unchanged, in rule 3 of section 3.1 of `docs/designs/issue-watcher-setup.md`.
Global constraints: ## Constraints

- The owner decided this in chat on 2026-12-12 and 2026-12-13; there is no GitHub issue. Do not reopen the decisions in the source.
- Stay in scope: no other approver rule, no change to the approvers list file, no edit of any config under ~/.config/superclaude, no other project's config.
- Run every Python command through `uv run`; never use bare python or pip. Never stage or commit anything under `.claude/`. `.dev/tasks/` is always staged (`git add .dev/tasks`); `.dev/issues/` is never staged.
- Line numbers in this plan come from the checkout on 2026-12-13 and may have moved; re-read each file before editing.
- No primitive under src/superclaude/{skills,agents,commands,hooks,templates} changes in this plan, so `make sync-dev` is not needed.
Start sha: 560c0283c986b833ae2f9afe9369cbf0e6f3f676
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher-setup.md b/docs/designs/issue-watcher-setup.md
index 209a76697..0f065927f 100644
--- a/docs/designs/issue-watcher-setup.md
+++ b/docs/designs/issue-watcher-setup.md
@@ -127,7 +127,7 @@ Replace every placeholder value. The fields:
 | `approvers_source` | one of the two | none | An object with exactly the keys `repo` (`owner/name`), `branch` (a plain branch name, not starting with `refs/` or a dash, no `..`, `*`, `~` or space) and `path` (a relative file path that starts with `.github/issue-watch-approvers/` and ends with `.txt`): the approvers list is read from that file on that branch of that repository, once per cycle (source mode, section 3.7). The generated configs of section 17 use `{"repo": "IronbellyOrg/IronClaude", "branch": "integration", "path": ".github/issue-watch-approvers/<name>.txt"}` |
 | `approval_excluded_ids` | no | empty | A list of account ids whose approval never counts. It wins over every other source (section 3.1) |
 | `approver_roles` | no | `"off"` | The string `"off"` or `"on"` (not a JSON boolean). `"on"` makes everyone who holds the maintain or admin role on the repository an approver (section 3.1) and allows an approvers file with no ids. Set it to `"on"` only by the procedure of section 3.4 |
-| `approval_launch_account_allowed` | no | `false` | A JSON boolean. `true` lets the launch account approve through its role (section 3.1) |
+| `approval_launch_account_allowed` | no | `true` | A JSON boolean. By default the launch account approves through its role when it holds maintain or admin (section 3.1); `false` opts out |
 | `state_dir` | no | `${XDG_STATE_HOME:-$HOME/.local/state}/superclaude/issue-watch/` | An absolute path, not on a network filesystem (nfs, nfs4, cifs, smb3, sshfs, fuse.sshfs, 9p); the check is skipped if the mount table cannot be read |
 
 Rules that are easy to miss:
@@ -168,8 +168,8 @@ One function decides, in this order, for the account that set the `Approved` fie
 
 1. An id in `approval_excluded_ids` never approves. Exclusions win over every other source, including the approvers file and the role.
 2. An id in the approvers file approves. This holds for the launch account too, when you hand-list it.
-3. The launch account (the account the watcher is logged in as, and `owner_account_id` when set) does not approve through its role, unless the config sets `approval_launch_account_allowed` to `true`.
-4. When `approver_roles` is `"on"`, every account that holds the maintain or admin role on the repository approves, without being listed. When the roster could not be read, nobody approves through a role (section 3.2).
+3. The launch account (the account the watcher is logged in as, and `owner_account_id` when set) approves through its role when it holds maintain or admin, like any other role holder (rule 4), unless the config sets `approval_launch_account_allowed` to `false`; with `false` it does not approve through its role. Rules 1 and 2 are unchanged: an id in `approval_excluded_ids` never approves, and an approval still has to come after the trigger label.
+4. When `approver_roles` is `"on"`, every account that holds the maintain or admin role on the repository approves, without being listed. When the roster could not be read, nobody approves through a role (section 3.2). With `approver_roles` off, nobody approves through a role, the launch account included.
 5. Everyone else does not approve.
 
 Role holders always approve when `approver_roles` is `"on"`; the approvers file is an additional static list beside them. With `approver_roles` absent or `"off"` the answers are the same as before this rule, with one change: the Implement re-arm check now honours `approval_excluded_ids`, as the approval check always did. The generated configs of section 17 write `"approver_roles": "on"`; a config you wrote by hand stays `"off"` until you activate it (section 3.4).
@@ -198,7 +198,7 @@ After `configuration is valid`, `state_dir` and, in file mode, `approvers_file m
 
 - `approvers_file static_ids: <n>` (source mode: `approvers_source static_ids: <n>`) and `approver_roles: off` or `approver_roles: on`.
 - `launch_account: unknown` when `owner_account_id` is not set.
-- `warning: approver_is_launch_account (static_list)`: the approvers file lists the launch account. `warning: approver_is_launch_account (static_list_ignored)`: the same, but with `approvers_source`: the launch account is dropped from the list and does not approve by it. `warning: approver_is_launch_account (role_opt_in)`: `approval_launch_account_allowed` is `true`. Neither is printed when the launch account is in `approval_excluded_ids`. A warning only.
+- `warning: approver_is_launch_account (static_list)`: the approvers file lists the launch account. `warning: approver_is_launch_account (static_list_ignored)`: the same, but with `approvers_source`: the launch account is dropped from the list and does not approve by it. Neither is printed when the launch account is in `approval_excluded_ids`. A warning only.
 - `warning: owner_account_id_unset`: `approver_roles` is `on` and `owner_account_id` is not set, so the check cannot name the launch account from the configuration.
 - With a role read: `approver_roles_read: readable (<n> holders)`, or `approver_roles_read: token cannot list`, or `approver_roles_read: unreadable (<kind>)`.
 - When readable: `approvers_file_ids_without_role: <n>` with one `approvers_file_id_without_role: <id>` line for each such id (people on the file who hold no role: the residue to prune), then `approver_gains_authority_count: <n>` with one `approver_gains_authority: <id>` line each, and `approver_loses_authority_count: <n>` with one `approver_loses_authority: <id>` line each. These are the ids whose answer changes when the rule goes from `off` to `on`.
@@ -252,7 +252,7 @@ With `approvers_source` the static list is the file `.github/issue-watch-approve
 - **Fail closed.** When the read fails (reason `approvers_unreadable`, exit 3, nothing is launched) or the text is bad (`approvers_invalid`, exit 2), the cycle approves nobody and stops, unless the saved copy below can stand in.
 - **The saved copy.** After each good read the watcher saves the list text, its commit id, the fetch time and the source it came from (repo, branch and path) in `approvers-cache.json` in the state directory (mode 600, replaced atomically). When the read or the text fails, that copy is used if it names the configured source (a copy read from another repo, branch or path is never used, so repointing `approvers_source` cannot revive the old list), it passes the same file checks (a regular file, owned by the watcher's user, not writable by group or other), its text passes the same text rules again, and it is at most 3600 seconds old by the fetch time stored in it (never by the file's modification time; a time in the future is refused). A cycle that uses the copy writes one `warning` line `approvers_stale` with `approvers_commit` and `approvers_age_s` and goes on; `check-config` prints `approvers_origin: stale (<age>s)`. The limit of 3600 seconds is the owner's decision of 2026-12-04. **Limit of this protection:** the copy is a local file that the same user can edit, and the fetch time is stored inside it, so the limit bounds only how old an untampered copy may be; it does not stop a same-user edit of the copy. Hardening that is not part of issue 900.
 - **Roles stay.** Maintain and admin holders still approve through the role read of section 3.2 when `approver_roles` is `"on"`; the list is the additional static input.
-- **The launch account is dropped from the list.** The list file is shared by every host, so it cannot leave out each host's own login. In source mode the watcher removes the launch accounts (the `owner_account_id` of the config and the account `gh` is signed in as) from the list ids before it decides who may approve, so a host that is listed as an approver does not approve its own launches; `check-config` and the first-run report print `warning: approver_is_launch_account (static_list_ignored)` when it happens. That account can still approve by role when the config sets `approval_launch_account_allowed` to `true`. With a local `approvers_file` the rule of section 3 is unchanged: a hand-listed launch account approves, with a warning.
+- **The launch account is dropped from the list.** The list file is shared by every host, so it cannot leave out each host's own login. In source mode the watcher removes the launch accounts (the `owner_account_id` of the config and the account `gh` is signed in as) from the list ids before it decides who may approve, so a host that is listed as an approver does not approve its own launches; `check-config` and the first-run report print `warning: approver_is_launch_account (static_list_ignored)` when it happens. That account still approves by role when it holds maintain or admin, unless the config sets `approval_launch_account_allowed` to `false`. With a local `approvers_file` the rule of section 3 is unchanged: a hand-listed launch account approves, with a warning.
 - **Who can change the list.** `.github/CODEOWNERS` makes `@ironbelly` the code owner of `.github/issue-watch-approvers/` and of `CODEOWNERS` itself, and the two branch rulesets of `docs/developer-guide/branch-protection.md` require one approving review and code-owner review. Read that page for what the live test of 2026-12-04 did and did not show: an admin can merge a list change with no review at all (`--admin`), and the requirement is not limited to the list path (every pull request needs one review). The config file that names the source stays a local file.
 
 ### 3.8 Move a project to approvers_source (migration runbook)
@@ -1018,7 +1018,7 @@ The design accepts R10 to R18. R19 (this runbook) is accepted by the owner for n
 | R16 | Clock jumps distort the lease, the backoff, the day cap and the ordering, but never the launch count | Accepted; the 300-second tolerance for claim markers and the `clock_skew` warning make a skew visible |
 | R17 | Any commenter can stall an approved issue until it is approved again | Set the `Approved` field again (section 13) |
 | R18 | The integer-only prompt keeps issue text out of the prompt but not out of the session, because the claim reads title, body and comments | The deployment gate, the permission mode recorded per session kind in the live-test record (section 14.1.2; a verdict of `default` still runs allow-listed tools without a prompt), and the rule "unchanged since approval"; accepted |
-| R19 (this runbook) | An approval is trusted by login only: while the owner and the AI helpers share one login (#722) the watcher cannot tell a person's approval from an agent's, whatever the number of approvers (#753) | The `Approved` field is set by hand (section 13), the `warning: approver_is_launch_account (static_list)` or `(role_opt_in)` line of `check-config` (the launch account does not approve through its role unless it is hand-listed or `approval_launch_account_allowed` is `true`), and the verdict of section 14.1.2; accepted by the owner for now (2026-12-03) |
+| R19 (this runbook) | An approval is trusted by login only: while the owner and the AI helpers share one login (#722) the watcher cannot tell a person's approval from an agent's, whatever the number of approvers (#753) | The `Approved` field is set by hand (section 13), the `warning: approver_is_launch_account (static_list)` line of `check-config` (the launch account approves through its role by default; `approval_launch_account_allowed: false` stops that, and a hand-listed launch account is flagged by this warning), and the verdict of section 14.1.2; accepted by the owner for now (2026-12-03) |
 
 ### 15.2 When to revisit the design
 
diff --git a/docs/designs/issue-watcher-zero-setup-coder-handoff.md b/docs/designs/issue-watcher-zero-setup-coder-handoff.md
index 8ee222c50..103433b89 100644
--- a/docs/designs/issue-watcher-zero-setup-coder-handoff.md
+++ b/docs/designs/issue-watcher-zero-setup-coder-handoff.md
@@ -59,7 +59,7 @@ The approval is the organization issue field `Approved` (single select, option `
 
 ## 7. Credentials
 
-The launch-level guard is text-only. The launch account does not approve through its maintain or admin role: it approves only when it is hand-listed on a local approvers file (with `approvers_source` the watcher drops the launch account from the repository list, so the list never lets it approve) or the config sets `approval_launch_account_allowed` to `true`. Where it does approve, launched agents and workers should hold a token with no issues or projects write, or the watcher should run under a dedicated launch login. Until then the first-run report and `check-config` print `warning: approver_is_launch_account (static_list)` when a local approvers file holds the launch account (`static_list_ignored` when the repository list holds it, which the watcher then drops) and `warning: approver_is_launch_account (role_opt_in)` when `approval_launch_account_allowed` is `true`. The generator no longer reads the repository's maintainers: the config it writes holds `"approver_roles": "on"`, and the watcher reads the maintain and admin role holders itself in every cycle, so the watcher's token must be allowed to list the repository's collaborators (the read-only check of 2026-12-03 confirmed this once, for one host's `gh` credential only; `docs/designs/issue-watcher-setup.md` section 3.6).
+The launch-level guard is text-only. The launch account approves through its maintain or admin role by default, like any role holder (the config sets `approval_launch_account_allowed` to `false` to opt out); it also approves when it is hand-listed on a local approvers file (with `approvers_source` the watcher drops the launch account from the repository list, so the list never lets it approve). Where it does approve, launched agents and workers should hold a token with no issues or projects write, or the watcher should run under a dedicated launch login. Until then the first-run report and `check-config` print `warning: approver_is_launch_account (static_list)` when a local approvers file holds the launch account (`static_list_ignored` when the repository list holds it, which the watcher then drops). The generator no longer reads the repository's maintainers: the config it writes holds `"approver_roles": "on"`, and the watcher reads the maintain and admin role holders itself in every cycle, so the watcher's token must be allowed to list the repository's collaborators (the read-only check of 2026-12-03 confirmed this once, for one host's `gh` credential only; `docs/designs/issue-watcher-setup.md` section 3.6).
 
 ## 8. Hosts must install guard version 2
 
diff --git a/docs/designs/issue-watcher.md b/docs/designs/issue-watcher.md
index d16de2891..bd4f311f2 100644
--- a/docs/designs/issue-watcher.md
+++ b/docs/designs/issue-watcher.md
@@ -144,7 +144,7 @@ JSON, because Python 3.10 has no `tomllib` (`pyproject.toml:16` `requires-python
 | `approvers_source` | object | one of the two | none | `{repo, branch, path}`: the list is read once per cycle from `path` (under `.github/issue-watch-approvers/`, ending `.txt`) on the branch `branch` of `repo` (issue 900; `setup` section 3.7). The text rules below apply to the text read; the file checks (owner, mode, symlink) apply only to the saved copy `approvers-cache.json` |
 | `approval_excluded_ids` | list of int | no | empty | Account ids whose approval never counts; wins over every other source |
 | `approver_roles` | string | no | `"off"` | `"off"` or `"on"`. `"on"`: holders of the maintain or admin role approve, and the approvers file may hold no ids |
-| `approval_launch_account_allowed` | bool | no | `false` | `true` lets the launch account approve through its role |
+| `approval_launch_account_allowed` | bool | no | `true` | By default the launch account approves through its role like any role holder; `false` opts out |
 | `state_dir` | string | no | `${XDG_STATE_HOME:-$HOME/.local/state}/superclaude/issue-watch/` | Absolute after expansion; not on a deny-listed filesystem (`state_dir_unwritable` is exit 6 only when writing fails; a network FS is exit 2 `config_invalid`) |
 
 Unknown keys are rejected (exit 2), so a typo such as `enable` cannot silently leave the poller on its default. Timeouts, caps and the lease are module constants, not config (section 14): the spec makes them [PROPOSAL] values for the owner to confirm after the shadow run, not operator knobs.
@@ -159,7 +159,7 @@ Unknown keys are rejected (exit 2), so a typo such as `enable` cannot silently l
 | Content | One ID per line matching `^[1-9][0-9]{0,19}$`; lines that are blank or start with `#` are ignored; any other line makes the file invalid |
 | Non-empty | At least one ID after filtering, unless `approver_roles` is `"on"`, when a file with no ID is valid (`validate_approvers(path, allow_empty=...)`; the validator refuses an empty file only when the key is off); duplicates collapse into a `frozenset[int]` |
 
-**Approver rule (issue 753).** The approvers file is no longer the only list of who can approve. `predicates.verdict(snapshot, actor_id)` is the one membership function, used by `approval_of`, `implement_mover_check`, the `stage-status` plan-approval route and `claim-status`. In order: an id that is not a positive integer is `invalid_actor`; an id in `approval_excluded_ids` is refused (`excluded`; exclusions win over every other source); an id in the approvers file is allowed (source `static`); the launch account is refused (`launch_account`) unless `approval_launch_account_allowed` is true; with `approver_roles` `"on"` an id in the snapshot's role holders is allowed (source `role`), and a snapshot that could not be read refuses with `roles_unreadable` (fail closed); every other id is `not_member`. The snapshot (`ApproverSnapshot`, built by `github.approver_snapshot`) is read once per watcher cycle and once per verb run and held in memory only. It is two `gh api` list calls of `repos/<owner>/<name>/collaborators`, one for each of `permission=maintain` and `permission=admin` (`-F affiliation=all -F per_page=100`, paged; `argv_role_holders`), so the staleness bound is one cron period plus the 240 s cycle deadline and the cost is 2 extra calls per cycle, at most 10. The operator view of this rule is `docs/designs/issue-watcher-setup.md` section 3.
+**Approver rule (issue 753).** The approvers file is no longer the only list of who can approve. `predicates.verdict(snapshot, actor_id)` is the one membership function, used by `approval_of`, `implement_mover_check`, the `stage-status` plan-approval route and `claim-status`. In order: an id that is not a positive integer is `invalid_actor`; an id in `approval_excluded_ids` is refused (`excluded`; exclusions win over every other source); an id in the approvers file is allowed (source `static`); the launch account is refused (`launch_account`) only when `approval_launch_account_allowed` is false (the default is true, so it otherwise follows the role rule below; with `approver_roles` off it is `not_member`); with `approver_roles` `"on"` an id in the snapshot's role holders is allowed (source `role`), and a snapshot that could not be read refuses with `roles_unreadable` (fail closed); every other id is `not_member`. The snapshot (`ApproverSnapshot`, built by `github.approver_snapshot`) is read once per watcher cycle and once per verb run and held in memory only. It is two `gh api` list calls of `repos/<owner>/<name>/collaborators`, one for each of `permission=maintain` and `permission=admin` (`-F affiliation=all -F per_page=100`, paged; `argv_role_holders`), so the staleness bound is one cron period plus the 240 s cycle deadline and the cost is 2 extra calls per cycle, at most 10. The operator view of this rule is `docs/designs/issue-watcher-setup.md` section 3.
 
 `check-config` prints the file's mtime (UTC ISO 8601; in source mode `approvers_source`, `approvers_commit` and `approvers_origin` instead, setup runbook section 3.3), then the lines of `cycle.roster_report`: the entry count (`approvers_file static_ids: <n>`, in source mode `approvers_source static_ids: <n>`), `approver_roles: off|on`, the launch-account line and, with `--roles` or when the key is on, the role read and the transition report (setup runbook section 3.3). It prints no ID from the file except in the lines `approvers_file_id_without_role`, `approver_gains_authority` and `approver_loses_authority`.
 
@@ -994,7 +994,7 @@ Only two modules may write to GitHub: `issue_pipeline/complete.py` (the completi
 
 ### 19.4 The `Approved` issue field is the approval (R35)
 
-The approval is the organization issue field `Approved` set to `Yes`, not a label. The watcher reads the issue's field-change events, turns each into a label-style event with the pseudo label `issue-field:Approved`, and runs the existing approval logic on it. Only a person who passes the approver rule of section 4.2 counts: someone on the approvers list (a local file, or the file read from the repo in source mode) or, with `approver_roles` `"on"`, someone who holds the maintain or admin role, and never an id in `approval_excluded_ids`. The launch account does not count through its role unless it is hand-listed in the approvers file or `approval_launch_account_allowed` is true. The event id is the event time in whole epoch seconds, so two approval events on one issue within one second share an id. The old label `issue-watch:approved` is no longer read.
+The approval is the organization issue field `Approved` set to `Yes`, not a label. The watcher reads the issue's field-change events, turns each into a label-style event with the pseudo label `issue-field:Approved`, and runs the existing approval logic on it. Only a person who passes the approver rule of section 4.2 counts: someone on the approvers list (a local file, or the file read from the repo in source mode) or, with `approver_roles` `"on"`, someone who holds the maintain or admin role, and never an id in `approval_excluded_ids`. The launch account counts through its role like any role holder, unless the config sets `approval_launch_account_allowed` to false. The event id is the event time in whole epoch seconds, so two approval events on one issue within one second share an id. The old label `issue-watch:approved` is no longer read.
 
 ### 19.5 Approval-void rule and the Task 4 observation
 
@@ -1012,8 +1012,7 @@ The ship gate is the constant `GOVERNED_LEVELS_ALLOWED` in `launch.py`, one bool
 |---|---|
 | `level_gated` | The issue's Pipeline asks for a level above None while the ship gate is closed (`GOVERNED_LEVELS_ALLOWED` set back to `False`; it is `True` as committed, so this word does not occur now); nothing launched. |
 | `warning: approver_is_launch_account (static_list)` | The approvers file lists the account the watcher launches with, so that account could approve its own issue; printed by `check-config` and in `first-run.txt`; a warning only. |
-| `warning: approver_is_launch_account (static_list_ignored)` | The same, with `approvers_source` (issue 900): the list is shared by every host, so the watcher drops the launch account from it and that account does not approve by the list; printed with the same lines; a warning only. |
-| `warning: approver_is_launch_account (role_opt_in)` | `approval_launch_account_allowed` is true, so the launch account approves through its role; printed with the same lines; a warning only. Neither form is printed when the launch account is in `approval_excluded_ids`. |
+| `warning: approver_is_launch_account (static_list_ignored)` | The same, with `approvers_source` (issue 900): the list is shared by every host, so the watcher drops the launch account from it and that account does not approve by the list; printed with the same lines; a warning only. Neither form is printed when the launch account is in `approval_excluded_ids`. |
 | `launch_account: unknown`, `warning: owner_account_id_unset` | `owner_account_id` is not set, so the check cannot name the launch account (the second line only when `approver_roles` is on). |
 | `approver_roles_read: readable (<n> holders)`, `approver_roles_read: token cannot list`, `approver_roles_read: unreadable (<kind>)` | The result of the role read of `check-config --roles` (or of `check-config` with `approver_roles` on). The transition lines `approvers_file_ids_without_role`, `approver_gains_authority` and `approver_loses_authority` follow a readable read; `transition: incomplete (<kind>)` follows any other. |
 | `warning: no_approver_evidence`, `warning: approver_roles_on_unreadable` | Nobody can be shown to be able to approve (no ids on the file, and the roster gives nobody or could not be read); the key is on and the roster was not readable. |
diff --git a/tests/issue_watch/test_cli.py b/tests/issue_watch/test_cli.py
index 587dcbf24..21bb1f033 100644
--- a/tests/issue_watch/test_cli.py
+++ b/tests/issue_watch/test_cli.py
@@ -594,7 +594,7 @@ def test_check_config_plain_403_on_the_list_is_token_cannot_list__t_cfgcmd(
     assert "approver_roles_read: token cannot list" in result.output.splitlines()
 
 
-def test_check_config_prints_no_role_opt_in_warning__t_cfgcmd(
+def test_check_config_prints_no_launch_account_opt_in_warning__t_cfgcmd(
     tmp_path, config, config_file
 ):
     """The launch account approves through its role by default, so that is not a warning."""
@@ -603,7 +603,6 @@ def test_check_config_prints_no_role_opt_in_warning__t_cfgcmd(
         write_config(config_file, config, owner_account_id=1001, **extra)
         result = _check(tmp_path, config_file)
         assert result.exit_code == 0, result.output
-        assert "role_opt_in" not in result.output
         assert "approver_is_launch_account" not in result.output
 
 
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
