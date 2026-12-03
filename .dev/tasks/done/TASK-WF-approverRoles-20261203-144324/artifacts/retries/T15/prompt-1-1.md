c966363c4cf444db15cded4b84efce884ed6057f
Review one task for spec compliance.

Task brief: ## Task 15: Update the runbook and the design documents for the new rule

Depends on: Task 10, Task 11, Task 13

Edit `docs/designs/issue-watcher-setup.md` (section 3 about lines 107-122, line 126, line 661, risk R10 about line 763, R19 about line 772, follow-up FU-9 about line 802, the reason tables about lines 388 and 409), `docs/designs/issue-watcher.md` (lines 157, 886 and 997, the launch-account warning text near line 979, and every place it describes `approval_of` taking an approver set or `validate_approvers` refusing an empty file), `docs/designs/issue-watcher-status-pipelines.md` (where it describes `approval_of` and `implement_mover_check`, which now take a snapshot and honour the exclusion list) and `docs/designs/issue-watcher-zero-setup-coder-handoff.md` (line 61 and wherever it repeats the generator's maintainer read). Source sections: FR-019, AC-019.1, AC-019.2, section 10 (rollout), owner decisions, part 3 (F-09, R2-07).

State the rule: role holders always approve; the approvers file is an additional static list; exclusions win; the launch account does not approve through its role unless hand-listed or `approval_launch_account_allowed` is true. Name the two list reads, the fail-closed rule, the staleness bound (one cron period plus 240 s) and the cost (2 extra calls per cycle, at most 10). Mark R10 closed for role holders (a generated file that still holds a demoted person's id is the remaining residue, tracked by issue 1138) and re-scope FU-9 to the token check. Document the activation procedure in order: install the code on every host first, run `check-config --roles`, read the roster and transition reports, then set `approver_roles` to `on`. A report other than `readable` blocks activation, and the owner reads the report and answers in chat before the agent sets the key; the rollback is to set it to `off`. Say that `status` shows the latest `approver_roles_warning` and that a total roster outage is a cycle-level warning, not only per-candidate denials. Record the accepted gap that a stored plan approval row still releases a worker after its approver is demoted (owner decision 5; no issue is filed for it by the owner's choice). Record the 2026-12-03 read-only check in the rollout gates: gate U-3 confirmed once for the host's `gh` credential, U-2 and U-1 observed on one organization repository, U-7 limit 5000 per hour, and the still-open gates U-4, U-5, U-6, U-8, U-9 and U-10 (whether `--include` combines with `--jq`), each with the date and the exact scope of what was checked. Update the reason tables for the new warning `approver_roles_unreadable` and the removed generator reasons.

Acceptance criteria (AC ids added by the orchestrator, in source order):
T15.AC1: The setup runbook contains the two read filters, the fail-closed sentence, the activation order with the readable-report gate and the owner's chat answer, and the rollback step, and no longer says the generator reads maintainers.
T15.AC2: Every statement named above at `issue-watcher-setup.md:126`, `:661`, `issue-watcher.md:157`, `:886`, `:997` and `issue-watcher-zero-setup-coder-handoff.md:61` was read and none still describes the old rule (a file that still says the approvers file is the only list of who can approve, or that check-config prints only the mtime and count, fails this check).
T15.AC3: Every docs test that pins these documents passes (run the whole suite; find them by running it), and no reference to `maintainers_read_failed` or `no_approvers` remains in the docs.
T15.AC4: The launch-account warning text matches the output wording of Task 11.
Global constraints: ## Constraints

- The owner decisions in part 1 of the source are binding over everything in parts 2 and 3. Launch account: no (denied through its role by default; hand-listing in the approvers file or the optional key `approval_launch_account_allowed` are the opt-ins). Land 753 before issue 900: yes. Read roles once per cycle and once per verb run: yes. Keep the approvers file as an extra allow-list beside the role rule: yes (the stricter rule is follow-up issue 1138, not built here). Re-check stored plan approvals at release: NO, so FR-021, `release.py`, the `release-worker` options, the reason `approval-actor-not-allowed` and test T-REL are out of scope and no task may touch `src/superclaude/cli/issue_pipeline/release.py`. An approvers file with no ids is valid when `approver_roles` is `on`: yes. No follow-up issue is filed for the accepted gap of that answer 5.
- Part 3 of the source (revision 1) records why the first plan failed its review and wins over parts 1 and 2 where they differ, except for the owner decisions. This plan implements each of its five blocking fixes: the closed role-read kind table (Task 5), the header path for the wait (Tasks 4 and 5), the FR-024 verb keys (Tasks 7 and 8), the invalid-id parity rows (Tasks 6 and 14) and the roster warning on `status` (Task 10).
- No task makes a live GitHub call with a real token. The one read-only collaborator listing was run on 2026-12-03 with the owner's go (`.dev/issues/753/owner-decisions.md`, "Second answers"). Its result: the list read works with the host's `gh` credential (gate U-3 confirmed for that credential only); each row has `id`, `type`, `role_name` and a `permissions` hash with `admin`, `maintain`, `pull`, `push`, `triage` (U-2 observed once on one organization repository); the `permission=maintain` read also returned the admin (U-1: "maintain and above" observed once, so both reads stay); the core rate limit is 5000 per hour (U-7). Still UNVERIFIED: a personal repository (U-4), large rosters (U-8, U-9), the per-user endpoint (U-5), propagation delay (U-6) and gate U-10, whether `gh api --include` combined with `--jq` prints the header block before the filtered body. Every test uses `FakeRunner` scripts from `tests/issue_watch/conftest.py` and fixtures under `tests/issue_watch/fixtures/_assumed_shape/`.
- The import-graph test `tests/issue_watch/test_module_boundaries.py` must pass unchanged: `predicates.py` imports no sibling module, `github.py` imports only `runner` and `predicates`, and no new module is created in `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/`.
- With `approver_roles` absent or `"off"` the watcher and the verbs give today's answers, with exactly these additions: the Implement re-arm check now honours `approval_excluded_ids` (FR-004), decision lines carry the detail keys, `status` gains one key, and verb outputs gain additive keys. No new file, cache or state key holds role data (NFR-006); the existing first-run report and the audit log may carry the lines `roster_report` returns and closed words, and nothing else is stored.
- Every task leaves `uv run pytest tests/issue_watch tests/issue_pipeline -q` and `make lint` passing. Use UV for every Python command. Do not edit anything under `.claude/`.
- The watcher cycle class is `_Cycle` in `src/superclaude/cli/issue_watch/cycle.py` (the design text says `Cycle`); `_Cand` is a plain dataclass there. Line numbers below were read at design time and can drift by a few lines: locate by symbol name.
- Requirement ids (FR, AC, NFR, INV, U) are those of the merged requirements named in the source. Closed word sets used by several tasks: verdict reason `allowed`, `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member`; verdict source `role`, `static`, `none`; role state `off`, `ok`, `unreadable`, `rate_limited`; role read kind `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed`, `cannot_list`; role rule `off`, `on`.
Start sha: c966363c4cf444db15cded4b84efce884ed6057f
Diff against the start snapshot: (reviewed tree 6a33483d8ea19da78fdb0155c023c26a7eeb78dd; touched files: docs/designs/issue-watcher-setup.md, docs/designs/issue-watcher-status-pipelines.md, docs/designs/issue-watcher-zero-setup-coder-handoff.md, docs/designs/issue-watcher.md)
diff --git a/docs/designs/issue-watcher-setup.md b/docs/designs/issue-watcher-setup.md
index efb0a082b..013588fe4 100644
--- a/docs/designs/issue-watcher-setup.md
+++ b/docs/designs/issue-watcher-setup.md
@@ -62,7 +62,7 @@ It lists five commands: `once`, `status`, `check-config`, `init-state` and `rese
 superclaude issue-watch check-config
 ```
 
-It writes nothing. Exit 0 means the configuration, the worktree directory and the approvers file are valid; it prints `configuration is valid`, the state directory, the approvers file's modification time and the number of approver ids. A failure is exit 2 and a one-line reason on stderr. The configuration file and the approvers file do not exist yet, so come back to this step at the end of section 3.
+It writes nothing. Exit 0 means the configuration, the worktree directory and the approvers file are valid; it prints `configuration is valid`, the state directory, the approvers file's modification time and then the approver lines of section 3.3 (the number of ids in the file, the `approver_roles` setting and the launch-account line). `check-config --roles` also reads the repository's roster of people who hold the maintain or admin role (section 3.2). A failure is exit 2 and a one-line reason on stderr. The configuration file and the approvers file do not exist yet, so come back to this step at the end of section 3.
 
 ## 2. The configuration file
 
@@ -95,6 +95,9 @@ Replace every placeholder value. The fields:
 | `owner_account_id` | no | absent | A whole number from 1 up to 10^20 minus 1. When present, a cycle whose logged-in account has another id exits 2 with `account_id_mismatch` |
 | `worktree` | yes | none | An absolute path to an existing directory |
 | `approvers_file` | yes | none | An absolute path to the file of section 3 |
+| `approval_excluded_ids` | no | empty | A list of account ids whose approval never counts. It wins over every other source (section 3.1) |
+| `approver_roles` | no | `"off"` | The string `"off"` or `"on"` (not a JSON boolean). `"on"` makes everyone who holds the maintain or admin role on the repository an approver (section 3.1) and allows an approvers file with no ids. Set it to `"on"` only by the procedure of section 3.4 |
+| `approval_launch_account_allowed` | no | `false` | A JSON boolean. `true` lets the launch account approve through its role (section 3.1) |
 | `state_dir` | no | `${XDG_STATE_HOME:-$HOME/.local/state}/superclaude/issue-watch/` | An absolute path, not on a network filesystem (nfs, nfs4, cifs, smb3, sshfs, fuse.sshfs, 9p); the check is skipped if the mount table cannot be read |
 
 Rules that are easy to miss:
@@ -106,11 +109,11 @@ Rules that are easy to miss:
 
 ## 3. The approvers file
 
-The approvers file lists the GitHub accounts whose approval counts. An approval (the issue field `Approved` set to `Yes`) counts only when it was set by a user account that is in this file.
+Who may approve is decided by one rule (section 3.1), the same for the watcher's approval check, the Implement re-arm check, `stage-status` and `claim-status`. An approval (the issue field `Approved` set to `Yes`) counts only when it was set by a user account that passes that rule. The approvers file is one input of the rule: an additional, static list of GitHub accounts whose approval counts. It is no longer the only list.
 
 - One decimal account id per line, for example `1234567`. The id is the number, not the login. No spaces around it and no leading zero.
 - A line that starts with `#` in the first column is a comment. Blank lines are ignored. Any other line makes the whole file invalid.
-- At least one id. Duplicates are merged.
+- At least one id, unless `approver_roles` is `"on"`: then a file that holds only comment lines and blank lines is valid, because the role holders approve without being listed. Duplicates are merged.
 - It must be a regular file (a symlink is refused), owned by the user that runs the watcher, and not writable by group or other.
 
 A safe way to create it, with the owner as the only approver (replace the id):
@@ -123,10 +126,91 @@ chmod 600 ~/.config/superclaude/issue-watch-approvers.txt
 
 How to find an account id is an owner action to verify, because the design does not state it. The watcher itself reads the id of the logged-in account from `gh api user`, so `gh api user --jq .id` is expected to print your own id. For another person, `gh api users/<login> --jq .id` is expected to work but is not verified here. Compare the number you get with the account before you trust it.
 
-`check-config` prints only the file's modification time (UTC) and the number of ids, nothing else about its content. Note both values after each deliberate edit, so that you can notice a change you did not make.
+`check-config` prints the file's modification time (UTC) and the number of ids, and with it the approver lines of section 3.3. Note the time and the count after each deliberate edit, so that you can notice a change you did not make.
 
 Now run `superclaude issue-watch check-config` again. It must exit 0 before you go on.
 
+### 3.1 The rule
+
+One function decides, in this order, for the account that set the `Approved` field:
+
+1. An id in `approval_excluded_ids` never approves. Exclusions win over every other source, including the approvers file and the role.
+2. An id in the approvers file approves. This holds for the launch account too, when you hand-list it.
+3. The launch account (the account the watcher is logged in as, and `owner_account_id` when set) does not approve through its role, unless the config sets `approval_launch_account_allowed` to `true`.
+4. When `approver_roles` is `"on"`, every account that holds the maintain or admin role on the repository approves, without being listed. When the roster could not be read, nobody approves through a role (section 3.2).
+5. Everyone else does not approve.
+
+Role holders always approve when `approver_roles` is `"on"`; the approvers file is an additional static list beside them. With `approver_roles` absent or `"off"` the answers are the same as before this rule, with one change: the Implement re-arm check now honours `approval_excluded_ids`, as the approval check always did. The generated configs of section 17 write `"approver_roles": "on"`; a config you wrote by hand stays `"off"` until you activate it (section 3.4).
+
+### 3.2 The role read, the fail-closed rule, the staleness bound and the cost
+
+The watcher reads the roster once per cycle, and each verb (`stage-status`, `claim-status`) reads it once per run. Nothing is stored: the roster lives in memory for that cycle or run. The read is two list calls of the collaborators endpoint, one for each permission filter, `maintain` and `admin`. Each call is this command line (`<n>` is the page number, starting at 1):
+
+```bash
+gh api --method GET repos/<owner>/<name>/collaborators -F permission=<maintain|admin> -F affiliation=all -F per_page=100 -F page=<n> --include --jq '[.[] | {id, type, role_name, permissions: {admin: .permissions.admin, maintain: .permissions.maintain}}]'
+```
+
+A row counts as a role holder only when its `type` is `User` and its `role_name` is exactly `maintain` or `admin`; a custom repository role does not count. A row that has no `role_name`, or whose `permissions` flag for its own role is `false`, contradicts itself and makes the whole read fail.
+
+**Fail-closed rule.** A read that fails, times out, is rate limited, returns something that is not the expected JSON or a malformed row, or cannot be shown to be complete, gives no approval through roles. The accounts on the approvers file still approve, and exclusions still apply. The failure is one of these closed words, named in the audit log and in the reports: `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed` and `cannot_list` (the token is not allowed to list collaborators).
+
+**A total roster outage is a cycle-level warning, not only per-candidate denials.** When the rule is on and the roster is unreadable, the cycle writes one `warning` line with the reason `approver_roles_unreadable` before it looks at any issue (the keys `role_read_kind`, and `wait_s` for a rate limit). The cycle does not stop. Each role-only approval is denied, and its decision line carries the detail `roles_unreadable`. `superclaude issue-watch status` shows the latest such warning: the line `approver roles unreadable: <kind>` (with `(wait <n>s)` for a rate limit), and the key `approver_roles_warning` of `status --json` (`null` when the last cycle wrote none). A cycle that wrote no such warning clears it.
+
+**Staleness bound.** A person who is demoted stops approving at the next cycle that starts after the change is visible to GitHub: at most one cron period plus 240 s (the cycle deadline). GitHub's own delay between a role change and the list reflecting it was not measured (gate U-6, section 3.6).
+
+**Cost.** 2 extra `gh` calls per cycle for each repository while each filter fits one page of 100 rows, at most 10 calls. At the five-minute cron of FU-2 that is about 24 calls an hour; at a one-minute cron, about 120. The role read has its own 60 s total budget.
+
+### 3.3 What `check-config` prints about approvers
+
+After `configuration is valid`, `state_dir` and `approvers_file mtime`, `check-config` prints these lines. The flag `--roles` reads the roster even when `approver_roles` is `"off"` (it makes one read with the rule forced on and changes nothing); with the key `"on"` the read is made without the flag.
+
+- `approvers_file static_ids: <n>` and `approver_roles: off` or `approver_roles: on`.
+- `launch_account: unknown` when `owner_account_id` is not set.
+- `warning: approver_is_launch_account (static_list)`: the approvers file lists the launch account. `warning: approver_is_launch_account (role_opt_in)`: `approval_launch_account_allowed` is `true`. Neither is printed when the launch account is in `approval_excluded_ids`. A warning only.
+- `warning: owner_account_id_unset`: `approver_roles` is `on` and `owner_account_id` is not set, so the check cannot name the launch account from the configuration.
+- With a role read: `approver_roles_read: readable (<n> holders)`, or `approver_roles_read: token cannot list`, or `approver_roles_read: unreadable (<kind>)`.
+- When readable: `approvers_file_ids_without_role: <n>` with one `approvers_file_id_without_role: <id>` line for each such id (people on the file who hold no role: the residue to prune), then `approver_gains_authority_count: <n>` with one `approver_gains_authority: <id>` line each, and `approver_loses_authority_count: <n>` with one `approver_loses_authority: <id>` line each. These are the ids whose answer changes when the rule goes from `off` to `on`.
+- When not readable: `approvers_file_ids_without_role: unknown (<kind>)` and `transition: incomplete (<kind>)`.
+- `warning: no_approver_evidence`: the approvers file has no ids and the roster gives nobody who can approve or could not be read, so as it stands nobody can approve.
+- `warning: approver_roles_on_unreadable`: `approver_roles` is `on` and the read was not `readable`.
+
+The first-run report (`first-run.txt`) holds the same lines, from the same code.
+
+### 3.4 Activation and rollback of `approver_roles`
+
+Do these steps in this order, for each host that runs a watcher:
+
+1. Install the code on every host first, with the configuration unchanged. Until step 4 the role rule is off: there is no role read and no new warning, and the only change is that the Implement re-arm check honours `approval_excluded_ids`. A config that holds `approver_roles` on a host that still has the old code stops with `config_invalid` (fails closed), which is why this step comes first.
+2. On each host run `superclaude issue-watch check-config --roles`.
+3. Read three things: the line `approver_roles_read: readable (<n> holders)`, the transition report (`approver_gains_authority` and `approver_loses_authority`) and the `approvers_file_id_without_role` lines.
+4. A report other than `readable` blocks activation. Do not set the key. Fix the cause (for the closed words, see section 3.2) and run step 2 again.
+5. The owner reads the report and answers in chat. Only after that answer does the agent set `"approver_roles": "on"` in that host's configuration file. The configuration file is the only record of this; nothing else is created.
+6. Watch `superclaude issue-watch status` and the audit log for `approver_roles_unreadable` warnings and for decision lines whose `approver_detail` is `roles_unreadable`. One such warning per cycle means the roster read is failing; accounts on the approvers file still approve.
+
+**Rollback.** Set `approver_roles` to `"off"` (or remove the key). The next cycle gives the earlier answers; no code is removed.
+
+### 3.5 Accepted gap: a stored plan approval
+
+A plan approval row that is already stored on disk still releases a worker after the person who gave it is demoted, because nothing re-checks the approver at release (`release.py` was not changed). Owner decision 5 of 2026-12-03 declined that re-check, and the owner chose that no issue is filed for this gap. The demotion takes effect for the watcher's approval check, the Implement re-arm check, `stage-status` and `claim-status`, not for the release of a worker from a stored plan row.
+
+### 3.6 Rollout gates and the read-only check of 2026-12-03
+
+The rollout rests on facts about the GitHub list endpoint. Gate U-3 asks whether the watcher's token can list collaborators; gates U-1 and U-2 ask what the filter and a list row mean. On 2026-12-03 the owner allowed one read-only check, and it was run once: two list calls (`permission=maintain`, then `permission=admin`, `affiliation=all`, `per_page=100`, page 1) and one read of the rate-limit endpoint, on the repository `IronbellyOrg/IronClaude`, with the `gh` credential of the host where the check was run (scopes `gist`, `project`, `read:org`, `repo`, `workflow`). Nothing was written to GitHub, and no login or id was recorded. The scope of each result is exactly what is stated here:
+
+| Gate | Status | What was checked on 2026-12-03 |
+|---|---|---|
+| U-3 the token can list | Confirmed once, for that host's `gh` credential only | Both list calls succeeded. A watcher on another host or under another token is not covered. |
+| U-2 the keys of a list row | Observed once, on one organization repository | Each row had `id`, `type`, `role_name` and a `permissions` hash with `admin`, `maintain`, `pull`, `push` and `triage`. `permissions.maintain` was present on every row, so a missing key was not observed (the code still handles it). `type` was `User` on every row. |
+| U-1 meaning of the filter | Observed once, on that repository | The `maintain` read returned 3 rows (1 `admin`, 2 `maintain`), and the single row of the `admin` read was already among them: "maintain and above". One sample. Both reads stay. |
+| U-7 rate limit | Observed | The core limit is 5000 per hour (4782 remaining at that time). |
+| U-4 a personal repository | Open | Not checked. The repository above is owned by an organization. |
+| U-5 the per-user endpoint | Open | Not checked. |
+| U-6 propagation delay after a role change | Open | Not timed. |
+| U-8, U-9 large rosters | Open | Not applicable to that repository (3 holders, one page). |
+| U-10 does `gh api --include` combined with `--jq` print the header block before the filtered body | Open | Not run. If the layout is different the read fails closed with the kind `non_json`. |
+
+Every open gate fails closed in the code: an unexpected answer gives no approval through roles.
+
 ## 4. Label setup
 
 The trigger label must exist in the repository before anyone can apply it. The watcher never creates labels and never writes to GitHub at all, and `/sc:issue` does not create them either. You create it once, by hand (on a host with the automatic path, the first run of section 17 creates it). The approval is not a label: it is the issue field `Approved` set to `Yes` (section 6). These commands are documented here and are not run by the implementation:
@@ -211,7 +295,7 @@ There are two kinds of line to read:
 Compare these with what you expect, for each issue you prepared in section 6:
 
 - An issue you prepared correctly shows `launched` in a dry-run decision line, with the `approver_id` of the approver you used.
-- An issue you prepared wrongly shows the skip reason that names the mistake. It helps to prepare one deliberately wrong issue, for example one approved by an account that is not in the approvers file (which gives `not_approved`), to see that the watcher refuses it.
+- An issue you prepared wrongly shows the skip reason that names the mistake. It helps to prepare one deliberately wrong issue, for example one approved by an account that is neither in the approvers file nor a role holder of section 3.1 (which gives `not_approved`), to see that the watcher refuses it.
 - At most one issue is reported as would-launch per cycle, and the candidates after it are not examined in that cycle. At most 50 would-launch decisions are made in any 24 hours; after that the reason is `day_cap`. A dry run records no launch for an issue, so the same issue may be reported as would-launch again in a later cycle (each report counts toward the day cap); judge by the first.
 - `status` reflects real cycles only. Until the first real cycle, `status` reports no completed cycle and exits 1. That is expected during the shadow run and is not an error.
 
@@ -377,7 +461,7 @@ What to do for each:
 
 ### 10.2 Reason codes
 
-The audit log accepts only the 76 names of `REASON_TABLE` in the package's `audit.py` (the table below lists 75 of them; the other one is `ready_level_none`, described in `issue-watcher-status-pipelines.md` section 14.11); a name outside the table cannot be written. The rows are grouped by exit code and then by the kind of line that carries the reason. Two names, `cycle_complete` and `cycle_crashed`, are [PROPOSAL] names added while the watcher was built; confirm or rename them after the shadow run.
+The audit log accepts only the 77 names of `REASON_TABLE` in the package's `audit.py` (the table below lists 76 of them; the other one is `ready_level_none`, described in `issue-watcher-status-pipelines.md` section 14.11); a name outside the table cannot be written. The rows are grouped by exit code and then by the kind of line that carries the reason. Two names, `cycle_complete` and `cycle_crashed`, are [PROPOSAL] names added while the watcher was built; confirm or rename them after the shadow run.
 
 | Exit | Line | Reason | Meaning |
 |---|---|---|---|
@@ -385,7 +469,7 @@ The audit log accepts only the 76 names of `REASON_TABLE` in the package's `audi
 | 0 | cycle | `disabled_mid_cycle` | `DISABLED` appeared just before the launch; nothing was started |
 | 0 | cycle | `not_enabled` | `enabled` is `false` and this was not a dry run; no external call was made |
 | 0 | cycle | `cycle_complete` [PROPOSAL] | The cycle ran to its end with no stop |
-| 0 | decision, skip | `not_approved` | No approval counts: the label is absent or was removed later, or its latest application was not by a user account in the approvers file |
+| 0 | decision, skip | `not_approved` | No approval counts: the label is absent or was removed later, or its latest application was not by a user account that passes the rule of section 3.1 (in the approvers file, or a maintain or admin role holder when `approver_roles` is `"on"`, and not excluded). When the roster was unreadable, the decision line carries the detail `roles_unreadable` (see the warning `approver_roles_unreadable` below) |
 | 0 | decision, skip | `approval_before_trigger` | The approval is not strictly later than the trigger label |
 | 0 | decision, skip | `approval_before_init` | The approval is at or before the store's creation time (section 5) |
 | 0 | decision, skip | `events_incomplete` | The label history cannot be trusted: two label events in the same second, or no trigger label event found |
@@ -406,7 +490,7 @@ The audit log accepts only the 76 names of `REASON_TABLE` in the package's `audi
 | 0 | decision, skip | `implement_source_unknown` | The issue is in Implement and the watcher has no record of the Status it came from |
 | 0 | decision, skip | `implement_source_invalid` | The issue is in Implement and came from a Status other than Backlog, Ready or In review |
 | 0 | decision, skip | `implement_coordinator_move` | The move to Implement was made by the watcher's own login (an advance marker newer than the last observed Status) |
-| 0 | decision, skip | `implement_mover_unauthorized` | The newest Project Status move was not a move to Implement by a person on the approvers file |
+| 0 | decision, skip | `implement_mover_unauthorized` | The newest Project Status move was not a move to Implement by a person who passes the rule of section 3.1 (the approvers file, or a role holder when `approver_roles` is `"on"`; `approval_excluded_ids` is honoured). When the roster was unreadable, a role-only mover is refused here |
 | 0 | decision, skip | `implement_move_not_newer` | A claimed issue was not re-armed: its move to Implement is not newer than the launch, or than the replay of a lost launch, so it is the move the entry already used. Move the issue out of Implement and back in to re-arm it |
 | 0 | decision, skip | `implement_level_none` | The issue is in Implement and its Pipeline is None |
 | 0 | decision, skip | `retry_due` | A dry run only: an `unknown` entry is due for its one replay; nothing was written or started |
@@ -422,6 +506,7 @@ The audit log accepts only the 76 names of `REASON_TABLE` in the package's `audi
 | 0 | decision, note | `re-approved` | Not a reason: the value of the `note` key, written when the approval event differs from the stored one |
 | 0 | warning | `discovery_count` | 80 or more trigger-labelled issues were found; at 100 the exit is 4 |
 | 0 | warning | `clock_skew` | GitHub's clock and the machine's clock differ by more than 60 seconds |
+| 0 | warning | `approver_roles_unreadable` | `approver_roles` is `"on"` and the role read failed: one line per cycle, with `role_read_kind` (a closed word of section 3.2) and `wait_s` for a rate limit. The cycle goes on; no one is approved through a role. `status` shows the latest one |
 | 0 | warning | `dry_run_shadow_reset` | `dry-run.json` could not be read and was replaced by an empty one |
 | 0 | decision or warning | `operator_reset` | Written by `reset`: a decision line for a reset issue, a warning line for `--rate-limit` |
 | 1 | cycle | `cycle_crashed` [PROPOSAL] | An unexpected exception ended `once`; written to stderr only |
@@ -658,7 +743,7 @@ These rules hold from the moment `enabled` is `true`:
 - **Remove the trigger label from issues that are claimed** (risk R3). The watcher reads at most 100 open trigger-labelled issues assigned to its login and ends exit 4 (`truncated`) at 100, so claimed issues that keep the label eventually stop all dispatch. The `discovery_count` warning appears at 80. The command is shown below the list.
 - **Run one enabled workspace per GitHub login** (OD-8 of the design). The local record cannot see another workspace, so two enabled workspaces on one login could launch the same issue twice. Every audit line carries `host`, so a double enablement shows up as lines from two hosts for one `login`. Every workspace also multiplies the GitHub calls. By the design's proposed figures, one workspace makes 2 calls in an idle cycle (24 an hour, 0.48% of the 5,000-an-hour limit) and at most 37 in a busy one.
 - **Leave an approved issue alone.** Any edit to the title or body, or a comment by someone other than the watcher's login, made at or after the approval time makes the issue `edited_after_approval`, and anyone who can comment can cause that (risk R17). The issue waits until you set the `Approved` field again: clear it, wait a few seconds, and set it to `Yes` as one of the approvers (section 5).
-- **Change the approvers file deliberately.** It is the only list of who can approve. After each edit, run `check-config` and compare the modification time and the count with your notes (section 3; risk R10).
+- **Change the approvers file deliberately.** It is an additional, static list of who can approve; with `approver_roles` `"on"`, the maintain and admin role holders approve as well, and `approval_excluded_ids` overrides both. After each edit, run `check-config` and compare the modification time, the count and, with `--roles`, the transition report with your notes (section 3; risk R10). Removing a person's role takes effect within one cron period plus 240 s, but an id that is still in the file keeps approving until you remove it.
 - **Expect sessions to stay open.** A launched session runs until it ends (risk R7 of the design). The watcher starts at most one session per cycle and at most 50 in 24 hours, so look at the open sessions now and then. Since 2026-11-17 each of those claim sessions ends after its comments at level `none` (the only level that launches while the ship gate is closed) and the coordinator, not the watcher, starts the worker in worktree `issue-<N>` (before that date the claim started a governed agent of its own at the default `worktree` level, superseded). Risk to monitor: the watcher's caps count only its own launches, not the workers a coordinator starts, so the number of open sessions can be higher than the caps suggest (see `docs/designs/issue-pipeline-fu1.md`).
 - **Check `status` regularly.** It lists `stale` entries (section 11) and shows the day cap used.
 
@@ -760,7 +845,7 @@ The design accepts R10 to R18. R19 (this runbook) is proposed and awaits your ac
 
 | Id | Risk | Mitigation or acceptance |
 |---|---|---|
-| R10 | An approver who is demoted, removed or compromised stays valid until you edit the approvers file | `check-config` prints the file's modification time and count; follow-up FU-9; accepted |
+| R10 | An approver who is demoted, removed or compromised stays valid until you edit the approvers file | Closed for role holders (issue 753): with `approver_roles` `"on"`, a demoted person stops approving within one cron period plus 240 s (section 3.2). The remaining residue is a file, generated or hand-written, that still holds a demoted person's id: that id keeps approving until you remove it, as a static id. `check-config --roles` lists the file ids that hold no role (`approvers_file_id_without_role`). The stricter rule is tracked by issue 1138. A stored plan approval row still releases a worker after its approver is demoted (section 3.5; accepted, no issue filed) |
 | R11 | A restored older store allows launches that already happened | Restoring a backup of the store is unsupported |
 | R12 | Two stores on one login (two workspaces) can launch an issue twice | One enabled workspace per login; the `host` key on every audit line; the API cost multiplies by the number of workspaces |
 | R13 | Edits or comments made after the re-read reach the session | The deployment gate and the permission mode recorded per session kind in the live-test record (section 14.1.2) |
@@ -769,7 +854,7 @@ The design accepts R10 to R18. R19 (this runbook) is proposed and awaits your ac
 | R16 | Clock jumps distort the lease, the backoff, the day cap and the ordering, but never the launch count | Accepted; the 300-second tolerance for claim markers and the `clock_skew` warning make a skew visible |
 | R17 | Any commenter can stall an approved issue until it is approved again | Set the `Approved` field again (section 13) |
 | R18 | The integer-only prompt keeps issue text out of the prompt but not out of the session, because the claim reads title, body and comments | The deployment gate, the permission mode recorded per session kind in the live-test record (section 14.1.2; a verdict of `default` still runs allow-listed tools without a prompt), and the rule "unchanged since approval"; accepted |
-| R19 (this runbook) | An approval is trusted by login only: while the owner and the AI helpers share one login (#722) the watcher cannot tell a person's approval from an agent's, whatever the number of approvers (#753) | The `Approved` field is set by hand (section 13), the `approver_is_launch_account` warning of `check-config`, and the verdict of section 14.1.2; proposed, awaits your acceptance |
+| R19 (this runbook) | An approval is trusted by login only: while the owner and the AI helpers share one login (#722) the watcher cannot tell a person's approval from an agent's, whatever the number of approvers (#753) | The `Approved` field is set by hand (section 13), the `warning: approver_is_launch_account (static_list)` or `(role_opt_in)` line of `check-config` (the launch account does not approve through its role unless it is hand-listed or `approval_launch_account_allowed` is `true`), and the verdict of section 14.1.2; proposed, awaits your acceptance |
 
 ### 15.2 When to revisit the design
 
@@ -799,7 +884,7 @@ None of these is built by this work.
 | FU-6 | Per-actor permission checks in the launched session | After #722 gives agents their own login |
 | FU-7 | Track the nine revisit conditions of section 15.2 | Ongoing |
 | FU-8 | Automatic retry with `--retry-launch`: built as W11 (issue 819) behind the gate `AUTO_RETRY_ALLOWED`, which is False; the live test (steps U1 to U12) is still open, so the watcher does not replay yet (section 11.4) | After FU-1 confirms the retry command and a reviewed commit opens the gate |
-| FU-9 | Approver role check, if the collaborator permission endpoint works with a workspace token | When the approver set grows |
+| FU-9 | The role check itself is built (issue 753, section 3). What is left: confirm that the token every watcher host uses can list collaborators (gate U-3 was confirmed once, for one host's `gh` credential on 2026-12-03; section 3.6) | Before `approver_roles` is set to `"on"` on a host (`check-config --roles` reads `readable`) |
 | FU-10 | SLO review with `cycle.slo_numbers` (section 10.5) | After 7 days live |
 | FU-11 | A size bound or pruning rule for finished entries, which are never removed and grow by about 2,200 a year at the day cap | When the store is above 1 MiB |
 | FU-12 | Replace the network-filesystem deny-list for `state_dir` with an allow-list of local filesystem types | When per-host facts are gathered |
@@ -828,11 +913,11 @@ Every item below is run by the owner, except the live test and its record (secti
 
 On a host with the Coder template, nothing in sections 2 to 5 is done by hand. The cron entry runs `superclaude issue-watch run-all` (see `docs/designs/issue-watcher-zero-setup-coder-handoff.md` for the line). For every repository Orca knows, the loop does this:
 
-1. Finds or creates the config `~/.config/superclaude/issue-watch.d/<name>.json` and its approvers file from the defaults file `~/.config/superclaude/issue-watch-defaults.json` (the Project and approvers are read from GitHub).
+1. Finds or creates the config `~/.config/superclaude/issue-watch.d/<name>.json` and its approvers file from the defaults file `~/.config/superclaude/issue-watch-defaults.json` (the Project is read from GitHub, and so is the account id of each fixed approver login of the defaults; the generator makes no read of the repository's roster). The generated config holds `"approver_roles": "on"` and `enabled: false`; the generated approvers file holds the fixed logins' ids without the launch account's id, or one comment line when none is left. People who hold the maintain or admin role are read by the watcher itself in every cycle (section 3.2).
 2. Runs the first-run check (config, trigger label, state, dry run, lock test, restart test). The trigger label is created here and nowhere else. A passing check sets `enabled` to `true`; a failing one leaves it `false` and the reason is in `<state dir>/first-run.txt`.
 3. Before each child it checks the repository's `Coordinator` worktree (path `/home/coder/workspaces/worktrees/<repo>/Coordinator`, `origin` equal to the repository), the trigger label, the `Approved` field and the Project (the repository has one Project, or several with the defaults map naming the configured one; otherwise the reasons are `no_project`, `project_ambiguous` or `project_mismatch`). A repository that fails is skipped with a reason and nothing is created.
 
-To approve an issue, a person in the approvers file sets the issue field `Approved` to `Yes` (not a label) after the owner has set the Status (Research, Spec, Plan, Implement, Debug or Ready) and the Pipeline (a Ready issue needs one: at None nothing starts). The ship gate is open, so every Pipeline level launches; with the gate set back to closed only Pipeline None launches and other levels end with `level_gated`. The observations that were not run are listed in `docs/designs/sc-issue-launch-level-hook.md` section 19.8. The coordinator moves the Status to `In review` when a run succeeds. A coordinator must be running for each repository (session `COORD-<RepoName>`).
+To approve an issue, a person who passes the rule of section 3.1 (in the approvers file, or holding the maintain or admin role) sets the issue field `Approved` to `Yes` (not a label) after the owner has set the Status (Research, Spec, Plan, Implement, Debug or Ready) and the Pipeline (a Ready issue needs one: at None nothing starts). The ship gate is open, so every Pipeline level launches; with the gate set back to closed only Pipeline None launches and other levels end with `level_gated`. The observations that were not run are listed in `docs/designs/sc-issue-launch-level-hook.md` section 19.8. The coordinator moves the Status to `In review` when a run succeeds. A coordinator must be running for each repository (session `COORD-<RepoName>`).
 
 Check a host without changing anything: `superclaude issue-watch run-all --dry-run`. A real sweep (without `--dry-run`) exits 75 when another sweep is running; a dry run takes no lock and never does.
 
diff --git a/docs/designs/issue-watcher-status-pipelines.md b/docs/designs/issue-watcher-status-pipelines.md
index 5de210c81..5d7ecc7d7 100644
--- a/docs/designs/issue-watcher-status-pipelines.md
+++ b/docs/designs/issue-watcher-status-pipelines.md
@@ -167,7 +167,7 @@ Reason for `rearmed`: the marker check of `_examine` (`_hit`, `cycle.py:972` and
 
 When the issue leaves `_examine` (a skip or a stop) before `mark_pending`, only this issue's re-arm effects (the entry, the `rearmed` floor and the `consumed_log` entry) are undone. `next_permitted_at` and every other global field are kept (M-06), so a rate limit after the re-arm is not erased and nothing is stranded. After `rearm` the local variables `e` and `state` (`cycle.py:979` and `:980`) are re-read. All approval, assignment, label and edit checks then run unchanged.
 
-**Actor rule (issue 891 follow-up).** A Project editor who is not an allow-listed approver must not be able to re-arm an already approved issue by moving it to Implement. Before `record.rearm` the watcher therefore reads the issue's `ProjectV2ItemStatusChangedEvent` timeline items (`github.status_events`, one more GraphQL read for each re-armed candidate), keeps only the events of the configured Project (`project_id`), takes the newest by time (a later position in the reply wins a tie) and re-arms only when that event is a move to Implement that was not automated and was made by a `User` whose database id is on the approver allow-list (`predicates.implement_mover_check`). Any other case ends the issue with the closed reason `implement_mover_unauthorized` (a skip, exit 0): no event for the Project, a newest event that is not a move to Implement, a bot or a deleted actor (no database id), an automated move, a non-approver. Nothing is re-armed and the store is not changed. An unreadable or malformed read ends `events_unreadable`. The check runs after the advance-marker check of section 14.6, and a coordinator move is never read this way: the watcher and the coordinator share one `gh` login, so the coordinator's own moves are told apart by the advance marker, not by the actor.
+**Actor rule (issue 891 follow-up).** A Project editor who is not an approver (the approvers file, or a maintain or admin role holder when `approver_roles` is `"on"`; see `docs/designs/issue-watcher-setup.md` section 3.1) must not be able to re-arm an already approved issue by moving it to Implement. Before `record.rearm` the watcher therefore reads the issue's `ProjectV2ItemStatusChangedEvent` timeline items (`github.status_events`, one more GraphQL read for each re-armed candidate), keeps only the events of the configured Project (`project_id`), takes the newest by time (a later position in the reply wins a tie) and re-arms only when that event is a move to Implement that was not automated and was made by a `User` whose database id passes `predicates.verdict` on the cycle's approver snapshot (`predicates.implement_mover_check(events, project_id, snapshot)`; it takes the snapshot, not an approver set, and it now honours `approval_excluded_ids` like the approval check). Any other case ends the issue with the closed reason `implement_mover_unauthorized` (a skip, exit 0): no event for the Project, a newest event that is not a move to Implement, a bot or a deleted actor (no database id), an automated move, an excluded id, a non-approver, and a role-only mover while the roster could not be read (fail closed; nothing is written before `record.rearm`). Nothing is re-armed and the store is not changed. An unreadable or malformed read ends `events_unreadable`. The check runs after the advance-marker check of section 14.6, and a coordinator move is never read this way: the watcher and the coordinator share one `gh` login, so the coordinator's own moves are told apart by the advance marker, not by the actor.
 
 Stated limits of the actor rule:
 
@@ -243,7 +243,7 @@ Decisions and reasons:
 - **D1, Ready acts.** `ALLOWED_STATUSES` gains Ready (last). The claim-time gates (trigger label, `Approved`, assignment, no edit after approval) authorize a run, not the Status. Cost: an assigned, labelled, approved issue sitting in Ready used to be inert and now runs at Worktree, Full and Full Submit.
 - **D2, the prompt.** Its own exact pattern (section 3); `PROMPT_PATTERN` is not loosened; no `none` alternative, so a Ready claim at Pipeline None cannot be built.
 - **D3, leaving Ready.** The coordinator makes the move: when the agent has begun (it writes `stage.md`) the coordinator runs `advance --from Ready --to "In progress"`, the only added pair of `STAGE_MOVES`; only the coordinator writes to a Project. The step is marked in code and docs as the Ready start move. The `In progress` option exists on Project 2 and the template Project 5 (read 2026-12-02 with `gh project field-list`); if a Project lacks it, `advance` returns `refused:status_option_missing`, the run goes on at Ready and no option is created. No other stepwise move happens (the chain is chosen by `/sc:recommend`). `complete` ends the run at In review: `END_STATUS` gains `Ready` and `In progress`, and `complete` takes `began_at`; without it the five stage runs finish exactly as before, with it (`--began-at ready`) only Ready and In progress are moved. `claim-status` prints `In progress`.
-- **D5, Pipelines.** None or empty: `ready_level_none`, a skip with exit 0 and no launch (`audit.REASON_TABLE`, now 76 names). Worktree, Full and Full Submit: the same as `/sc:issue --claim <N> --pipeline <level>` without `--stage`.
+- **D5, Pipelines.** None or empty: `ready_level_none`, a skip with exit 0 and no launch (`audit.REASON_TABLE`, now 77 names). Worktree, Full and Full Submit: the same as `/sc:issue --claim <N> --pipeline <level>` without `--stage`.
 - **D6, Ready is not an Implement source.** `IMPLEMENT_SOURCE_STATUSES` is `("Backlog", "In review")`. Effect on issue 891: an item moved Ready to Implement ends `implement_source_invalid` (the recorded Status is Ready) instead of launching, so a person moves it from Backlog or In review; while a Ready run is going the recorded Status is Ready or In progress, so a mid-run move to Implement re-arms nothing and no `continue.md` reaches the running agent. The tests that listed Ready as a source changed with it (`test_predicates.py`, `test_cycle.py`).
 - **D6b, the stage word.** `handoff-create` needs a stage, so a claim without `--stage` writes the stage of the first step of the final chain: `/sc:research` gives research; `/sc:brainstorm` and `/sc:design` give spec; `/sc:workflow` gives plan; `/sc:implement` and `/task` give implement; `/sc:troubleshoot` gives debug; any other first command gives plan (`refs/claim.md` Wave 5 step 2).
 
diff --git a/docs/designs/issue-watcher-zero-setup-coder-handoff.md b/docs/designs/issue-watcher-zero-setup-coder-handoff.md
index 70a1969cf..edc2f23cf 100644
--- a/docs/designs/issue-watcher-zero-setup-coder-handoff.md
+++ b/docs/designs/issue-watcher-zero-setup-coder-handoff.md
@@ -58,7 +58,7 @@ The approval is the organization issue field `Approved` (single select, option `
 
 ## 7. Credentials
 
-The launch-level guard is text-only, and the launch account is also an approver, so launched agents and workers should hold a token with no issues or projects write, or the watcher should run under a dedicated launch login. Until then the first-run report and `check-config` print `warning: approver_is_launch_account` when the approvers file holds the launch account.
+The launch-level guard is text-only. The launch account does not approve through its maintain or admin role: it approves only when it is hand-listed in the approvers file or the config sets `approval_launch_account_allowed` to `true`. Where it does approve, launched agents and workers should hold a token with no issues or projects write, or the watcher should run under a dedicated launch login. Until then the first-run report and `check-config` print `warning: approver_is_launch_account (static_list)` when the approvers file holds the launch account and `warning: approver_is_launch_account (role_opt_in)` when `approval_launch_account_allowed` is `true`. The generator no longer reads the repository's maintainers: the config it writes holds `"approver_roles": "on"`, and the watcher reads the maintain and admin role holders itself in every cycle, so the watcher's token must be allowed to list the repository's collaborators (the read-only check of 2026-12-03 confirmed this once, for one host's `gh` credential only; `docs/designs/issue-watcher-setup.md` section 3.6).
 
 ## 8. Hosts must install guard version 2
 
diff --git a/docs/designs/issue-watcher.md b/docs/designs/issue-watcher.md
index 501c7338f..c21894b54 100644
--- a/docs/designs/issue-watcher.md
+++ b/docs/designs/issue-watcher.md
@@ -12,7 +12,7 @@
 
 The binding requirements are `.dev/brainstorms/20261107-064825-github-issue-watcher/spec-final.md` (cited below as "spec", with section numbers and FR/NFR ids). `spec-refactor-log.md` in the same folder is context only. This document turns the spec into modules, interfaces, schemas, call contracts and tests. It contains no implementation code: signatures, dataclass field lists, JSON schemas and short pseudo-flow only.
 
-**What is built.** A poller that runs inside one person's Coder workspace. Every 5 minutes (cadence comes from a cron entry that is a follow-up, FU-2) it runs one cycle with that workspace's own `gh` login. A cycle finds issues on IronbellyOrg/IronClaude that are tagged, assigned exactly to the own login, approved by an allow-listed human, unchanged since approval and in one of the Project's allowed Status columns (Research, Spec, Plan, Implement, Debug or Ready; Backlog, In progress, In review and Done never act, and a status added to the board later is blocked until it is added to the allow-list). Implement acts only when the watcher last saw the issue in Backlog or In review (not Ready: Ready is the source of `/sc:recommend`, issue 1057), and a person's move to Implement from one of those Statuses re-arms an issue whose dispatch entry is `claimed` (the daily cap is unchanged and every approval, assignment, label and edit check still runs); see [section 14 of the status-pipelines design](issue-watcher-status-pipelines.md#14-implement-and-stepwise-status-movement-issue-891). This reverses the original issue 331 rule ("Issues must be in Backlog status"), by owner decision of 2026-11-18. For at most one such issue per cycle it starts one ordinary top-level agent session through `orca agent launch` with the prompt `/sc:issue --claim <N>`, after durably recording the dispatch.
+**What is built.** A poller that runs inside one person's Coder workspace. Every 5 minutes (cadence comes from a cron entry that is a follow-up, FU-2) it runs one cycle with that workspace's own `gh` login. A cycle finds issues on IronbellyOrg/IronClaude that are tagged, assigned exactly to the own login, approved by a person who passes the approver rule (the approver rule of section 4.2: on the approvers file or, with `approver_roles` on, a maintain or admin role holder, and not excluded), unchanged since approval and in one of the Project's allowed Status columns (Research, Spec, Plan, Implement, Debug or Ready; Backlog, In progress, In review and Done never act, and a status added to the board later is blocked until it is added to the allow-list). Implement acts only when the watcher last saw the issue in Backlog or In review (not Ready: Ready is the source of `/sc:recommend`, issue 1057), and a person's move to Implement from one of those Statuses re-arms an issue whose dispatch entry is `claimed` (the daily cap is unchanged and every approval, assignment, label and edit check still runs); see [section 14 of the status-pipelines design](issue-watcher-status-pipelines.md#14-implement-and-stepwise-status-movement-issue-891). This reverses the original issue 331 rule ("Issues must be in Backlog status"), by owner decision of 2026-11-18. For at most one such issue per cycle it starts one ordinary top-level agent session through `orca agent launch` with the prompt `/sc:issue --claim <N>`, after durably recording the dispatch.
 
 **Guarantee (spec section 1).** At most one claim session per issue per intact, single dispatch store per login. A restored older backup (R11) or a second store on the same login (R12) breaks it; both are documented residual risks.
 
@@ -40,7 +40,7 @@ The binding requirements are `.dev/brainstorms/20261107-064825-github-issue-watc
 
 **Superseded 2026-11-14: D2 "claim-only" (the owner's Q2 decision, option 3).** The watcher still launches `/sc:issue --claim <N>` with no `--pipeline` value, but the claim command's default level is `worktree`, not "stop at `next-steps.md`". So the claim session assigns the issue, posts two comments, writes its summary files, then creates the Orca worktree `issue-<N>` and starts a second, governed agent that stops at a plan for a person. No code change was made (`--pipeline none` is not added). The owner reversed their own 2026-11-07 decision knowingly; their words: "3 ... Yes, first test session runs with permission checks off ... Amend document re: option 3". The old D2 wording is kept in the table below for history. This change does not alter what the first live test (FU-1) requires.
 
-**Superseded again 2026-11-17 (Plan B, owner decision 6 = B): D2 is `claim-only again, with a coordinator handoff`.** The watcher's claim returns to `--pipeline none`: the prompt is now `/sc:issue --claim <N> --pipeline none` (`launch.build_claim_prompt`; since the zero-setup plan it also carries `--stage <stage>` and the level of the issue's Pipeline, `docs/designs/issue-watcher-status-pipelines.md`), the claim assigns the issue, posts its two comments and writes its summary files, and it creates no worktree and starts no agent. A person-opened coordinator then runs the claim script's worktree step and starts the plan-writing worker with `worker-start --worktree path:<that worktree>`; the poller still never assigns, comments or moves Project items, and it never reads the approval. Guard decision (owner Q34): `no launch-level guard for the one test issue` (G1, written acceptance included); the guard is changed for a bound worker (G2, `docs/designs/issue-pipeline-guard-g2.md`) before any other issue runs through this flow. Two inputs approve the plan, both read by the coordinator through `stage-status`: the approval label (the Status move on the Project item is its visible sign, reported and not required) and an `approved` comment under the comment rules of the issue pipeline (the issue's assignee or a listed approver, never edited, after the latest plan reply). Latency note (owner Q36, accepted): an approval given on GitHub waits until the coordinator's next gate or wake; an approval given in the coordinator session is immediate. Nothing starts while the coordinator is down, so this change merges only with or after the coordinator rules (`WORKER-CONTRACT.md` section 4) and a running coordinator. Separately, the claim command's own text (`src/superclaude/commands/issue.md`) says no governed claim (`worktree` or `full`) is used on a real issue until its hook checks OB-H1 item 1, OB-H2 and OB-H3 have passed, and that OB-H1 item 5 is needed before a claim at any level; those checks are that command's gate, not this design's.
+**Superseded again 2026-11-17 (Plan B, owner decision 6 = B): D2 is `claim-only again, with a coordinator handoff`.** The watcher's claim returns to `--pipeline none`: the prompt is now `/sc:issue --claim <N> --pipeline none` (`launch.build_claim_prompt`; since the zero-setup plan it also carries `--stage <stage>` and the level of the issue's Pipeline, `docs/designs/issue-watcher-status-pipelines.md`), the claim assigns the issue, posts its two comments and writes its summary files, and it creates no worktree and starts no agent. A person-opened coordinator then runs the claim script's worktree step and starts the plan-writing worker with `worker-start --worktree path:<that worktree>`; the poller still never assigns, comments or moves Project items, and it never reads the approval. Guard decision (owner Q34): `no launch-level guard for the one test issue` (G1, written acceptance included); the guard is changed for a bound worker (G2, `docs/designs/issue-pipeline-guard-g2.md`) before any other issue runs through this flow. Two inputs approve the plan, both read by the coordinator through `stage-status`: the approval label (the Status move on the Project item is its visible sign, reported and not required) and an `approved` comment under the comment rules of the issue pipeline (the issue's assignee or a person who passes the approver rule, never edited, after the latest plan reply). Latency note (owner Q36, accepted): an approval given on GitHub waits until the coordinator's next gate or wake; an approval given in the coordinator session is immediate. Nothing starts while the coordinator is down, so this change merges only with or after the coordinator rules (`WORKER-CONTRACT.md` section 4) and a running coordinator. Separately, the claim command's own text (`src/superclaude/commands/issue.md`) says no governed claim (`worktree` or `full`) is used on a real issue until its hook checks OB-H1 item 1, OB-H2 and OB-H3 have passed, and that OB-H1 item 5 is needed before a claim at any level; those checks are that command's gate, not this design's.
 
 | Decision | Consequence in this design | Enforced by |
 |---|---|---|
@@ -140,6 +140,9 @@ JSON, because Python 3.10 has no `tomllib` (`pyproject.toml:16` `requires-python
 | `owner_account_id` | int | no | absent | If present, an `int` (not `bool`) in 1..10^20−1; a mismatch with `gh api user` `.id` is exit 2 `account_id_mismatch` at cycle time |
 | `worktree` | string | yes | none | Absolute path, existing directory (`worktree_invalid`) |
 | `approvers_file` | string | yes | none | Absolute path; file rules below (`approvers_invalid`) |
+| `approval_excluded_ids` | list of int | no | empty | Account ids whose approval never counts; wins over every other source |
+| `approver_roles` | string | no | `"off"` | `"off"` or `"on"`. `"on"`: holders of the maintain or admin role approve, and the approvers file may hold no ids |
+| `approval_launch_account_allowed` | bool | no | `false` | `true` lets the launch account approve through its role |
 | `state_dir` | string | no | `${XDG_STATE_HOME:-$HOME/.local/state}/superclaude/issue-watch/` | Absolute after expansion; not on a deny-listed filesystem (`state_dir_unwritable` is exit 6 only when writing fails; a network FS is exit 2 `config_invalid`) |
 
 Unknown keys are rejected (exit 2), so a typo such as `enable` cannot silently leave the poller on its default. Timeouts, caps and the lease are module constants, not config (section 14): the spec makes them [PROPOSAL] values for the owner to confirm after the shadow run, not operator knobs.
@@ -152,9 +155,11 @@ Unknown keys are rejected (exit 2), so a typo such as `enable` cannot silently l
 | Owned by the effective UID | `st_uid == os.geteuid()` |
 | Not group- or other-writable | `st_mode & (stat.S_IWGRP \| stat.S_IWOTH) == 0` |
 | Content | One ID per line matching `^[1-9][0-9]{0,19}$`; lines that are blank or start with `#` are ignored; any other line makes the file invalid |
-| Non-empty | At least one ID after filtering; duplicates collapse into a `frozenset[int]` |
+| Non-empty | At least one ID after filtering, unless `approver_roles` is `"on"`, when a file with no ID is valid (`validate_approvers(path, allow_empty=...)`; the validator refuses an empty file only when the key is off); duplicates collapse into a `frozenset[int]` |
 
-`check-config` prints the file's mtime (UTC ISO 8601) and the entry count (R10), and nothing else about its content.
+**Approver rule (issue 753).** The approvers file is no longer the only list of who can approve. `predicates.verdict(snapshot, actor_id)` is the one membership function, used by `approval_of`, `implement_mover_check`, the `stage-status` plan-approval route and `claim-status`. In order: an id that is not a positive integer is `invalid_actor`; an id in `approval_excluded_ids` is refused (`excluded`; exclusions win over every other source); an id in the approvers file is allowed (source `static`); the launch account is refused (`launch_account`) unless `approval_launch_account_allowed` is true; with `approver_roles` `"on"` an id in the snapshot's role holders is allowed (source `role`), and a snapshot that could not be read refuses with `roles_unreadable` (fail closed); every other id is `not_member`. The snapshot (`ApproverSnapshot`, built by `github.approver_snapshot`) is read once per watcher cycle and once per verb run and held in memory only. It is two `gh api` list calls of `repos/<owner>/<name>/collaborators`, one for each of `permission=maintain` and `permission=admin` (`-F affiliation=all -F per_page=100`, paged; `argv_role_holders`), so the staleness bound is one cron period plus the 240 s cycle deadline and the cost is 2 extra calls per cycle, at most 10. The operator view of this rule is `docs/designs/issue-watcher-setup.md` section 3.
+
+`check-config` prints the file's mtime (UTC ISO 8601), then the lines of `cycle.roster_report`: the entry count (`approvers_file static_ids: <n>`), `approver_roles: off|on`, the launch-account line and, with `--roles` or when the key is on, the role read and the transition report (setup runbook section 3.3). It prints no ID from the file except in the lines `approvers_file_id_without_role`, `approver_gains_authority` and `approver_loses_authority`.
 
 ### 4.3 Exit codes (spec section 8)
 
@@ -224,7 +229,7 @@ Unknown keys are rejected (exit 2), so a typo such as `enable` cannot silently l
 |---|---|---|
 | `runner.py` | `CommandResult` dataclass; `Runner` Protocol; `SubprocessRunner.run(argv, timeout)` which rejects a `str` argv with `TypeError`, runs `subprocess.run(list, shell=False, capture_output=True, text=True, timeout=t, stdin=DEVNULL)`, truncates stderr to 500 bytes (T11), and maps `TimeoutExpired` to `CommandResult(timed_out=True)` and `OSError` to `CommandResult(spawn_error=...)` | Parse JSON; know about `gh` |
 | `github.py` | Builds every `gh` argv from module constants (section 8); runs it through the runner with a timeout supplied by the cycle; parses JSON; follows paging; classifies replies into `ok`, `timeout`, `non_json`, `auth_failed`, `scope_missing`, `rate_limited`, `transient` (5xx), `failed`; counts calls against the per-cycle `CallBudget` | Decide eligibility; write state; read title, body or comment text |
-| `predicates.py` | Frozen dataclasses (`Login`, `DiscoveredIssue`, `LabelEvent`, `IssueSnapshot`, `ProjectItem`, `MarkerEvidence`, `EditEvidence`); pure functions for each Section 3 definition; `CLAIM_MARKER`; `is_intended_owner`; `approval_of(events, ...) -> ApprovalResult`; `eligibility_order(...)` | Any I/O or clock read; every time is a parameter |
+| `predicates.py` | Frozen dataclasses (`Login`, `DiscoveredIssue`, `LabelEvent`, `IssueSnapshot`, `ProjectItem`, `MarkerEvidence`, `EditEvidence`); pure functions for each Section 3 definition; `CLAIM_MARKER`; `is_intended_owner`; `approval_of(events, ..., snapshot=...) -> ApprovalResult` (takes an `ApproverSnapshot`, not an approver set), `implement_mover_check(events, project_id, snapshot)` (same), `verdict(snapshot, actor_id)` (the one membership function) and the membership types; `eligibility_order(...)` | Any I/O or clock read; every time is a parameter |
 | `record.py` | `Store` Protocol; `FileStore` (load, validate, migrate, save); `Lock` (open with `O_NOFOLLOW`, `flock`, inode check); `Entry` and `StoreDoc` dataclasses; one function per section 7 transition row; `sweep(store, now)`; `day_cap_count(store, now)`; `disabled_present(state_dir)`; `init_state(state_dir, now)` | Run commands; read the wall clock |
 | `launch.py` | `ORCA_AGENT` constant; `build_claim_prompt(n)`; `find_orca(runner, which)`; `parse_origin(url)`; `check_origin(runner, worktree, timeout)`; `Launcher` Protocol; `OrcaLauncher.launch(...) -> LaunchOutcome` | Write state (it returns an outcome; the cycle writes) |
 | `audit.py` | `AuditLog.append(line)` (one `os.write` on an `O_APPEND` fd), `AuditLog.rotate_if_needed()` (called only by a lock holder), `AuditLog.read_tail(budget_bytes) -> AuditTail` (a read-only, lock-free tail reader over `audit.jsonl` and `audit.jsonl.1`, bounded by `STATUS_TAIL_BYTES`), `stderr_fallback(line)`; the `REASONS` frozenset with kind and exit per reason; line builders `cycle_line(...)`, `decision_line(...)`, `warning_line(...)` | Contain issue text (the builders accept only typed scalar fields) |
@@ -666,7 +671,7 @@ The worst case is therefore 120 s of reads, then a 120 s launch, ending at 240 s
 | # | Control in this design | Where | Test |
 |---|---|---|---|
 | T1 | Prompt from `build_claim_prompt(n)` only; G2 to G7 project no text; marker is a jq boolean | `launch.py`, `github.py` constants | `test_security_invariants.py::test_prompt_regex_property`, `test_no_text.py` |
-| T2 | Latest `labeled` approval event; `actor_id` in the approvers set; later `unlabeled` voids it | `predicates.approval_of` | `test_predicates.py` (outsider relabel, unlabel after approval) |
+| T2 | Latest `labeled` approval event; the actor passes `predicates.verdict` on the cycle's snapshot (approvers file, or role holder with `approver_roles` on, exclusions win); later `unlabeled` voids it | `predicates.approval_of` | `test_predicates.py` (outsider relabel, unlabel after approval) |
 | T3 | `actor_type == "User"` and login not ending `[bot]` | `predicates.approval_of` | `test_predicates.py` (Bot type, `x[bot]` login) |
 | T4 | Body, non-own comments and `renamed` events all older than the approval | `predicates.unchanged_since(approval, edits, events)` | `test_predicates.py` (edit 1 s after approval skips) |
 | T5 | `REPO` constant; literal repository in GraphQL constants | `github.py` | argv scan: no `SuperClaude-Org`, no `{owner}` (NFR-003) |
@@ -677,7 +682,7 @@ The worst case is therefore 120 s of reads, then a 120 s launch, ending at 240 s
 | T10 | Deployment gate; no permission flag in the argv; the mode itself is the recorded verdict per session kind (runbook section 14.1.2) | runbook | launch argv equality test (12 elements, no extra flag) |
 | T11 | Closed audit schema; stderr capped at 500 bytes and kept out of audit lines | `runner.py`, `audit.py` | `test_no_text.py` with a `PWNED-TITLE` stderr |
 | T12 | `max_candidates`, call cap, day cap, exit 4 at 100 | `cycle.py`, `record.py` | `test_cycle.py` budget and acceptance tests |
-| T13 | `lstat`, `S_ISREG`, `st_uid`, mode `& 0o022 == 0`, line regex, at least one ID | `cycle.validate_approvers` | `test_cycle.py` (0664, empty, foreign owner, login line, symlink) |
+| T13 | `lstat`, `S_ISREG`, `st_uid`, mode `& 0o022 == 0`, line regex, at least one ID (none is allowed when `approver_roles` is `"on"`) | `cycle.validate_approvers` | `test_cycle.py` (0664, empty, foreign owner, login line, symlink) |
 | T14, T15 | none in v1 (residual) | n/a | n/a |
 | T16 | runbook step 10 | `docs/designs/issue-watcher-setup.md` | none (procedure) |
 | T17 | `orca-cli` topic required; non-dict topics rejected | `launch.find_orca` | `test_find_orca_parity.py` (screen-reader stub answering non-JSON) |
@@ -717,7 +722,7 @@ One JSON object per line, written with one `os.write` on an `O_WRONLY | O_APPEND
 | `cycle_id` | yes | yes | yes | `uuid4().hex` |
 | `dry_run` | yes | yes | yes | bool |
 | `exit` | yes | no | no | int |
-| `reason` | yes | yes | yes | enum (`audit.REASON_TABLE`, 76 names) |
+| `reason` | yes | yes | yes | enum (`audit.REASON_TABLE`, 77 names) |
 | `gh_calls`, `duration_ms` | yes | no | no | int |
 | `issue` | no | yes | optional | int |
 | `state` | no | yes, when an entry was written | no | enum |
@@ -883,7 +888,7 @@ The implementer records each UNVERIFIED answer in the matching `_assumed_shape`
 | FU-6 | Per-actor permission checks in launched sessions | after #722 gives agents their own login |
 | FU-7 | Revisit D1 and D2 (D2 was revised twice: 2026-11-14 claim at its default level, then 2026-11-17 claim-only again, with a coordinator handoff) | spec section 2 conditions |
 | FU-8 | Automatic `--retry-launch`: built as W11 (issue 819, T-14 and T-15), behind `launch.AUTO_RETRY_ALLOWED`, which is False; the live test steps U1 to U12 have not been run | C20 argv confirmed in FU-1; the gate opens only by a reviewed commit after the live test |
-| FU-9 | Approver role check (T14) | approver set grows |
+| FU-9 | The role check is built (issue 753; T14). What is left: confirm that the token of every watcher host can list collaborators (gate U-3 was confirmed once, for one host's `gh` credential, on 2026-12-03; `docs/designs/issue-watcher-setup.md` section 3.6) | before `approver_roles` is set to `"on"` on a host |
 | FU-10 | SLO review with `slo_numbers` | after 7 days live |
 | FU-11 | Tombstone bound for `entries` | store above 1 MiB |
 | FU-12 | Local-filesystem allow-list for `state_dir` | per-host facts gathered |
@@ -969,7 +974,7 @@ This section records what the zero-setup work added. The per-status commands, th
 
 ### 19.2 Configuration folder, defaults file, generator and first run
 
-Each repository has its own file `~/.config/superclaude/issue-watch.d/<name>.json` and its own approvers file beside it. The central defaults file `~/.config/superclaude/issue-watch-defaults.json` (module `defaults.py`; built-in values apply when it is absent) holds the approver logins, the trigger label, the `Approved` field name and option, the allowed owner and a map of repository to Project id. The generator (`generate.py`) writes a missing config from reads only (launch account, the one Project, approvers), mode 600, with `enabled: false`; a file that exists is never overwritten. The first-run check (`first_run.py`) enables the config only after six steps pass in order: config, label, state, dry run, lock test (a second cycle ends 75 while the lock is held) and restart test (the state reloads and `dispatch.json` is unchanged). Its report is `<state dir>/first-run.txt`. The config has a `repo` key (strict `owner/name`); every GitHub read and the coordinator's `stage-status --repo` use it, so a repository other than IronClaude is read as itself.
+Each repository has its own file `~/.config/superclaude/issue-watch.d/<name>.json` and its own approvers file beside it. The central defaults file `~/.config/superclaude/issue-watch-defaults.json` (module `defaults.py`; built-in values apply when it is absent) holds the approver logins, the trigger label, the `Approved` field name and option, the allowed owner and a map of repository to Project id. The generator (`generate.py`) writes a missing config from reads only (launch account, the one Project, and the account id of each fixed approver login of the defaults; it makes no read of the repository's roster), mode 600, with `enabled: false` and `"approver_roles": "on"` (the watcher reads the role holders itself in every cycle). Its approvers file holds the ids of the fixed logins without the launch account's id, or one comment line when none is left; a file that exists is never overwritten. The first-run check (`first_run.py`) enables the config only after six steps pass in order: config, label, state, dry run, lock test (a second cycle ends 75 while the lock is held) and restart test (the state reloads and `dispatch.json` is unchanged). Its report is `<state dir>/first-run.txt`. The config has a `repo` key (strict `owner/name`); every GitHub read and the coordinator's `stage-status --repo` use it, so a repository other than IronClaude is read as itself.
 
 ### 19.3 Writers
 
@@ -977,7 +982,7 @@ Only two modules may write to GitHub: `issue_pipeline/complete.py` (the completi
 
 ### 19.4 The `Approved` issue field is the approval (R35)
 
-The approval is the organization issue field `Approved` set to `Yes`, not a label. The watcher reads the issue's field-change events, turns each into a label-style event with the pseudo label `issue-field:Approved`, and runs the existing approval logic on it. Only a person in the approvers file counts. The event id is the event time in whole epoch seconds, so two approval events on one issue within one second share an id. The old label `issue-watch:approved` is no longer read.
+The approval is the organization issue field `Approved` set to `Yes`, not a label. The watcher reads the issue's field-change events, turns each into a label-style event with the pseudo label `issue-field:Approved`, and runs the existing approval logic on it. Only a person who passes the approver rule of section 4.2 counts: someone on the approvers file or, with `approver_roles` `"on"`, someone who holds the maintain or admin role, and never an id in `approval_excluded_ids`. The launch account does not count through its role unless it is hand-listed in the approvers file or `approval_launch_account_allowed` is true. The event id is the event time in whole epoch seconds, so two approval events on one issue within one second share an id. The old label `issue-watch:approved` is no longer read.
 
 ### 19.5 Approval-void rule and the Task 4 observation
 
@@ -994,7 +999,12 @@ The ship gate is the constant `GOVERNED_LEVELS_ALLOWED` in `launch.py`, one bool
 | Word | Meaning |
 |---|---|
 | `level_gated` | The issue's Pipeline asks for a level above None while the ship gate is closed (`GOVERNED_LEVELS_ALLOWED` set back to `False`; it is `True` as committed, so this word does not occur now); nothing launched. |
-| `warning: approver_is_launch_account` | The approvers file lists the account the watcher launches with, so that account could approve its own issue; printed by `check-config` and in `first-run.txt`; a warning only. |
+| `warning: approver_is_launch_account (static_list)` | The approvers file lists the account the watcher launches with, so that account could approve its own issue; printed by `check-config` and in `first-run.txt`; a warning only. |
+| `warning: approver_is_launch_account (role_opt_in)` | `approval_launch_account_allowed` is true, so the launch account approves through its role; printed with the same lines; a warning only. Neither form is printed when the launch account is in `approval_excluded_ids`. |
+| `launch_account: unknown`, `warning: owner_account_id_unset` | `owner_account_id` is not set, so the check cannot name the launch account (the second line only when `approver_roles` is on). |
+| `approver_roles_read: readable (<n> holders)`, `approver_roles_read: token cannot list`, `approver_roles_read: unreadable (<kind>)` | The result of the role read of `check-config --roles` (or of `check-config` with `approver_roles` on). The transition lines `approvers_file_ids_without_role`, `approver_gains_authority` and `approver_loses_authority` follow a readable read; `transition: incomplete (<kind>)` follows any other. |
+| `warning: no_approver_evidence`, `warning: approver_roles_on_unreadable` | Nobody can be shown to be able to approve (no ids on the file, and the roster gives nobody or could not be read); the key is on and the roster was not readable. |
+| `approver_roles_unreadable` (audit warning) | One line per cycle when the key is on and the role read failed, with `role_read_kind` and, for a rate limit, `wait_s`. The cycle does not stop; role-only approvals are refused. `status` shows the latest (`approver_roles_warning`). |
 | `status_moved_by_person` | `complete` found the Status already moved by someone else, left it alone and only commented. |
 | `refused:bad_outcome`, `bad_issue`, `bad_project_id`, `bad_repo`, `bad_run`, `bad_summary` | `complete` was given an invalid argument and wrote nothing. |
 | `refused:project_missing`, `project_ambiguous`, `status_option_missing` | The Project, or its `In review` option, could not be found exactly once; nothing was changed. |

Codegraph context: index_state=fresh checked_at=2026-12-03T14:47:32Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-753 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-753
call codegraph only when index_state: fresh, never to widen scope
Q2b: docs-only task, no symbol changed. Dependents outside the touched set: docs/designs/issue-pipeline-fu1.md line 60 still says "APPROVER-RULE: approvers file only" (dated decision record, not in the task's file list); tests pinning the four documents passed in the filtered run (5391 passed). The full-suite failures (tests/audit mirror parity, tests/cli/eval, tests/cli/test_verify_sync_hooks.py) come from missing .claude/ mirrors in this worktree (FileNotFoundError on .claude/agents/rf-qa-qualitative.md), not from this task.

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
