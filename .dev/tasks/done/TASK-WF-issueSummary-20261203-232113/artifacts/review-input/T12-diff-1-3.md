diff --git a/docs/designs/issue-watcher-setup.md b/docs/designs/issue-watcher-setup.md
index d296aeab7..eb054bd95 100644
--- a/docs/designs/issue-watcher-setup.md
+++ b/docs/designs/issue-watcher-setup.md
@@ -62,7 +62,7 @@ It lists five commands: `once`, `status`, `check-config`, `init-state` and `rese
 superclaude issue-watch check-config
 ```
 
-It writes nothing. Exit 0 means the configuration, the worktree directory and the approvers file are valid; it prints `configuration is valid`, the state directory, the approvers file's modification time and then the approver lines of section 3.3 (the number of ids in the file, the `approver_roles` setting and the launch-account line). `check-config --roles` also reads the repository's roster of people who hold the maintain or admin role (section 3.2). A failure is exit 2 and a one-line reason on stderr. The configuration file and the approvers file do not exist yet, so come back to this step at the end of section 3.
+It writes nothing. Exit 0 means the configuration, the worktree directory and the approvers file are valid; it prints `configuration is valid`, the state directory, the approvers file's modification time (in source mode the three source lines of section 3.3 instead) and then the approver lines of section 3.3 (the number of ids in the file, the `approver_roles` setting and the launch-account line). `check-config --roles` also reads the repository's roster of people who hold the maintain or admin role (section 3.2). A failure is exit 2 and a one-line reason on stderr. The configuration file and the approvers file do not exist yet, so come back to this step at the end of section 3.
 
 ## 2. The configuration file
 
@@ -94,7 +94,8 @@ Replace every placeholder value. The fields:
 | `project_id` | yes | none | `PVT_` followed by 1 to 64 letters, digits, `_` or `-` |
 | `owner_account_id` | no | absent | A whole number from 1 up to 10^20 minus 1. When present, a cycle whose logged-in account has another id exits 2 with `account_id_mismatch` |
 | `worktree` | yes | none | An absolute path to an existing directory |
-| `approvers_file` | yes | none | An absolute path to the file of section 3 |
+| `approvers_file` | one of the two | none | An absolute path to the local file of section 3 (file mode). Give exactly one of `approvers_file` and `approvers_source`; both, or neither, is `config_invalid` |
+| `approvers_source` | one of the two | none | An object with exactly the keys `repo` (`owner/name`), `branch` (a plain branch name, not starting with `refs/` or a dash, no `..`, `*`, `~` or space) and `path` (a relative file path that starts with `.github/issue-watch-approvers/` and ends with `.txt`): the approvers list is read from that file on that branch of that repository, once per cycle (source mode, section 3.7). The generated configs of section 17 use `{"repo": "IronbellyOrg/IronClaude", "branch": "integration", "path": ".github/issue-watch-approvers/<name>.txt"}` |
 | `approval_excluded_ids` | no | empty | A list of account ids whose approval never counts. It wins over every other source (section 3.1) |
 | `approver_roles` | no | `"off"` | The string `"off"` or `"on"` (not a JSON boolean). `"on"` makes everyone who holds the maintain or admin role on the repository an approver (section 3.1) and allows an approvers file with no ids. Set it to `"on"` only by the procedure of section 3.4 |
 | `approval_launch_account_allowed` | no | `false` | A JSON boolean. `true` lets the launch account approve through its role (section 3.1) |
@@ -103,13 +104,15 @@ Replace every placeholder value. The fields:
 Rules that are easy to miss:
 
 - Unknown keys are rejected, at the top level and inside `labels`, with exit 2 `config_invalid`. A typo such as `enable` fails loudly instead of leaving the default in place.
-- A `~` or `$HOME` inside a JSON value is not expanded. `worktree`, `approvers_file` and `state_dir` must be written out as absolute paths.
+- A `~` or `$HOME` inside a JSON value is not expanded. `worktree`, `approvers_file` (when used) and `state_dir` must be written out as absolute paths.
 - Labels must not contain a comma or a double quote, because the label is passed to the GitHub CLI's issue list filter, which splits on commas.
 - `project_id` is the node id of the GitHub Project, not the project number. Owner action to verify: `gh project view <number> --owner IronbellyOrg --format json` is expected to print it as a value starting with `PVT_` (this needs the `read:project` scope of section 1.1). The design does not verify that prefix for your Project (follow-up FU-3). `check-config` checks only the shape of the value, so a wrong id shows up first in the shadow run of section 7, not in `check-config`.
 
-## 3. The approvers file
+## 3. The approvers list (a local file, or a file in the IronClaude repo)
 
-Who may approve is decided by one rule (section 3.1), the same for the watcher's approval check, the Implement re-arm check, `stage-status` and `claim-status`. An approval (the issue field `Approved` set to `Yes`) counts only when it was set by a user account that passes that rule. The approvers file is one input of the rule: an additional, static list of GitHub accounts whose approval counts. It is no longer the only list.
+Who may approve is decided by one rule (section 3.1), the same for the watcher's approval check, the Implement re-arm check, `stage-status` and `claim-status`. An approval (the issue field `Approved` set to `Yes`) counts only when it was set by a user account that passes that rule. The static approvers list is one input of the rule: an additional list of GitHub accounts whose approval counts. It is no longer the only list.
+
+The list comes from one of two places. In **file mode** (`approvers_file`, this section) it is a local file that anyone running as the same user can edit. In **source mode** (`approvers_source`, section 3.7) it is a file in the IronClaude repository on a protected branch, read from GitHub each cycle. The text rules below hold for both. New setups use source mode; the generator of section 17 writes it.
 
 - One decimal account id per line, for example `1234567`. The id is the number, not the login. No spaces around it and no leading zero.
 - A line that starts with `#` in the first column is a comment. Blank lines are ignored. Any other line makes the whole file invalid.
@@ -162,9 +165,9 @@ A row counts as a role holder only when its `type` is `User` and its `role_name`
 
 ### 3.3 What `check-config` prints about approvers
 
-After `configuration is valid`, `state_dir` and `approvers_file mtime`, `check-config` prints these lines. The flag `--roles` reads the roster even when `approver_roles` is `"off"` (it makes one read with the rule forced on and changes nothing); with the key `"on"` the read is made without the flag.
+After `configuration is valid`, `state_dir` and, in file mode, `approvers_file mtime`, `check-config` prints these lines. In source mode it prints three lines in place of the mtime: `approvers_source: <repo>@<branch>:<path>`, `approvers_commit: <the 40-character commit id the list was read at>` and `approvers_origin: fresh` or `approvers_origin: stale (<age>s)` (the saved copy of section 3.7 stood in because the read or the text failed). A source-mode run always makes one GitHub read and saves nothing; its first count line is `approvers_source static_ids: <n>` (a file-mode config prints `approvers_file static_ids: <n>`). A refusal exits 2 for a list that breaks the text rules (`approvers_invalid`) and 3 when the list could not be read (`approvers_unreadable`). The flag `--roles` reads the roster even when `approver_roles` is `"off"` (it makes one read with the rule forced on and changes nothing); with the key `"on"` the read is made without the flag.
 
-- `approvers_file static_ids: <n>` and `approver_roles: off` or `approver_roles: on`.
+- `approvers_file static_ids: <n>` (source mode: `approvers_source static_ids: <n>`) and `approver_roles: off` or `approver_roles: on`.
 - `launch_account: unknown` when `owner_account_id` is not set.
 - `warning: approver_is_launch_account (static_list)`: the approvers file lists the launch account. `warning: approver_is_launch_account (role_opt_in)`: `approval_launch_account_allowed` is `true`. Neither is printed when the launch account is in `approval_excluded_ids`. A warning only.
 - `warning: owner_account_id_unset`: `approver_roles` is `on` and `owner_account_id` is not set, so the check cannot name the launch account from the configuration.
@@ -211,6 +214,83 @@ The rollout rests on facts about the GitHub list endpoint. Gate U-3 asks whether
 
 Every open gate fails closed in the code: an unexpected answer gives no approval through roles.
 
+### 3.7 Source mode: the list lives in the IronClaude repo (issue 900)
+
+With `approvers_source` the static list is the file `.github/issue-watch-approvers/<name>.txt` on the trusted branch (`integration`) of `IronbellyOrg/IronClaude`, one file per project (`IronClaude.txt`, `Coder.txt`). The text rules of section 3 apply to it (ids one per line, `#` comment lines, at most 1 MiB, UTF-8). With `approver_roles` `"on"` a list holding no id is valid.
+
+- **One read per cycle.** The watcher reads the file and the tip commit of the branch with one `gh api graphql` call, counted as a shared call: a source-mode cycle makes exactly one `gh` call more than a file-mode cycle. The branch is named in full (`refs/heads/<branch>`), so a tag of the same name cannot stand in. `check-config`, `stage-status` and `claim-status` read it once per run and write nothing. The first-run check reads it in its config step and again in each of its dry-run cycles (three reads in all); it saves nothing, and a dry-run cycle writes no saved copy.
+- **The commit id is audited.** The `cycle` line of the audit log carries `approvers_commit` (40 hex characters) whenever a list was read and used (not when the text read was invalid and no saved copy stood in), so a decision can be tied to the exact version of the list. A file-mode cycle has no such key.
+- **Fail closed.** When the read fails (reason `approvers_unreadable`, exit 3, nothing is launched) or the text is bad (`approvers_invalid`, exit 2), the cycle approves nobody and stops, unless the saved copy below can stand in.
+- **The saved copy.** After each good read the watcher saves the list text, its commit id and the fetch time in `approvers-cache.json` in the state directory (mode 600, replaced atomically). When the read or the text fails, that copy is used if it passes the same file checks (a regular file, owned by the watcher's user, not writable by group or other), its text passes the same text rules again, and it is at most 3600 seconds old by the fetch time stored in it (never by the file's modification time; a time in the future is refused). A cycle that uses the copy writes one `warning` line `approvers_stale` with `approvers_commit` and `approvers_age_s` and goes on; `check-config` prints `approvers_origin: stale (<age>s)`. The limit of 3600 seconds is the owner's decision of 2026-12-04. **Limit of this protection:** the copy is a local file that the same user can edit, and the fetch time is stored inside it, so the limit bounds only how old an untampered copy may be; it does not stop a same-user edit of the copy. Hardening that is not part of issue 900.
+- **Roles stay.** Maintain and admin holders still approve through the role read of section 3.2 when `approver_roles` is `"on"`; the list is the additional static input.
+- **Who can change the list.** `.github/CODEOWNERS` makes `@ironbelly` the code owner of `.github/issue-watch-approvers/` and of `CODEOWNERS` itself, and the two branch rulesets of `docs/developer-guide/branch-protection.md` require one approving review and code-owner review. Read that page for what the live test of 2026-12-04 did and did not show: an admin can merge a list change with no review at all (`--admin`), and the requirement is not limited to the list path (every pull request needs one review). The config file that names the source stays a local file.
+
+### 3.8 Move a project to approvers_source (migration runbook)
+
+Do this for each project (`IronClaude`, `Coder`), in this order. `<Project>` is the Orca repo name and `<config dir>` is `~/.config/superclaude` unless you set another. Install the new code on the host first: a config with `approvers_source` on a host that still has the old code stops with `config_invalid` (fails closed).
+
+1. **Merge the list files and CODEOWNERS on the trusted branch.** The pull request of issue 900 adds `.github/CODEOWNERS`, `.github/issue-watch-approvers/IronClaude.txt` and `.github/issue-watch-approvers/Coder.txt`. Check what `integration` holds, and compare each list with the old local file (the ids must be the ones you want; the owner's id is in both on purpose):
+
+   ```bash
+   gh api repos/IronbellyOrg/IronClaude/contents/.github/issue-watch-approvers/<Project>.txt?ref=integration --jq .content | base64 -d
+   cat <config dir>/issue-watch.d/<Project>-approvers.txt
+   ```
+
+2. **The owner runs the ruleset commands.** The two `gh api --method PUT` commands (and their read-back) are in the plan package, `artifacts/t11-owner-commands.md` (in `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/`, or in `.dev/tasks/done/` once archived). The script `scripts/apply_org_rulesets.py` cannot do this change. Run them only after step 1; from then on every pull request into `integration` and `master` needs one approving review.
+
+3. **Swap the key in the project's config.** Keep a backup, keep the file mode 600, and change nothing else:
+
+   ```bash
+   cd <config dir>/issue-watch.d
+   cp -p <Project>.json <Project>.json.bak-$(date +%Y%m%d)
+   (umask 077; jq 'del(.approvers_file) | .approvers_source = {repo: "IronbellyOrg/IronClaude", branch: "integration", path: ".github/issue-watch-approvers/<Project>.txt"}' <Project>.json > <Project>.json.new) && mv <Project>.json.new <Project>.json
+   ```
+
+4. **Check the config.** It must exit 0 and print the three source lines with a 40-character `approvers_commit` and `approvers_origin: fresh`:
+
+   ```bash
+   superclaude issue-watch check-config --config <config dir>/issue-watch.d/<Project>.json
+   ```
+
+5. **Show one live accept and one live refuse.** Prepare two test issues as in section 6 (trigger label, assignee, Project Status), and set the issue field `Approved` to `Yes` on the one as an account that is on the list (the listed issue) and on the other as an account that is on neither the list nor a role holder (the field is set in the issue's page on GitHub; this document gives no command for it). Give the issue of the unlisted account the lower issue number (create it first): a cycle examines never-examined issues in ascending number and stops after the first one that would launch, so the listed issue, examined second, ends that cycle. If you cannot choose the order, run the dry-run cycle twice and read the decision lines of both cycles. Run one dry-run cycle, which reports decisions without launching, and read the newest `decision` and `cycle` lines of the audit log:
+
+   ```bash
+   superclaude issue-watch once --dry-run --config <config dir>/issue-watch.d/<Project>.json
+   tail -n 20 <state_dir>/audit.jsonl | jq -c 'select(.kind == "decision" or .kind == "cycle") | {kind, reason, issue, approvers_commit}'
+   ```
+
+   Expected: the decision line of the listed account's issue has the reason `launched` (in a dry run it means "would launch") and the one of the unlisted account's issue has `not_approved`; the `cycle` line carries `approvers_commit`. `<state_dir>` is the `state_dir` that `check-config` printed.
+
+6. **Show that a list change is refused without review.** Open a test pull request that changes a list file, check that GitHub will not merge it without a review, then close it without merging. The test change adds a comment line to the list, so no id is touched:
+
+   ```bash
+   git fetch origin integration
+   git switch -c test/issue-900-list-change origin/integration
+   printf '# test change, do not merge\n' >> .github/issue-watch-approvers/<Project>.txt
+   git commit -am "test: list change that must need a review"
+   git push origin test/issue-900-list-change
+   gh pr create --repo IronbellyOrg/IronClaude --base integration --head test/issue-900-list-change --title "test: list change that must need a review" --body "Test of the ruleset for issue 900. Do not merge."
+   gh pr view <n> --repo IronbellyOrg/IronClaude --json mergeStateStatus,reviewDecision
+   gh pr close <n> --repo IronbellyOrg/IronClaude --delete-branch
+   ```
+
+   Expected from the `gh pr view` line: `BLOCKED` and `REVIEW_REQUIRED`. Do not use `--admin`. Run it from a checkout of the IronClaude repository that is not in use for other work.
+
+7. **Retire the old local file.** Rename it with a dated suffix, never delete it, and keep the config backup of step 3:
+
+   ```bash
+   mv <config dir>/issue-watch.d/<Project>-approvers.txt <config dir>/issue-watch.d/<Project>-approvers.txt.retired-$(date +%Y%m%d)
+   ```
+
+**Rollback.** Put the old config back and the old file back; the code runs file mode again and no code is removed:
+
+```bash
+cd <config dir>/issue-watch.d
+cp -p <Project>.json.bak-<date> <Project>.json
+mv <Project>-approvers.txt.retired-<date> <Project>-approvers.txt
+superclaude issue-watch check-config --config <config dir>/issue-watch.d/<Project>.json
+```
+
 ## 4. Label setup
 
 The trigger label must exist in the repository before anyone can apply it. The watcher never creates labels and never writes to GitHub at all, and `/sc:issue` does not create them either. You create it once, by hand (on a host with the automatic path, the first run of section 17 creates it). The approval is not a label: it is the issue field `Approved` set to `Yes` (section 6). These commands are documented here and are not run by the implementation:
@@ -437,7 +517,7 @@ While the file exists, `status` goes unhealthy (exit 1) once 900 seconds have pa
 | 0 | The cycle ended without a fault: it ran to its end or stopped on purpose. Skipped issues are not faults | `cycle_complete`, `disabled`, `disabled_mid_cycle`, `not_enabled` |
 | 1 | `status`: unhealthy. `once`: an unexpected exception ended the cycle | `cycle_crashed` |
 | 2 | Usage, configuration, platform, origin or Orca probe. `status` uses it for an invalid configuration file. `reset` also uses it for a refused request | `config_invalid`, `approvers_invalid`, `platform_unsupported`, `worktree_invalid`, `origin_mismatch`, `orca_not_found`, `account_id_mismatch` |
-| 3 | GitHub login, scope, timeout or a reply that is not JSON | `login_invalid`, `gh_auth_failed`, `gh_timeout`, `gh_non_json`, `project_read_failed` |
+| 3 | GitHub login, scope, timeout or a reply that is not JSON, or the approvers list could not be read from GitHub | `login_invalid`, `gh_auth_failed`, `gh_timeout`, `gh_non_json`, `project_read_failed`, `approvers_unreadable` |
 | 4 | Discovery was cut off or repeated an issue | `truncated`, `discovery_duplicate` |
 | 5 | Rate limited | `rate_limited`, `rate_limit_clamped` |
 | 6 | Store or lock. `status`, `init-state` and `reset` also use it | `store_invalid`, `store_missing`, `lock_missing`, `lock_invalid`, `state_dir_unwritable` |
@@ -461,7 +541,7 @@ What to do for each:
 
 ### 10.2 Reason codes
 
-The audit log accepts only the 77 names of `REASON_TABLE` in the package's `audit.py` (the table below lists 76 of them; the other one is `ready_level_none`, described in `issue-watcher-status-pipelines.md` section 14.11); a name outside the table cannot be written. The rows are grouped by exit code and then by the kind of line that carries the reason. Two names, `cycle_complete` and `cycle_crashed`, are [PROPOSAL] names added while the watcher was built; confirm or rename them after the shadow run.
+The audit log accepts only the 79 names of `REASON_TABLE` in the package's `audit.py` (the table below lists 78 of them; the other one is `ready_level_none`, described in `issue-watcher-status-pipelines.md` section 14.11); a name outside the table cannot be written. The rows are grouped by exit code and then by the kind of line that carries the reason. Two names, `cycle_complete` and `cycle_crashed`, are [PROPOSAL] names added while the watcher was built; confirm or rename them after the shadow run.
 
 | Exit | Line | Reason | Meaning |
 |---|---|---|---|
@@ -507,11 +587,12 @@ The audit log accepts only the 77 names of `REASON_TABLE` in the package's `audi
 | 0 | warning | `discovery_count` | 80 or more trigger-labelled issues were found; at 100 the exit is 4 |
 | 0 | warning | `clock_skew` | GitHub's clock and the machine's clock differ by more than 60 seconds |
 | 0 | warning | `approver_roles_unreadable` | `approver_roles` is `"on"` and the role read failed: one line per cycle, with `role_read_kind` (a closed word of section 3.2) and `wait_s` for a rate limit. The cycle goes on; no one is approved through a role. `status` shows the latest one |
+| 0 | warning | `approvers_stale` | A config with `approvers_source`: the list could not be read or was bad, and the saved copy of section 3.7 (at most 3600 seconds old) was used. The line carries `approvers_commit` (40 hex characters) and `approvers_age_s`. The cycle goes on |
 | 0 | warning | `dry_run_shadow_reset` | `dry-run.json` could not be read and was replaced by an empty one |
 | 0 | decision or warning | `operator_reset` | Written by `reset`: a decision line for a reset issue, a warning line for `--rate-limit` |
 | 1 | cycle | `cycle_crashed` [PROPOSAL] | An unexpected exception ended `once`; written to stderr only |
 | 2 | cycle | `config_invalid` | The configuration file is missing or malformed, or breaks a rule of section 2 (including a `state_dir` on a network filesystem) |
-| 2 | cycle | `approvers_invalid` | The approvers file breaks a rule of section 3 |
+| 2 | cycle | `approvers_invalid` | The approvers file (or, with `approvers_source`, the list text read from GitHub, with no usable saved copy) breaks a rule of section 3 |
 | 2 | cycle | `platform_unsupported` | The machine is not Linux |
 | 2 | cycle | `worktree_invalid` | `worktree` is not an existing directory |
 | 2 | cycle | `origin_mismatch` | The worktree's `origin` is not the fork (section 1.3); checked at the start and again just before a launch |
@@ -523,6 +604,7 @@ The audit log accepts only the 77 names of `REASON_TABLE` in the package's `audi
 | 3 | cycle | `gh_timeout` | A call timed out, or the 240-second budget left no time to start one |
 | 3 | cycle | `gh_non_json` | `gh` printed something that is not the expected JSON |
 | 3 | cycle | `project_read_failed` | The Project read failed, usually for a missing scope (section 1.1) |
+| 3 | cycle | `approvers_unreadable` | A config with `approvers_source`: the approvers list could not be read from GitHub (timeout, rate limit, no login, a missing branch or file, a truncated or binary file) and no saved copy inside the 3600-second window exists (section 3.7). Nothing is launched. The `cycle` line carries `approvers_commit` only when a list was read |
 | 4 | cycle | `truncated` | 100 or more matching issues were returned |
 | 4 | cycle | `discovery_duplicate` | An issue number appeared twice in the discovery reply |
 | 5 | cycle | `rate_limited` | A rate limit applies: GitHub gave a reset time within 3600 seconds, or `next_permitted_at` is still in the future |
@@ -750,7 +832,7 @@ out=$(superclaude issue-watch status) || echo "issue watcher needs attention: $o
 - Only `audit.jsonl` and `audit.jsonl.1` are read, and at most 256 KiB of them. After a rotation the window can be cut: `status --json` then shows `evidence` `limited` or `short`, and an undecided window never raises the alert.
 - Some cycles never reach the audit log, so the three-bad-cycles rule cannot see them. Not in `audit.jsonl`: exit 1 `cycle_crashed`, exit 2 from loading the configuration, exit 6 `state_dir_unwritable` (these three go to stderr only), any `OSError` while rotating or appending, and a cycle killed in the middle. The store stamp is saved before the audit lines are appended, so a failure to append only the audit lines can leave the age fresh. The age rule is the guard for all of these, because it needs a completed cycle in the last 900 seconds.
 - Under `run-all`, the sweep writes no `cycle` line for some repositories, and only the age rule covers them, at the pace of the sweep: `account_rate_wait` while the account waits for its rate limit (`dispatch.py` lines 400 to 401), a repository that is not enabled or whose configuration is unreadable or invalid, and a failed pre-check (`dispatch.py` lines 447 to 463), `loop_cap` when a sweep runs out of time (`dispatch.py` lines 412 to 413 and 470 to 471), and a tick dropped by `flock -n` while the previous sweep still runs (the cron entry of `issue-watcher-zero-setup-coder-handoff.md`, line 23). A child that is killed during a sweep (`dispatch.py` lines 486 to 487) is covered by the exit code of `run-all` as well: it prints `sweep: unhealthy (a child failed)` and exits 1 (`_report` in `cli.py`). The cron entry of the zero-setup handoff writes that output to a log and mails nothing, so a monitor has to read that log or the exit code of `run-all`. These line numbers were read in this checkout and move when the files change; find the code by the name beside each number.
-- Several repositories. Under zero-setup `run-all`, check each repository: run `superclaude issue-watch status --config <file>` for every `*.json` file in `<config dir>/issue-watch.d/` (not the sibling `<name>-approvers.txt` files) and raise the alert when any call exits non-zero. The default config directory is `~/.config/superclaude` (owner decision OQ-I2: the runbook loop, no new mode of `status`):
+- Several repositories. Under zero-setup `run-all`, check each repository: run `superclaude issue-watch status --config <file>` for every `*.json` file in `<config dir>/issue-watch.d/` (not an old sibling `<name>-approvers.txt` or its `.retired-<date>` rename, which a host that moved to source mode may still hold) and raise the alert when any call exits non-zero. The default config directory is `~/.config/superclaude` (owner decision OQ-I2: the runbook loop, no new mode of `status`):
 
   ```bash
   for f in ~/.config/superclaude/issue-watch.d/*.json; do
@@ -925,7 +1007,7 @@ Every item below is run by the owner, except the live test and its record (secti
 
 - Complete the [pre-flight checks (section 1)](#1-pre-flight).
 - Create the [configuration (section 2)](#2-the-configuration-file) with `enabled: false`.
-- Prepare the [approvers file (section 3)](#3-the-approvers-file), [labels (section 4)](#4-label-setup) and [`init-state` (section 5)](#5-create-the-state-and-re-approve-earlier-issues).
+- Prepare the [approvers list (section 3)](#3-the-approvers-list-a-local-file-or-a-file-in-the-ironclaude-repo), [labels (section 4)](#4-label-setup) and [`init-state` (section 5)](#5-create-the-state-and-re-approve-earlier-issues).
 - Perform the [live test (section 14.1)](#141-the-live-test-follow-up-fu-1) using the [capture sheet (section 14.1.1)](#1411-capture-sheet), then have the agent that ran the test write the [live-test record (section 8.5)](#85-the-live-test-record), and commit it.
 - Replace the fixtures with the [captured replies (section 14.1.1)](#1411-capture-sheet) and confirm `uv run pytest tests/issue_watch/` passes, as required by the [live-test gate (section 14.1)](#141-the-live-test-follow-up-fu-1).
 - Complete the [24-hour shadow run (section 7)](#7-shadow-rollout) and [review it (section 8.1)](#81-review-the-shadow-run).
@@ -939,11 +1021,11 @@ Every item below is run by the owner, except the live test and its record (secti
 
 On a host with the Coder template, nothing in sections 2 to 5 is done by hand. The cron entry runs `superclaude issue-watch run-all` (see `docs/designs/issue-watcher-zero-setup-coder-handoff.md` for the line). For every repository Orca knows, the loop does this:
 
-1. Finds or creates the config `~/.config/superclaude/issue-watch.d/<name>.json` and its approvers file from the defaults file `~/.config/superclaude/issue-watch-defaults.json` (the Project is read from GitHub, and so is the account id of each fixed approver login of the defaults; the generator makes no read of the repository's roster). The generated config holds `"approver_roles": "on"` and `enabled: false`; the generated approvers file holds the fixed logins' ids without the launch account's id, or one comment line when none is left. People who hold the maintain or admin role are read by the watcher itself in every cycle (section 3.2).
+1. Finds or creates the config `~/.config/superclaude/issue-watch.d/<name>.json` (the Project is read from GitHub; the generator makes no read of the repository's roster). It writes no approvers file: the config holds `approvers_source` (repo `IronbellyOrg/IronClaude`, branch `integration`, path `.github/issue-watch-approvers/<name>.txt`), and the generator reads that list file once, only to check it. When the file is absent on the branch the repository is skipped with `no_approvers_in_repo`; when the read fails or the text is not a valid list it is skipped with `approvers_read_failed`. A leftover local `<name>-approvers.txt` no longer blocks generation and is never read (the old skip reason `approvers_file_exists`, and `approver_read_failed`, are gone). The `approver_logins` key of the defaults file is still accepted but generation no longer uses it. The generated config holds `"approver_roles": "on"` and `enabled: false`. People who hold the maintain or admin role are read by the watcher itself in every cycle (section 3.2), and the list is read in every cycle (section 3.7).
 2. Runs the first-run check (config, trigger label, state, dry run, lock test, restart test). The trigger label is created here and nowhere else. A passing check sets `enabled` to `true`; a failing one leaves it `false` and the reason is in `<state dir>/first-run.txt`.
 3. Before each child it checks the repository's `Coordinator` worktree (path `/home/coder/workspaces/worktrees/<repo>/Coordinator`, `origin` equal to the repository), the trigger label, the `Approved` field and the Project (the repository has one Project, or several with the defaults map naming the configured one; otherwise the reasons are `no_project`, `project_ambiguous` or `project_mismatch`). A repository that fails is skipped with a reason and nothing is created.
 
-To approve an issue, a person who passes the rule of section 3.1 (in the approvers file, or holding the maintain or admin role) sets the issue field `Approved` to `Yes` (not a label) after the owner has set the Status (Research, Spec, Plan, Implement, Debug or Ready) and the Pipeline (a Ready issue needs one: at None nothing starts). The ship gate is open, so every Pipeline level launches; with the gate set back to closed only Pipeline None launches and other levels end with `level_gated`. The observations that were not run are listed in `docs/designs/sc-issue-launch-level-hook.md` section 19.8. The coordinator moves the Status to `In review` when a run succeeds. A coordinator must be running for each repository (session `COORD-<RepoName>`).
+To approve an issue, a person who passes the rule of section 3.1 (on the approvers list, or holding the maintain or admin role) sets the issue field `Approved` to `Yes` (not a label) after the owner has set the Status (Research, Spec, Plan, Implement, Debug or Ready) and the Pipeline (a Ready issue needs one: at None nothing starts). The ship gate is open, so every Pipeline level launches; with the gate set back to closed only Pipeline None launches and other levels end with `level_gated`. The observations that were not run are listed in `docs/designs/sc-issue-launch-level-hook.md` section 19.8. The coordinator moves the Status to `In review` when a run succeeds. A coordinator must be running for each repository (session `COORD-<RepoName>`).
 
 Check a host without changing anything: `superclaude issue-watch run-all --dry-run`. A real sweep (without `--dry-run`) exits 75 when another sweep is running; a dry run takes no lock and never does.
 

diff --git a/docs/designs/issue-watcher.md b/docs/designs/issue-watcher.md
index 5cbc34852..af6dfede6 100644
--- a/docs/designs/issue-watcher.md
+++ b/docs/designs/issue-watcher.md
@@ -140,7 +140,8 @@ JSON, because Python 3.10 has no `tomllib` (`pyproject.toml:16` `requires-python
 | `project_id` | string | yes | none | Matches `^PVT_[A-Za-z0-9_-]{1,64}$` [PROPOSAL; Projects v2 node-id prefix is UNVERIFIED, FU-3] |
 | `owner_account_id` | int | no | absent | If present, an `int` (not `bool`) in 1..10^20−1; a mismatch with `gh api user` `.id` is exit 2 `account_id_mismatch` at cycle time |
 | `worktree` | string | yes | none | Absolute path, existing directory (`worktree_invalid`) |
-| `approvers_file` | string | yes | none | Absolute path; file rules below (`approvers_invalid`) |
+| `approvers_file` | string | one of the two | none | Absolute path; file rules below (`approvers_invalid`). Exactly one of `approvers_file` and `approvers_source` is given (issue 900) |
+| `approvers_source` | object | one of the two | none | `{repo, branch, path}`: the list is read once per cycle from `path` (under `.github/issue-watch-approvers/`, ending `.txt`) on the branch `branch` of `repo` (issue 900; `setup` section 3.7). The text rules below apply to the text read; the file checks (owner, mode, symlink) apply only to the saved copy `approvers-cache.json` |
 | `approval_excluded_ids` | list of int | no | empty | Account ids whose approval never counts; wins over every other source |
 | `approver_roles` | string | no | `"off"` | `"off"` or `"on"`. `"on"`: holders of the maintain or admin role approve, and the approvers file may hold no ids |
 | `approval_launch_account_allowed` | bool | no | `false` | `true` lets the launch account approve through its role |
@@ -160,7 +161,7 @@ Unknown keys are rejected (exit 2), so a typo such as `enable` cannot silently l
 
 **Approver rule (issue 753).** The approvers file is no longer the only list of who can approve. `predicates.verdict(snapshot, actor_id)` is the one membership function, used by `approval_of`, `implement_mover_check`, the `stage-status` plan-approval route and `claim-status`. In order: an id that is not a positive integer is `invalid_actor`; an id in `approval_excluded_ids` is refused (`excluded`; exclusions win over every other source); an id in the approvers file is allowed (source `static`); the launch account is refused (`launch_account`) unless `approval_launch_account_allowed` is true; with `approver_roles` `"on"` an id in the snapshot's role holders is allowed (source `role`), and a snapshot that could not be read refuses with `roles_unreadable` (fail closed); every other id is `not_member`. The snapshot (`ApproverSnapshot`, built by `github.approver_snapshot`) is read once per watcher cycle and once per verb run and held in memory only. It is two `gh api` list calls of `repos/<owner>/<name>/collaborators`, one for each of `permission=maintain` and `permission=admin` (`-F affiliation=all -F per_page=100`, paged; `argv_role_holders`), so the staleness bound is one cron period plus the 240 s cycle deadline and the cost is 2 extra calls per cycle, at most 10. The operator view of this rule is `docs/designs/issue-watcher-setup.md` section 3.
 
-`check-config` prints the file's mtime (UTC ISO 8601), then the lines of `cycle.roster_report`: the entry count (`approvers_file static_ids: <n>`), `approver_roles: off|on`, the launch-account line and, with `--roles` or when the key is on, the role read and the transition report (setup runbook section 3.3). It prints no ID from the file except in the lines `approvers_file_id_without_role`, `approver_gains_authority` and `approver_loses_authority`.
+`check-config` prints the file's mtime (UTC ISO 8601; in source mode `approvers_source`, `approvers_commit` and `approvers_origin` instead, setup runbook section 3.3), then the lines of `cycle.roster_report`: the entry count (`approvers_file static_ids: <n>`, in source mode `approvers_source static_ids: <n>`), `approver_roles: off|on`, the launch-account line and, with `--roles` or when the key is on, the role read and the transition report (setup runbook section 3.3). It prints no ID from the file except in the lines `approvers_file_id_without_role`, `approver_gains_authority` and `approver_loses_authority`.
 
 ### 4.3 Exit codes (spec section 8)
 
@@ -169,7 +170,7 @@ Unknown keys are rejected (exit 2), so a typo such as `enable` cannot silently l
 | 0 | Cycle complete (any number of launches), `disabled`, `disabled_mid_cycle`, `not_enabled` | `cycle_complete`, `disabled`, `disabled_mid_cycle`, `not_enabled`; every skip reason |
 | 1 | An unexpected exception out of the cycle, written by `once` only ([PROPOSAL]) | `cycle_crashed` |
 | 2 | Usage, config, platform, origin, Orca probe | `config_invalid`, `approvers_invalid`, `platform_unsupported`, `worktree_invalid`, `origin_mismatch`, `orca_not_found`, `account_id_mismatch` |
-| 3 | GitHub auth, scope, timeout, non-JSON | `login_invalid`, `gh_auth_failed`, `gh_timeout`, `gh_non_json`, `project_read_failed` |
+| 3 | GitHub auth, scope, timeout, non-JSON, approvers list unreadable (issue 900) | `login_invalid`, `gh_auth_failed`, `gh_timeout`, `gh_non_json`, `project_read_failed`, `approvers_unreadable` |
 | 4 | Discovery truncated or duplicated | `truncated`, `discovery_duplicate` |
 | 5 | Rate limited | `rate_limited`, `rate_limit_clamped` |
 | 6 | Store or lock | `store_invalid`, `store_missing`, `lock_missing`, `lock_invalid`, `state_dir_unwritable` |
@@ -982,7 +983,7 @@ This section records what the zero-setup work added. The per-status commands, th
 
 ### 19.2 Configuration folder, defaults file, generator and first run
 
-Each repository has its own file `~/.config/superclaude/issue-watch.d/<name>.json` and its own approvers file beside it. The central defaults file `~/.config/superclaude/issue-watch-defaults.json` (module `defaults.py`; built-in values apply when it is absent) holds the approver logins, the trigger label, the `Approved` field name and option, the allowed owner and a map of repository to Project id. The generator (`generate.py`) writes a missing config from reads only (launch account, the one Project, and the account id of each fixed approver login of the defaults; it makes no read of the repository's roster), mode 600, with `enabled: false` and `"approver_roles": "on"` (the watcher reads the role holders itself in every cycle). Its approvers file holds the ids of the fixed logins without the launch account's id, or one comment line when none is left; a file that exists is never overwritten. The first-run check (`first_run.py`) enables the config only after six steps pass in order: config, label, state, dry run, lock test (a second cycle ends 75 while the lock is held) and restart test (the state reloads and `dispatch.json` is unchanged). Its report is `<state dir>/first-run.txt`. The config has a `repo` key (strict `owner/name`); every GitHub read and the coordinator's `stage-status --repo` use it, so a repository other than IronClaude is read as itself.
+Each repository has its own file `~/.config/superclaude/issue-watch.d/<name>.json`; its approvers list is the file `.github/issue-watch-approvers/<name>.txt` on the `integration` branch of the IronClaude repo, named by the config key `approvers_source` (issue 900). The central defaults file `~/.config/superclaude/issue-watch-defaults.json` (module `defaults.py`; built-in values apply when it is absent) holds the approver logins (still accepted, no longer used by generation), the trigger label, the `Approved` field name and option, the allowed owner and a map of repository to Project id. The generator (`generate.py`) writes a missing config from reads only (launch account, the one Project, and the approvers list file, read once and checked; it makes no read of the repository's roster), mode 600, with `enabled: false` and `"approver_roles": "on"` (the watcher reads the role holders itself in every cycle). It writes no approvers file; a repository whose list file is absent on the branch is skipped with `no_approvers_in_repo`, one whose list cannot be read or is invalid with `approvers_read_failed`. A config that exists is never overwritten. The first-run check (`first_run.py`) enables the config only after six steps pass in order: config, label, state, dry run, lock test (a second cycle ends 75 while the lock is held) and restart test (the state reloads and `dispatch.json` is unchanged). Its report is `<state dir>/first-run.txt`. The config has a `repo` key (strict `owner/name`); every GitHub read and the coordinator's `stage-status --repo` use it, so a repository other than IronClaude is read as itself.
 
 ### 19.3 Writers
 
@@ -990,7 +991,7 @@ Only two modules may write to GitHub: `issue_pipeline/complete.py` (the completi
 
 ### 19.4 The `Approved` issue field is the approval (R35)
 
-The approval is the organization issue field `Approved` set to `Yes`, not a label. The watcher reads the issue's field-change events, turns each into a label-style event with the pseudo label `issue-field:Approved`, and runs the existing approval logic on it. Only a person who passes the approver rule of section 4.2 counts: someone on the approvers file or, with `approver_roles` `"on"`, someone who holds the maintain or admin role, and never an id in `approval_excluded_ids`. The launch account does not count through its role unless it is hand-listed in the approvers file or `approval_launch_account_allowed` is true. The event id is the event time in whole epoch seconds, so two approval events on one issue within one second share an id. The old label `issue-watch:approved` is no longer read.
+The approval is the organization issue field `Approved` set to `Yes`, not a label. The watcher reads the issue's field-change events, turns each into a label-style event with the pseudo label `issue-field:Approved`, and runs the existing approval logic on it. Only a person who passes the approver rule of section 4.2 counts: someone on the approvers list (a local file, or the file read from the repo in source mode) or, with `approver_roles` `"on"`, someone who holds the maintain or admin role, and never an id in `approval_excluded_ids`. The launch account does not count through its role unless it is hand-listed in the approvers file or `approval_launch_account_allowed` is true. The event id is the event time in whole epoch seconds, so two approval events on one issue within one second share an id. The old label `issue-watch:approved` is no longer read.
 
 ### 19.5 Approval-void rule and the Task 4 observation
 

diff --git a/docs/designs/issue-watcher-zero-setup-coder-handoff.md b/docs/designs/issue-watcher-zero-setup-coder-handoff.md
index 1d3fec1b9..2e9a47d85 100644
--- a/docs/designs/issue-watcher-zero-setup-coder-handoff.md
+++ b/docs/designs/issue-watcher-zero-setup-coder-handoff.md
@@ -59,7 +59,7 @@ The approval is the organization issue field `Approved` (single select, option `
 
 ## 7. Credentials
 
-The launch-level guard is text-only. The launch account does not approve through its maintain or admin role: it approves only when it is hand-listed in the approvers file or the config sets `approval_launch_account_allowed` to `true`. Where it does approve, launched agents and workers should hold a token with no issues or projects write, or the watcher should run under a dedicated launch login. Until then the first-run report and `check-config` print `warning: approver_is_launch_account (static_list)` when the approvers file holds the launch account and `warning: approver_is_launch_account (role_opt_in)` when `approval_launch_account_allowed` is `true`. The generator no longer reads the repository's maintainers: the config it writes holds `"approver_roles": "on"`, and the watcher reads the maintain and admin role holders itself in every cycle, so the watcher's token must be allowed to list the repository's collaborators (the read-only check of 2026-12-03 confirmed this once, for one host's `gh` credential only; `docs/designs/issue-watcher-setup.md` section 3.6).
+The launch-level guard is text-only. The launch account does not approve through its maintain or admin role: it approves only when it is hand-listed on the approvers list (a local file, or the list file in the IronClaude repo, `approvers_source`) or the config sets `approval_launch_account_allowed` to `true`. Where it does approve, launched agents and workers should hold a token with no issues or projects write, or the watcher should run under a dedicated launch login. Until then the first-run report and `check-config` print `warning: approver_is_launch_account (static_list)` when the approvers list holds the launch account and `warning: approver_is_launch_account (role_opt_in)` when `approval_launch_account_allowed` is `true`. The generator no longer reads the repository's maintainers: the config it writes holds `"approver_roles": "on"`, and the watcher reads the maintain and admin role holders itself in every cycle, so the watcher's token must be allowed to list the repository's collaborators (the read-only check of 2026-12-03 confirmed this once, for one host's `gh` credential only; `docs/designs/issue-watcher-setup.md` section 3.6).
 
 ## 8. Hosts must install guard version 2
 

diff --git a/docs/user-guide/cli-groups.md b/docs/user-guide/cli-groups.md
index dd03ad9c0..415a40108 100644
--- a/docs/user-guide/cli-groups.md
+++ b/docs/user-guide/cli-groups.md
@@ -60,7 +60,7 @@ Polls GitHub for approved issues and starts one Orca claim session for each. Run
 
 | Subcommand | What it does |
 |------------|--------------|
-| `check-config` | Validates the configuration, the worktree and the approvers file; writes nothing. |
+| `check-config` | Validates the configuration, the worktree and the approvers list (a local file, or with `approvers_source` the list file read once from the IronClaude repo on GitHub); writes nothing. |
 | `init-state` | Creates the state directory, store and lock; refuses if a store exists. |
 | `once` | Runs one poll cycle and exits with its code. `--dry-run` reads and decides but writes no store and never calls Orca. |
 | `status` | Reports health, counts, stale entries and retry commands (read-only). `--json` prints JSON. |

diff --git a/docs/designs/issue-pipeline-fu1.md b/docs/designs/issue-pipeline-fu1.md
index 64e022b3e..68ca122bb 100644
--- a/docs/designs/issue-pipeline-fu1.md
+++ b/docs/designs/issue-pipeline-fu1.md
@@ -47,7 +47,7 @@ What this does not stop, under the one-login, one-OS-user limit above (same logi
 
 - A worker that builds the `.ok` path at run time and creates the file directly, or forges an adoption row and an approval row by a name the guard does not match, then calls the command.
 - A worker that applies the approval label or posts `approved` as the same login. This is closed only if the approver is a different account that is never the host login: keep the host account id out of the approvers file.
-- A worker that edits the approvers file, when the same OS user can write it.
+- A worker that edits the approvers file, when the same OS user can write it. (Issue 900: with `approvers_source` the list is a file in the IronClaude repo, which a worker can change only through a pull request that the rulesets and CODEOWNERS hold for review; the saved copy in the state directory is still a local file of the same user.)
 - A worker that runs `issue-pipeline complete` under a built name; the guard covers it only as far as its text match goes.
 - The issue number and plan hash are supplied by the caller. They are not bound to the session and not recomputed, so a stale but live hash, or another issue's live row, satisfies the check, and the session record holds only `worktree`.
 - A row is the coordinator's record that an approval was written. It is not proof that a person approved.


Codegraph context
index_state: error
checked_at: 2026-12-04T03:58:13Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-900
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-900
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff:
Doc-only task. The files changed are documentation; the code symbols they describe (approvers_source, load_approvers, APPROVERS_STALE_S, approvers_commit, approvers_age_s, approvers_unreadable, approvers_stale, ensure_config skip reasons) are the ones of Tasks 2 to 11 and are read from src/superclaude/cli/issue_watch. Tests that read these docs: tests/docs (pass). The diff base is HEAD because this task's first edits came before its start line; none of its files was touched by an earlier task. docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md (2 lines) was reviewed and left unchanged: its sentences stay true (check-config validates the approvers file in file mode; the other line is about Config.worktree).
