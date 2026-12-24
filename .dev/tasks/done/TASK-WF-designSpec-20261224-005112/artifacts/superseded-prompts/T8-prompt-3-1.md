09ed43e794633866aab6aa667e4bf81b7712edc1
Review one task for spec compliance.

Task brief: ## Task 8: Rewrite the approver and eligibility parts of the setup guide and its upgrade runbook

Depends on: Task 6, Task 7

Update `docs/designs/issue-watcher-setup.md` as `./source.md` section 6 says: sections 0.1, 2, 3 to 3.3, 3.7, 3.8 and the reason and exit codes. The facts for the new section 3.8 are in `.dev/brainstorms/20261223-191039-issue-1715-watcher-no-project-file/merged-requirements.md`, headings "Migration order", "Answers to the ten questions" (questions 4, 6 and 8) and "Risks and unverified points".

Covers: REQ-1715003, REQ-1715004

Acceptance criteria:
- T8.AC1: The guide states who is eligible: a repository of `IronbellyOrg` or `IronbellyGroup` (a computer may narrow this and never widen it; personal repositories, other organizations and forks held outside the two are refused; the owner is read from the local `origin`, so a transfer that leaves the old owner there is not detected (R1:F6)), with the `Approved` field, one Project or one named in the defaults file, an Orca record, a Coordinator worktree and write access. It states that eligible projects switch themselves on after a passing first run.
- T8.AC2: It states that everyone GitHub reports as maintain or admin can approve, including through a team or the organization; that the account the watcher runs as can approve through its own role unless `approval_launch_account_allowed` is false; that a separate agent account gets write access only or goes in `approval_excluded_ids`; and the accepted risk that agents sharing the owner's login can approve.
- T8.AC3: It holds a table of what a local edit can and cannot do, including that a hand-added `approvers_file` still adds approvers.
- T8.AC4: It says what happens when GitHub cannot be read: during setup, during a cycle with roles only, and during a cycle with a list.
- T8.AC5: Section 3.8 gives the migration of the three existing list files in order, with each gate: name the computers and allow one watcher per login; take a baseline with `check-config --roles` and `run-all --dry-run` that records each computer's `allowed_owners` (R1:F5); settle each listed id without a role; upgrade every computer, require `run-all --dry-run` to exit 0 after each upgrade (R1:F5) and check each enabled config for `no_approver_evidence`; the owner confirms the written list of computers before the lists are deleted. It gives the way back to the old version and says it works only while the lists exist.
- T8.AC6: No sentence in the guide tells a reader to add a list file to IronClaude or an owner to `allowed_owners` beyond the two, and the guide no longer names the skip reasons `no_approvers_in_repo` or `approvers_read_failed` as current.

Explicit task instruction (added by the coordinator at plan approval):
"In the setup guide say plainly that after the upgrade eligible IronbellyGroup projects start by themselves too, and that a listed approver without the maintain or admin role stops being an approver on that computer at once, so the roles are checked before the first upgrade."
Global constraints: ## Constraints

- This plan is pull request 1 only. Do not delete, edit or move anything in `.github/issue-watch-approvers/`, `.github/CODEOWNERS`, `tests/issue_watch/test_approvers_repo_files.py`, `scripts/staging_parity.py`, the `release-pieces.json` data file, or the list reader (`github.read_approvers_source`, the saved copy `approvers-cache.json`). Deleting the three approver list files and then the reader are later pull requests with their own plans, after people have upgraded every computer.
- The pull request refers to issue 1715 without closing it: removing the existing entries, half of the fourth acceptance criterion, stays open until the later pull requests.
- Add no per-project file or entry anywhere in this repository. The two organization names are the only names added.
- Add no new setting, GitHub call, permission, saved file or audit reason. Do not change `predicates.verdict`. Keep the audit words `approvers_commit`, `approvers_age_s` and `approvers_stale`.
- Unreadable data approves nobody.
- The owner accepted on 2026-12-24 that this work touches files outside the issue's allowed paths and passes 600 changed lines.
- Tests make no live GitHub call. Extend existing test files; add none.
- In the task text, "the retired source" means an `approvers_source` whose repository is `IronbellyOrg/IronClaude` (compared ignoring case) and whose branch is exactly `integration`. "Roles only" means a loaded config with neither a local `approvers_file` nor an `approvers_source`. Paths given without a folder are under `src/superclaude/cli/issue_watch/`.
Start sha: 09ed43e794633866aab6aa667e4bf81b7712edc1
Diff against the start snapshot: 
diff --git a/docs/designs/issue-watcher-setup.md b/docs/designs/issue-watcher-setup.md
index 85de2180b..56b205e37 100644
--- a/docs/designs/issue-watcher-setup.md
+++ b/docs/designs/issue-watcher-setup.md
@@ -2,7 +2,7 @@
 
 ## 0. Purpose and status
 
-This runbook is for the owner of the issue watcher. On a host built from the Coder template the watcher sets each repository up on its own: the cron entry runs `superclaude issue-watch run-all`, which creates the repository's configuration file (its approvers list is a file in the IronClaude repo, named by `approvers_source`; no local approvers file is written), runs the first-run check (`src/superclaude/cli/issue_watch/first_run.py`, which writes `<state dir>/first-run.txt` and sets `enabled` to `true` when every step passes) and then starts one `once` child per enabled repository. Section 0.1 lists those steps and says how to switch a repository on and off. The hand steps of sections 2 to 7 are the fallback: use them on a host without the template, or to set up one repository yourself. The design is [issue-watcher.md](issue-watcher.md).
+This runbook is for the owner of the issue watcher. On a host built from the Coder template the watcher sets each repository up on its own: the cron entry runs `superclaude issue-watch run-all`, which creates the repository's configuration file (it holds no approvers list: the people with the maintain or admin role on the repository approve), runs the first-run check (`src/superclaude/cli/issue_watch/first_run.py`, which writes `<state dir>/first-run.txt` and sets `enabled` to `true` when every step passes) and then starts one `once` child per enabled repository. Section 0.1 lists those steps and says how to switch a repository on and off. The hand steps of sections 2 to 7 are the fallback: use them on a host without the template, or to set up one repository yourself. The design is [issue-watcher.md](issue-watcher.md).
 
 Switching on is automatic after the first-run check. One check stays yours: the live-test record `docs/designs/issue-watcher-live-test.md` (section 8.5), which you read once before the first real cycle (owner decision of 2026-11-18, `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` lines 106 and 107, kept for issue 823 on 2026-12-04). The agent that runs the live test (follow-up FU-1, section 14) writes the record during FU-1 from what it observed, you give your go in chat, and the implementation does not write it. This is an owner check and not a gate that the code enforces: the first-run check does not read the record.
 
@@ -10,13 +10,21 @@ Sections 0 and 9 are enough to switch a repository on and off. Sections 1 to 7 c
 
 ### 0.1 The automatic path
 
-On a host with the Coder template, nothing in sections 2 to 5 is done by hand. The cron entry runs `superclaude issue-watch run-all` (see `docs/designs/issue-watcher-zero-setup-coder-handoff.md` for the line). For every repository Orca knows, the loop does this:
+On a host with the Coder template, nothing in sections 2 to 5 is done by hand. The cron entry runs `superclaude issue-watch run-all` (see `docs/designs/issue-watcher-zero-setup-coder-handoff.md` for the line). **Which projects are eligible.** Nothing is added to the IronClaude repository for a project. A project is eligible when all of these hold:
 
-1. Finds or creates the config `~/.config/superclaude/issue-watch.d/<name>.json` (the Project is read from GitHub; the generator makes no read of the repository's roster). It writes no approvers file: the config holds `approvers_source` (repo `IronbellyOrg/IronClaude`, branch `integration`, path `.github/issue-watch-approvers/<name>.txt`), and the generator reads that list file once, only to check it. When the file is absent on the branch the repository is skipped with `no_approvers_in_repo`; when the read fails or the text is not a valid list it is skipped with `approvers_read_failed`. A leftover local `<name>-approvers.txt` no longer blocks generation and is never read (the old skip reason `approvers_file_exists`, and `approver_read_failed`, are gone). The `approver_logins` key of the defaults file is still accepted but generation no longer uses it. The generated config holds `"approver_roles": "on"` and `enabled: false`. People who hold the maintain or admin role are read by the watcher itself in every cycle (section 3.2), and the list is read in every cycle (section 3.7).
-2. Runs the first-run check (config, trigger label, state, dry run, lock test, restart test). The trigger label is created here and nowhere else. A passing check sets `enabled` to `true`; a failing one leaves it `false` and the reason is in `<state dir>/first-run.txt`. A config that is already `enabled` is left alone and runs no check.
+- Its owner is `IronbellyOrg` or `IronbellyGroup`. A computer may narrow this with `allowed_owners` in `~/.config/superclaude/issue-watch-defaults.json` and can never widen it: naming any other owner there is `config_invalid`. Personal repositories, other organizations and forks held outside the two are refused, with the reason `foreign_owner` (in a config file, `config_invalid`). The owner is read from the local checkout's `origin`, so a repository that was transferred while its `origin` still names the old owner is not detected.
+- The organization has the `Approved` issue field, and the repository has one Project, or one of several named in the defaults file.
+- Orca has a record of the checkout (one that is not under `/tmp`), the `Coordinator` worktree exists, and the watcher's login has write access or more (GitHub lists role holders only to such a login).
+
+Eligible projects switch themselves on after a passing first run; nobody has to list them. **This includes `IronbellyGroup` projects: after the upgrade, every eligible one on the computer starts by itself too** (unless that computer's `allowed_owners` leaves the organization out).
+
+For every repository Orca knows, the loop does this:
+
+1. Finds or creates the config `~/.config/superclaude/issue-watch.d/<name>.json` (two reads: the launch account and the Project; the generator makes no read of the repository's roster and reads no list). The generated config holds `"approver_roles": "on"`, `"approval_launch_account_allowed": true`, `enabled: false` and neither `approvers_file` nor `approvers_source`: the maintain and admin role holders are read by the watcher itself in every cycle (section 3.2). The `approver_logins` key of the defaults file is still accepted but generation does not use it. A config generated this way never reads a leftover local `<name>-approvers.txt`. An existing config is never rewritten, so one that names a local file in `approvers_file` goes on reading it.
+2. Runs the first-run check (config, approvers, trigger label, state, dry run, lock test, restart test). The `approvers` step fails when no one can be shown to be an approver: with the reason `approvers_unreadable` when the role list could not be read, else `no_approver_evidence`. A local list with a usable id passes the step even when the role read fails. After a failed `approvers` step no label is created. The trigger label is created here and nowhere else. A passing check sets `enabled` to `true`; a failing one leaves it `false` and the reason is in `<state dir>/first-run.txt`. A config that is already `enabled` is left alone and runs no check.
 3. Before each child it checks the repository's `Coordinator` worktree (path `/home/coder/workspaces/worktrees/<repo>/Coordinator`, `origin` equal to the repository), the trigger label, the `Approved` field and the Project (the repository has one Project, or several with the defaults map naming the configured one; otherwise the reasons are `no_project`, `project_ambiguous` or `project_mismatch`). A repository that fails is skipped with a reason and nothing is created.
 
-To approve an issue, a person who passes the rule of section 3.1 (on the approvers list, or holding the maintain or admin role) sets the issue field `Approved` to `Yes` (not a label) after the owner has set the Status (Research, Spec, Plan, Implement, Debug or Ready) and the Pipeline (a Ready issue needs one: at None nothing starts). The ship gate is open, so every Pipeline level launches; with the gate set back to closed only Pipeline None launches and other levels end with `level_gated`. The observations that were not run are listed in `docs/designs/sc-issue-launch-level-hook.md` section 19.8. The coordinator moves the Status to `In review` when a run succeeds. A coordinator must be running for each repository (session `COORD-<RepoName>`).
+To approve an issue, a person who passes the rule of section 3.1 (holding the maintain or admin role while `approver_roles` is `"on"`, or on a list that the config reads) sets the issue field `Approved` to `Yes` (not a label) after the owner has set the Status (Research, Spec, Plan, Implement, Debug or Ready) and the Pipeline (a Ready issue needs one: at None nothing starts). The ship gate is open, so every Pipeline level launches; with the gate set back to closed only Pipeline None launches and other levels end with `level_gated`. The observations that were not run are listed in `docs/designs/sc-issue-launch-level-hook.md` section 19.8. The coordinator moves the Status to `In review` when a run succeeds. A coordinator must be running for each repository (session `COORD-<RepoName>`).
 
 Check a host without changing anything: `superclaude issue-watch run-all --dry-run`. It lists each repository and what the sweep would do (`would_generate`, `would_run`, or `skipped` with a reason) and writes no configuration and no `first-run.txt`. A real sweep (without `--dry-run`) exits 75 when another sweep is running; a dry run takes no lock and never does.
 
@@ -91,7 +99,7 @@ It lists seven commands: `check-config`, `init-state`, `once`, `reset`, `run-all
 superclaude issue-watch check-config
 ```
 
-It writes nothing. Exit 0 means the configuration, the worktree directory and the approvers file are valid; it prints `configuration is valid`, the state directory, the approvers file's modification time (in source mode the three source lines of section 3.3 instead) and then the approver lines of section 3.3 (the number of ids in the file, the `approver_roles` setting and the launch-account line). `check-config --roles` also reads the repository's roster of people who hold the maintain or admin role (section 3.2). A failure is a one-line reason on stderr and exit 2, or exit 3 (`approvers_unreadable`) in source mode when the list cannot be read. On a hand setup the configuration file and the approvers file do not exist yet, so come back to this step at the end of section 3.
+It writes nothing. Exit 0 means the configuration, the worktree directory and any approvers list are valid; it prints `configuration is valid`, the state directory, for a local list its modification time (in source mode the three source lines of section 3.3 instead; with no list, neither) and then the approver lines of section 3.3. `check-config --roles` also reads the repository's roster of people who hold the maintain or admin role (section 3.2). A failure is a one-line reason on stderr and exit 2, or exit 3 (`approvers_unreadable`) in source mode when the list cannot be read. On a hand setup the configuration file and the approvers file do not exist yet, so come back to this step at the end of section 3.
 
 ## 2. The configuration file
 
@@ -123,25 +131,30 @@ Replace every placeholder value. The fields:
 | `project_id` | yes | none | `PVT_` followed by 1 to 64 letters, digits, `_` or `-` |
 | `owner_account_id` | no | absent | A whole number from 1 up to 10^20 minus 1. When present, a cycle whose logged-in account has another id exits 2 with `account_id_mismatch` |
 | `worktree` | yes | none | An absolute path to an existing directory |
-| `approvers_file` | one of the two | none | An absolute path to the local file of section 3 (file mode). Give exactly one of `approvers_file` and `approvers_source`; both, or neither, is `config_invalid` |
-| `approvers_source` | one of the two | none | An object with exactly the keys `repo` (`owner/name`), `branch` (a plain branch name, not starting with `refs/` or a dash, no `..`, `*`, `~` or space) and `path` (a relative file path that starts with `.github/issue-watch-approvers/` and ends with `.txt`): the approvers list is read from that file on that branch of that repository, once per cycle (source mode, section 3.7). The generated configs of section 17 use `{"repo": "IronbellyOrg/IronClaude", "branch": "integration", "path": ".github/issue-watch-approvers/<name>.txt"}` |
+| `approvers_file` | when `approver_roles` is off and there is no `approvers_source` | none | An absolute path to the local file of section 3 (file mode). Never give both `approvers_file` and `approvers_source`. With `approver_roles` `"on"` a config may give neither: only the role holders approve. With roles off, neither is `config_invalid` |
+| `approvers_source` | no | none | Retired. The only value the loader accepts is the old IronClaude list: repo `IronbellyOrg/IronClaude`, branch `integration`, path `.github/issue-watch-approvers/<name>.txt` (section 3.7). With `approver_roles` `"on"` it is ignored; with roles off it is still read. Any other repository or branch is `config_invalid` |
 | `approval_excluded_ids` | no | empty | A list of account ids whose approval never counts. It wins over every other source (section 3.1) |
-| `approver_roles` | no | `"off"` | The string `"off"` or `"on"` (not a JSON boolean). `"on"` makes everyone who holds the maintain or admin role on the repository an approver (section 3.1) and allows an approvers file with no ids. Set it to `"on"` only by the procedure of section 3.4 |
+| `approver_roles` | no | `"off"` | The string `"off"` or `"on"` (not a JSON boolean). `"on"` makes everyone who holds the maintain or admin role on the repository an approver (section 3.1) and allows an approvers file with no ids, or no list at all. Set it to `"on"` only by the procedure of section 3.4 |
 | `approval_launch_account_allowed` | no | `true` | A JSON boolean. By default the launch account approves through its role when it holds maintain or admin (section 3.1); `false` opts out |
 | `state_dir` | no | `${XDG_STATE_HOME:-$HOME/.local/state}/superclaude/issue-watch/` | An absolute path, not on a network filesystem (nfs, nfs4, cifs, smb3, sshfs, fuse.sshfs, 9p); the check is skipped if the mount table cannot be read |
 
 Rules that are easy to miss:
 
+- The `repo` key (default `IronbellyOrg/IronClaude`) must name a repository of `IronbellyOrg` or `IronbellyGroup`; anything else is `config_invalid`.
 - Unknown keys are rejected, at the top level and inside `labels`, with exit 2 `config_invalid`. A typo such as `enable` fails loudly instead of leaving the default in place.
 - A `~` or `$HOME` inside a JSON value is not expanded. `worktree`, `approvers_file` (when used) and `state_dir` must be written out as absolute paths.
 - Labels must not contain a comma or a double quote, because the label is passed to the GitHub CLI's issue list filter, which splits on commas.
 - `project_id` is the node id of the GitHub Project, not the project number. Owner action to verify: `gh project view <number> --owner IronbellyOrg --format json` is expected to print it as a value starting with `PVT_` (this needs the `read:project` scope of section 1.1). The design does not verify that prefix for your Project (follow-up FU-3). `check-config` checks only the shape of the value, so a wrong id shows up first in the shadow run of section 7, not in `check-config`.
 
-## 3. The approvers list (a local file, or a file in the IronClaude repo)
+## 3. Who can approve, and the optional local list
 
-Who may approve is decided by one rule (section 3.1), the same for the watcher's approval check, the Implement re-arm check, `stage-status` and `claim-status`. An approval (the issue field `Approved` set to `Yes`) counts only when it was set by a user account that passes that rule. The static approvers list is one input of the rule: an additional list of GitHub accounts whose approval counts. It is no longer the only list.
+Who may approve is decided by one rule (section 3.1), the same for the watcher's approval check, the Implement re-arm check, `stage-status` and `claim-status`. An approval (the issue field `Approved` set to `Yes`) counts only when it was set by a user account that passes that rule. **A config that the generator writes now has no list.** The maintain and admin role holders of the repository approve. Three things follow:
 
-The list comes from one of two places. In **file mode** (`approvers_file`, this section) it is a local file that anyone running as the same user can edit. In **source mode** (`approvers_source`, section 3.7) it is a file in the IronClaude repository on a protected branch, read from GitHub each cycle. The text rules below hold for both. New setups use source mode; the generator of section 17 writes it.
+- Everyone GitHub reports as maintain or admin can approve, including through a team or the organization. Read who can approve with `check-config` (with no list, its `approver_gains_authority` lines name every account id that can approve), and remove one by putting the account id in `approval_excluded_ids`.
+- The account the watcher runs as can approve through its own role, unless the config sets `approval_launch_account_allowed` to `false`. A separate agent account gets write access only, or goes in `approval_excluded_ids`.
+- Accepted risk: an agent that shares the owner's login counts as the owner, so it can approve.
+
+A config may add a static list in a local file, an additional list of accounts whose approval counts. That is **file mode** (`approvers_file`, this section), and anyone running as the same user can edit the file. The retired list in the IronClaude repository is **source mode** (`approvers_source`, section 3.7); new setups do not use it. The text rules below hold for both.
 
 - One decimal account id per line, for example `1234567`. The id is the number, not the login. No spaces around it and no leading zero.
 - A line that starts with `#` in the first column is a comment. Blank lines are ignored. Any other line makes the whole file invalid.
@@ -162,6 +175,18 @@ How to find an account id is an owner action to verify, because the design does
 
 Now run `superclaude issue-watch check-config` again. It must exit 0 before you go on.
 
+What a local edit can and cannot do:
+
+| Local edit | Effect |
+|---|---|
+| Edit the saved list copy `approvers-cache.json` | None with roles on. With roles off and the retired source it can still add an approver while the read fails |
+| Point `approvers_source` at another repository or branch | Refused (`config_invalid`), roles on or off |
+| Point `approvers_source` at the retired list | Ignored with roles on. With roles off the real list is read |
+| Add a local `approvers_file` | **Still adds approvers.** The audit log shows `approver_source: static` for such an approval |
+| Change `approval_excluded_ids` or `approval_launch_account_allowed` | Adds nobody new: it can only remove an approver, or restore one who holds the role or is on a list this config reads |
+| Set `repo` to an owner outside the two, or add one to `allowed_owners` | Refused (`config_invalid`) |
+| Replace `gh`, the installed package or the stored state | Defeats everything. No check that runs as the same user stops that user |
+
 ### 3.1 The rule
 
 One function decides, in this order, for the account that set the `Approved` field:
@@ -184,9 +209,11 @@ gh api --method GET repos/<owner>/<name>/collaborators -F permission=<maintain|a
 
 A row counts as a role holder only when its `type` is `User` and its `role_name` is exactly `maintain` or `admin`; a custom repository role does not count. A row that has no `role_name`, or whose `permissions` flag for its own role is `false`, contradicts itself and makes the whole read fail.
 
-**Fail-closed rule.** A read that fails, times out, is rate limited, returns something that is not the expected JSON or a malformed row, or cannot be shown to be complete, gives no approval through roles. The accounts on the approvers file still approve, and exclusions still apply. The failure is one of these closed words, named in the audit log and in the reports: `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed` and `cannot_list` (the token is not allowed to list collaborators).
+**Fail-closed rule.** A read that fails, times out, is rate limited, returns something that is not the expected JSON or a malformed row, or cannot be shown to be complete, gives no approval through roles. With a list, the listed accounts still approve, and exclusions still apply. The failure is one of these closed words, named in the audit log and in the reports: `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed` and `cannot_list` (the token is not allowed to list collaborators).
+
+**A total roster outage is a cycle-level warning, not only per-candidate denials.** When the rule is on and the roster is unreadable, the cycle writes one `warning` line with the reason `approver_roles_unreadable` before it looks at any issue (the keys `role_read_kind`, and `wait_s` for a rate limit). With a list the cycle does not stop. Each role-only approval is denied, and its decision line carries the detail `roles_unreadable`. `superclaude issue-watch status` shows the latest such warning: the line `approver roles unreadable: <kind>` (with `(wait <n>s)` for a rate limit), and the key `approver_roles_warning` of `status --json` (`null` when the last cycle wrote none). A cycle that wrote no such warning clears it.
 
-**A total roster outage is a cycle-level warning, not only per-candidate denials.** When the rule is on and the roster is unreadable, the cycle writes one `warning` line with the reason `approver_roles_unreadable` before it looks at any issue (the keys `role_read_kind`, and `wait_s` for a rate limit). The cycle does not stop. Each role-only approval is denied, and its decision line carries the detail `roles_unreadable`. `superclaude issue-watch status` shows the latest such warning: the line `approver roles unreadable: <kind>` (with `(wait <n>s)` for a rate limit), and the key `approver_roles_warning` of `status --json` (`null` when the last cycle wrote none). A cycle that wrote no such warning clears it.
+**A config with no list stops instead.** After the warning and the cleanup of old entries it looks for no issue and launches nothing: a rate limit ends it with exit 5, and a real cycle stores the wait GitHub asked for (3600 seconds when GitHub gives no usable time); any other failure ends it with exit 3, `approvers_unreadable`, which makes the sweep unhealthy. No copy of the roles is kept, because an editable file would then grant authority. No approval is lost: the next good cycle judges the issue's event history again. During setup, an unreadable account or Project writes no config, and an unreadable role list leaves the config `enabled: false` (the `approvers` step, retried after an hour).
 
 **Staleness bound.** A person who is demoted stops approving at the next cycle that starts after the change is visible to GitHub: at most one cron period plus 240 s (the cycle deadline). GitHub's own delay between a role change and the list reflecting it was not measured (gate U-6, section 3.6).
 
@@ -194,16 +221,18 @@ A row counts as a role holder only when its `type` is `User` and its `role_name`
 
 ### 3.3 What `check-config` prints about approvers
 
-After `configuration is valid`, `state_dir` and, in file mode, `approvers_file mtime`, `check-config` prints these lines. In source mode it prints three lines in place of the mtime: `approvers_source: <repo>@<branch>:<path>`, `approvers_commit: <the 40-character commit id the list was read at>` and `approvers_origin: fresh` or `approvers_origin: stale (<age>s)` (the saved copy of section 3.7 stood in because the read or the text failed). A source-mode run always makes one GitHub read and saves nothing; its first count line is `approvers_source static_ids: <n>` (a file-mode config prints `approvers_file static_ids: <n>`). A refusal exits 2 for a list that breaks the text rules (`approvers_invalid`) and 3 when the list could not be read (`approvers_unreadable`). The flag `--roles` reads the roster even when `approver_roles` is `"off"` (it makes one read with the rule forced on and changes nothing); with the key `"on"` the read is made without the flag.
+After `configuration is valid`, `state_dir` and, in file mode, `approvers_file mtime`, `check-config` prints these lines. A config that names the retired list with roles on prints `note: approvers_source ignored (retired IronClaude list)` and reads no list. In source mode (roles off) it prints three lines in place of the mtime: `approvers_source: <repo>@<branch>:<path>`, `approvers_commit: <the 40-character commit id the list was read at>` and `approvers_origin: fresh` or `approvers_origin: stale (<age>s)` (the saved copy of section 3.7 stood in because the read or the text failed). A source-mode run always makes one GitHub read and saves nothing; its first count line is `approvers_source static_ids: <n>` (a file-mode config prints `approvers_file static_ids: <n>`). A refusal exits 2 for a list that breaks the text rules (`approvers_invalid`) and 3 when the list could not be read (`approvers_unreadable`). The flag `--roles` reads the roster even when `approver_roles` is `"off"` (it makes one read with the rule forced on and changes nothing); with the key `"on"` the read is made without the flag.
 
-- `approvers_file static_ids: <n>` (source mode: `approvers_source static_ids: <n>`) and `approver_roles: off` or `approver_roles: on`.
+- `approvers_file static_ids: <n>` (source mode: `approvers_source static_ids: <n>`; with no list: `approvers: maintain and admin role holders only`) and `approver_roles: off` or `approver_roles: on`.
 - `launch_account: unknown` when `owner_account_id` is not set.
 - `warning: approver_is_launch_account (static_list)`: the approvers file lists the launch account. `warning: approver_is_launch_account (static_list_ignored)`: the same, but with `approvers_source`: the launch account is dropped from the list and does not approve by it. Neither is printed when the launch account is in `approval_excluded_ids`. A warning only.
 - `warning: owner_account_id_unset`: `approver_roles` is `on` and `owner_account_id` is not set, so the check cannot name the launch account from the configuration.
 - With a role read: `approver_roles_read: readable (<n> holders)`, or `approver_roles_read: token cannot list`, or `approver_roles_read: unreadable (<kind>)`.
+- With no list, the two kinds of `..._without_role` line below are not printed.
 - When readable: `approvers_file_ids_without_role: <n>` with one `approvers_file_id_without_role: <id>` line for each such id (people on the file who hold no role: the residue to prune), then `approver_gains_authority_count: <n>` with one `approver_gains_authority: <id>` line each, and `approver_loses_authority_count: <n>` with one `approver_loses_authority: <id>` line each. These are the ids whose answer changes when the rule goes from `off` to `on`.
 - When not readable: `approvers_file_ids_without_role: unknown (<kind>)` and `transition: incomplete (<kind>)`.
-- `warning: no_approver_evidence`: the approvers file has no ids and the roster gives nobody who can approve or could not be read, so as it stands nobody can approve.
+- `warning: no_approver_evidence`: under the config's own `approver_roles` setting, none of the listed ids and role holders can be shown to be an approver (for example all are excluded, the role list is unreadable, or there are none).
+- `warning: approver_is_launch_account (role)`: a config with no list, where the account named by `owner_account_id` can approve through its own role.
 - `warning: approver_roles_on_unreadable`: `approver_roles` is `on` and the read was not `readable`.
 
 The first-run report (`first-run.txt`) holds the same lines, from the same code.
@@ -219,7 +248,7 @@ Do these steps in this order, for each host that runs a watcher:
 5. The owner reads the report and answers in chat. Only after that answer does the agent set `"approver_roles": "on"` in that host's configuration file. The configuration file is the only record of this; nothing else is created.
 6. Watch `superclaude issue-watch status` and the audit log for `approver_roles_unreadable` warnings and for decision lines whose `approver_detail` is `roles_unreadable`. One such warning per cycle means the roster read is failing; accounts on the approvers file still approve.
 
-**Rollback.** Set `approver_roles` to `"off"` (or remove the key). The next cycle gives the earlier answers; no code is removed.
+**Rollback.** Set `approver_roles` to `"off"` (or remove the key). The next cycle gives the earlier answers; no code is removed. This works only for a config that names a list. With roles off, a config with neither `approvers_file` nor `approvers_source` is `config_invalid`, so give it an `approvers_file` first.
 
 ### 3.5 Accepted gap: a stored plan approval
 
@@ -243,83 +272,38 @@ The rollout rests on facts about the GitHub list endpoint. Gate U-3 asks whether
 
 Still open after 2026-12-08: U-6 (needs a real role change, which is a GitHub write) and U-8 and U-9 (need a roster of more than 100 holders). Neither can be observed with a read-only check. Every open gate fails closed in the code: an unexpected answer gives no approval through roles. The switch to `approver_roles: "on"` is a separate step that needs the owner's answer (section 3.4, step 5); it has not been done on any host.
 
-### 3.7 Source mode: the list lives in the IronClaude repo (issue 900)
+### 3.7 Source mode: the retired list in the IronClaude repo (issues 900 and 1715)
 
-With `approvers_source` the static list is the file `.github/issue-watch-approvers/<name>.txt` on the trusted branch (`integration`) of `IronbellyOrg/IronClaude`, one file per project (`IronClaude.txt`, `Coder.txt`). The text rules of section 3 apply to it (ids one per line, `#` comment lines, at most 1 MiB, UTF-8). With `approver_roles` `"on"` a list holding no id is valid.
+With `approvers_source` and `approver_roles` off, the static list is the file `.github/issue-watch-approvers/<name>.txt` on the `integration` branch of `IronbellyOrg/IronClaude`. It is retired: the generator writes no `approvers_source`, a config with roles on ignores it, the loader refuses any other repository or branch, and no list file is added for a new project. The list files stay until every computer has been upgraded (section 3.8). The text rules of section 3 apply to the file (ids one per line, `#` comment lines, at most 1 MiB, UTF-8).
 
 - **One read per cycle.** The watcher reads the file and the tip commit of the branch with one `gh api graphql` call, counted as a shared call: a source-mode cycle makes exactly one `gh` call more than a file-mode cycle. The branch is named in full (`refs/heads/<branch>`), so a tag of the same name cannot stand in. `check-config`, `stage-status` and `claim-status` read it once per run and write nothing. The first-run check reads it in its config step and again in each of its dry-run cycles (three reads in all); it saves nothing, and a dry-run cycle writes no saved copy.
 - **The commit id is audited.** The `cycle` line of the audit log carries `approvers_commit` (40 hex characters) whenever a list was read and used (not when the text read was invalid and no saved copy stood in), so a decision can be tied to the exact version of the list. A file-mode cycle has no such key.
 - **Fail closed.** When the read fails (reason `approvers_unreadable`, exit 3, nothing is launched) or the text is bad (`approvers_invalid`, exit 2), the cycle approves nobody and stops, unless the saved copy below can stand in.
 - **The saved copy.** After each good read the watcher saves the list text, its commit id, the fetch time and the source it came from (repo, branch and path) in `approvers-cache.json` in the state directory (mode 600, replaced atomically). When the read or the text fails, that copy is used if it names the configured source (a copy read from another repo, branch or path is never used, so repointing `approvers_source` cannot revive the old list), it passes the same file checks (a regular file, owned by the watcher's user, not writable by group or other), its text passes the same text rules again, and it is at most 3600 seconds old by the fetch time stored in it (never by the file's modification time; a time in the future is refused). A cycle that uses the copy writes one `warning` line `approvers_stale` with `approvers_commit` and `approvers_age_s` and goes on; `check-config` prints `approvers_origin: stale (<age>s)`. The limit of 3600 seconds is the owner's decision of 2026-12-04. **Limit of this protection:** the copy is a local file that the same user can edit, and the fetch time is stored inside it, so the limit bounds only how old an untampered copy may be; it does not stop a same-user edit of the copy. Hardening that is not part of issue 900.
-- **Roles stay.** Maintain and admin holders still approve through the role read of section 3.2 when `approver_roles` is `"on"`; the list is the additional static input.
-- **The launch account is dropped from the list.** The list file is shared by every host, so it cannot leave out each host's own login. In source mode the watcher removes the launch accounts (the `owner_account_id` of the config and the account `gh` is signed in as) from the list ids before it decides who may approve, so a host that is listed as an approver does not approve its own launches; `check-config` and the first-run report print `warning: approver_is_launch_account (static_list_ignored)` when it happens. That account still approves by role when it holds maintain or admin, unless the config sets `approval_launch_account_allowed` to `false`. With a local `approvers_file` the rule of section 3 is unchanged: a hand-listed launch account approves, with a warning.
+- **The launch account is dropped from the list.** The list file is shared by every host, so it cannot leave out each host's own login. In source mode the watcher removes the launch accounts (the `owner_account_id` of the config and the account `gh` is signed in as) from the list ids before it decides who may approve, so a host that is listed as an approver does not approve its own launches; `check-config` and the first-run report print `warning: approver_is_launch_account (static_list_ignored)` when it happens. Source mode runs only with roles off, so that account cannot approve by role either. With a local `approvers_file` the rule of section 3 is unchanged: a hand-listed launch account approves, with a warning.
 - **Who can change the list.** `.github/CODEOWNERS` makes `@ironbelly` the code owner of `.github/issue-watch-approvers/` and of `CODEOWNERS` itself, and the two branch rulesets of `docs/developer-guide/branch-protection.md` require one approving review and code-owner review. Read that page for what the live test of 2026-12-04 did and did not show: an admin can merge a list change with no review at all (`--admin`), and the requirement is not limited to the list path (every pull request needs one review). The config file that names the source stays a local file.
 
-### 3.8 Move a project to approvers_source (migration runbook)
-
-Do this for each project (`IronClaude`, `Coder`), in this order. `<Project>` is the Orca repo name and `<config dir>` is `~/.config/superclaude` unless you set another. Install the new code on the host first: a config with `approvers_source` on a host that still has the old code stops with `config_invalid` (fails closed).
-
-1. **Merge the list files and CODEOWNERS on the trusted branch.** The pull request of issue 900 adds `.github/CODEOWNERS`, `.github/issue-watch-approvers/IronClaude.txt` and `.github/issue-watch-approvers/Coder.txt`. Check what `integration` holds, and compare each list with the old local file (the ids must be the ones you want; the owner's id is in both on purpose):
-
-   ```bash
-   gh api repos/IronbellyOrg/IronClaude/contents/.github/issue-watch-approvers/<Project>.txt?ref=integration --jq .content | base64 -d
-   cat <config dir>/issue-watch.d/<Project>-approvers.txt
-   ```
-
-2. **The owner runs the ruleset commands.** The two `gh api --method PUT` commands (and their read-back) are in the plan package, `artifacts/t11-owner-commands.md` (in `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/`, or in `.dev/tasks/done/` once archived). The script `scripts/apply_org_rulesets.py` cannot do this change. Run them only after step 1; from then on every pull request into `integration` and `master` needs one approving review. Done on 2026-12-08 for IronClaude: both live rulesets were read back with count 1, code-owner review and dismiss-on-push (`docs/developer-guide/branch-protection.md`).
+### 3.8 Upgrade a computer and retire the three lists (migration runbook)
 
-3. **Swap the key in the project's config.** Keep a backup, keep the file mode 600, and change nothing else:
+The three lists are `IronClaude.txt`, `Coder.txt` and `GFxAI.txt` under `.github/issue-watch-approvers/`.
 
-   ```bash
-   cd <config dir>/issue-watch.d
-   cp -p <Project>.json <Project>.json.bak-$(date +%Y%m%d)
-   (umask 077; jq 'del(.approvers_file) | .approvers_source = {repo: "IronbellyOrg/IronClaude", branch: "integration", path: ".github/issue-watch-approvers/<Project>.txt"}' <Project>.json > <Project>.json.new) && mv <Project>.json.new <Project>.json
-   ```
+**Before the first upgrade, check the roles.** The moment a computer runs the new version, a config with roles on that names one of these lists stops reading it: **a listed approver who holds no maintain or admin role stops being an approver on that computer at once.** After the upgrade, eligible projects that had no list, `IronbellyGroup` projects included, also start by themselves, unless the computer's `allowed_owners` leaves their organization out (section 0.1).
 
-4. **Check the config.** It must exit 0 and print the three source lines with a 40-character `approvers_commit` and `approvers_origin: fresh`:
+Do these steps in order. Each has a gate; do not go on until it holds.
 
-   ```bash
-   superclaude issue-watch check-config --config <config dir>/issue-watch.d/<Project>.json
-   ```
+1. **Name the computers.** Write down every computer that runs a watcher, with the GitHub login it uses. *Gate:* at most one watching computer per login. If there are two, switch one off first.
+2. **Take a baseline on each computer, with the installed version.** Run `superclaude issue-watch check-config --roles --config <file>` for each config and `superclaude issue-watch run-all --dry-run`. Record the holder count, the listed ids without a role, whether roles are on, the source's repository and branch, the projects marked `would_generate` or `skipped foreign_owner`, each config's `repo`, and the computer's `allowed_owners`. An `IronbellyGroup` project can show as `foreign_owner` on the old version and start after the upgrade; the line gives only the project's name, so look up its owner. Neither command prints a config's `repo` or the `allowed_owners`: read the config file, and `issue-watch-defaults.json` in the config directory. With no such file or key, the old version serves `IronbellyOrg` only and the new version serves both organizations.
+3. **Settle the gaps.** One row per listed id of each of the three lists: holds the role, or does not. *Gates:* (a) each id without the role is given maintain by an administrator, or the owner says in chat that they need not approve; (b) each config that names the retired source with roles off or absent gets `"approver_roles": "on"` from a person, after the owner's go (section 3.4), and `check-config` then prints `approver_roles_read: readable`; (c) a person replaces a source that is not the retired one with a local `approvers_file` or with the retired source (do not only delete it: the old version refuses a config with neither), and no config's `repo` and no `allowed_owners` entry names an owner outside `IronbellyOrg` and `IronbellyGroup`. The new version refuses all three.
+4. **Upgrade every computer**, the Coder template included. An enabled config never repeats its first run, so check by hand. *Gate per computer:* after the upgrade `superclaude issue-watch run-all --dry-run` exits 0; for every enabled config `check-config` exits 0 and prints no `no_approver_evidence`; a config that named the retired source prints the `ignored` note, and one cycle's audit line has no `approvers_commit`. A dry run during a stored rate-limit wait exits 0 without reading any config: run it again after the wait.
+5. **Prove it once.** On a project with no list in IronClaude, the automatic setup ends with `"enabled": true` in the config. Then run `superclaude issue-watch once --dry-run --config <file>`: for an issue a maintain holder approved it prints `would_launch: <issue number>`, and the decision line of an issue approved by a write-only account has the reason `not_approved`. A dry run stops at the first issue it would launch, so run it again if the other issue has no decision line yet. The project is enabled, so a timed sweep can launch the approved issue for real.
+6. **The owner confirms the written list of computers** from step 1, each marked as upgraded and checked. *Gate:* any computer that is not confirmed blocks the next step.
+7. **Delete the three lists** (a later pull request) and watch one cycle per computer. On a forgotten computer with the old version, a config that names one of the lists uses its saved copy for at most 3600 seconds, then its cycles exit 3 with `approvers_unreadable`: an error, not silence. Retire leftover local `<name>-approvers.txt` files of projects that no longer read them by renaming them with a dated suffix, never by deleting them.
 
-5. **Show one live accept and one live refuse.** Prepare two test issues as in section 6 (trigger label, assignee, Project Status), and set the issue field `Approved` to `Yes` on the one as an account that is on the list (the listed issue) and on the other as an account that is on neither the list nor a role holder (the field is set in the issue's page on GitHub; this document gives no command for it). Give the issue of the unlisted account the lower issue number (create it first): a cycle examines never-examined issues in ascending number and stops after the first one that would launch, so the listed issue, examined second, ends that cycle. If you cannot choose the order, run the dry-run cycle twice and read the decision lines of both cycles. Run one dry-run cycle, which reports decisions without launching, and read the newest `decision` and `cycle` lines of the audit log:
+**Going back.** Here the old version means the one just before this change. Until the lists are deleted it still works for old configs. It refuses a config that names no list (`config_invalid`), while its sweep can still say clean. So a project that the new version set up does not run on the old version until a person edits its config:
 
-   ```bash
-   superclaude issue-watch once --dry-run --config <config dir>/issue-watch.d/<Project>.json
-   tail -n 20 <state_dir>/audit.jsonl | jq -c 'select(.kind == "decision" or .kind == "cycle") | {kind, reason, issue, approvers_commit}'
-   ```
-
-   Expected: the decision line of the listed account's issue has the reason `launched` (in a dry run it means "would launch") and the one of the unlisted account's issue has `not_approved`; the `cycle` line carries `approvers_commit`. `<state_dir>` is the `state_dir` that `check-config` printed.
-
-6. **Show that a list change is refused without review.** Open a test pull request that changes a list file, check that GitHub will not merge it without a review, then close it without merging. The test change adds a comment line to the list, so no id is touched:
-
-   ```bash
-   git fetch origin integration
-   git switch -c test/issue-900-list-change origin/integration
-   printf '# test change, do not merge\n' >> .github/issue-watch-approvers/<Project>.txt
-   git commit -am "test: list change that must need a review"
-   git push origin test/issue-900-list-change
-   gh pr create --repo IronbellyOrg/IronClaude --base integration --head test/issue-900-list-change --title "test: list change that must need a review" --body "Test of the ruleset for issue 900. Do not merge."
-   gh pr view <n> --repo IronbellyOrg/IronClaude --json mergeStateStatus,reviewDecision
-   gh pr close <n> --repo IronbellyOrg/IronClaude --delete-branch
-   ```
-
-   Expected from the `gh pr view` line: `BLOCKED` and `REVIEW_REQUIRED`. Do not use `--admin`. Run it from a checkout of the IronClaude repository that is not in use for other work.
-
-7. **Retire the old local file.** Rename it with a dated suffix, never delete it, and keep the config backup of step 3:
-
-   ```bash
-   mv <config dir>/issue-watch.d/<Project>-approvers.txt <config dir>/issue-watch.d/<Project>-approvers.txt.retired-$(date +%Y%m%d)
-   ```
-
-**Rollback.** Put the old config back and the old file back; the code runs file mode again and no code is removed:
-
-```bash
-cd <config dir>/issue-watch.d
-cp -p <Project>.json.bak-<date> <Project>.json
-mv <Project>-approvers.txt.retired-<date> <Project>-approvers.txt
-superclaude issue-watch check-config --config <config dir>/issue-watch.d/<Project>.json
-```
+- **The project has one of the three list files:** add `approvers_source` (section 2) to its config. That works only while the lists exist.
+- **The project has no list file:** add a local `approvers_file` (section 3) to its config.
+- **The project belongs to `IronbellyGroup`:** it needs one thing more. The old version's built-in owner list is `IronbellyOrg` only, so its sweep skips the project as `foreign_owner` unless `allowed_owners` in that computer's `issue-watch-defaults.json` names it. Write both names, `["IronbellyOrg", "IronbellyGroup"]`, because the key replaces the built-in list.
 
 ## 4. Label setup
 
@@ -547,7 +531,7 @@ While the file exists, `status` goes unhealthy (exit 1) once 900 seconds have pa
 | 0 | The cycle ended without a fault: it ran to its end or stopped on purpose. Skipped issues are not faults | `cycle_complete`, `disabled`, `disabled_mid_cycle`, `not_enabled` |
 | 1 | `status`: unhealthy. `once`: an unexpected exception ended the cycle | `cycle_crashed` |
 | 2 | Usage, configuration, platform, origin or Orca probe. `status` uses it for an invalid configuration file. `reset` also uses it for a refused request | `config_invalid`, `approvers_invalid`, `platform_unsupported`, `worktree_invalid`, `origin_mismatch`, `orca_not_found`, `account_id_mismatch` |
-| 3 | GitHub login, scope, timeout or a reply that is not JSON, or the approvers list could not be read from GitHub | `login_invalid`, `gh_auth_failed`, `gh_timeout`, `gh_non_json`, `project_read_failed`, `approvers_unreadable` |
+| 3 | GitHub login, scope, timeout or a reply that is not JSON, or the approvers list (on a config with no list, the role list) could not be read from GitHub | `login_invalid`, `gh_auth_failed`, `gh_timeout`, `gh_non_json`, `project_read_failed`, `approvers_unreadable` |
 | 4 | Discovery was cut off or repeated an issue | `truncated`, `discovery_duplicate` |
 | 5 | Rate limited | `rate_limited`, `rate_limit_clamped` |
 | 6 | Store or lock. `status`, `init-state` and `reset` also use it | `store_invalid`, `store_missing`, `lock_missing`, `lock_invalid`, `state_dir_unwritable` |
@@ -556,6 +540,8 @@ While the file exists, `status` goes unhealthy (exit 1) once 900 seconds have pa
 
 The `discovery_count` warning and the skip counts that `status` shows (section 10.4) are information: they never change an exit code.
 
+`run-all` prints the result of each repository it considered and then one overall line. A repository outside the two organizations (or left out by this computer's `allowed_owners`) is `skipped foreign_owner`, with the reason text; that is not a fault. A sweep that skips a config as `config_invalid` or `config_unreadable` ends `sweep: unhealthy (a config was refused)` with exit 1.
+
 What to do for each:
 
 - **0.** Nothing. For `disabled` see section 9, for `not_enabled` see section 8.6.
@@ -618,13 +604,13 @@ The audit log accepts only the 80 names of `REASON_TABLE` in the package's `audi
 | 0 | decision, note | `re-approved` | Not a reason: the value of the `note` key, written when the approval event differs from the stored one |
 | 0 | warning | `discovery_count` | 80 or more trigger-labelled issues were found; at 100 the exit is 4 |
 | 0 | warning | `clock_skew` | GitHub's clock and the machine's clock differ by more than 60 seconds |
-| 0 | warning | `approver_roles_unreadable` | `approver_roles` is `"on"` and the role read failed: one line per cycle, with `role_read_kind` (a closed word of section 3.2) and `wait_s` for a rate limit. The cycle goes on; no one is approved through a role. `status` shows the latest one |
-| 0 | warning | `approvers_stale` | A config with `approvers_source`: the list could not be read or was bad, and the saved copy of section 3.7 (at most 3600 seconds old) was used. The line carries `approvers_commit` (40 hex characters) and `approvers_age_s`. The cycle goes on |
+| 0 | warning | `approver_roles_unreadable` | `approver_roles` is `"on"` and the role read failed: one line per cycle, with `role_read_kind` (a closed word of section 3.2) and `wait_s` for a rate limit. No one is approved through a role. With a list the cycle goes on; a config with no list stops (exit 3, or 5 for a rate limit). `status` shows the latest one |
+| 0 | warning | `approvers_stale` | A config that reads `approvers_source` (roles off): the list could not be read or was bad, and the saved copy of section 3.7 (at most 3600 seconds old) was used. The line carries `approvers_commit` (40 hex characters) and `approvers_age_s`. The cycle goes on |
 | 0 | warning | `store_size_limit` | The saved `dispatch.json` is above 1,048,576 bytes (1 MiB) after the cycle's save, or the cycle removed entries to get under it, or the cycle compacted entries into rows (the line is then also written when the saved file is under 1 MiB). The line carries `store_bytes` (the size in bytes of the saved file), `trimmed_entries` (how many launch-free `failed` entries were removed; 0 when none could go) and `compacted_entries` (how many finished tombstones and claimed entries older than 10 days became compact rows, issue 821; 0 when none did). You read it in `audit.jsonl`; `status` does not show it. It is written after the save returns, once per saving cycle in which the store is over the limit or entries were removed or compacted. The cycle goes on and its exit code does not change |
 | 0 | warning | `dry_run_shadow_reset` | `dry-run.json` could not be read and was replaced by an empty one |
 | 0 | decision or warning | `operator_reset` | Written by `reset`: a decision line for a reset issue, a warning line for `--rate-limit` |
 | 1 | cycle | `cycle_crashed` [PROPOSAL] | An unexpected exception ended `once`; written to stderr only |
-| 2 | cycle | `config_invalid` | The configuration file is missing or malformed, or breaks a rule of section 2 (including a `state_dir` on a network filesystem) |
+| 2 | cycle | `config_invalid` | The configuration file is missing or malformed, or breaks a rule of section 2 (including a `state_dir` on a network filesystem, a `repo` outside the two organizations and an `approvers_source` other than the retired list) |
 | 2 | cycle | `approvers_invalid` | The approvers file (or, with `approvers_source`, the list text read from GitHub, with no usable saved copy) breaks a rule of section 3 |
 | 2 | cycle | `platform_unsupported` | The machine is not Linux |
 | 2 | cycle | `worktree_invalid` | `worktree` is not an existing directory |
@@ -637,7 +623,7 @@ The audit log accepts only the 80 names of `REASON_TABLE` in the package's `audi
 | 3 | cycle | `gh_timeout` | A call timed out, or the 240-second budget left no time to start one |
 | 3 | cycle | `gh_non_json` | `gh` printed something that is not the expected JSON |
 | 3 | cycle | `project_read_failed` | The Project read failed, usually for a missing scope (section 1.1) |
-| 3 | cycle | `approvers_unreadable` | A config with `approvers_source`: the approvers list could not be read from GitHub (timeout, rate limit, no login, a missing branch or file, a truncated or binary file) and no saved copy inside the 3600-second window exists (section 3.7). Nothing is launched. The `cycle` line carries `approvers_commit` only when a list was read |
+| 3 | cycle | `approvers_unreadable` | A config with no list: the role list could not be read (a rate limit gives exit 5 instead). A config that reads `approvers_source`: the approvers list could not be read from GitHub (timeout, rate limit, no login, a missing branch or file, a truncated or binary file) and no saved copy inside the 3600-second window exists (section 3.7). Nothing is launched. The `cycle` line carries `approvers_commit` only when a list was read |
 | 4 | cycle | `truncated` | 100 or more matching issues were returned |
 | 4 | cycle | `discovery_duplicate` | An issue number appeared twice in the discovery reply |
 | 5 | cycle | `rate_limited` | A rate limit applies: GitHub gave a reset time within 3600 seconds, or `next_permitted_at` is still in the future |
@@ -886,7 +872,7 @@ out=$(superclaude issue-watch status) || echo "issue watcher needs attention: $o
 - Only `audit.jsonl` and `audit.jsonl.1` are read, and at most 256 KiB of them. After a rotation the window can be cut: `status --json` then shows `evidence` `limited` or `short`, and an undecided window never raises the alert.
 - The discovery warning (`last_discovery.warning`, true at 80 or more) and the skip counts (`skip_counts`) are information only. They never change the exit code of `status`, never raise either alert rule and never remove the trigger label from an issue.
 - Some cycles never reach the audit log, so the three-bad-cycles rule cannot see them. Not in `audit.jsonl`: exit 1 `cycle_crashed`, exit 2 from loading the configuration, exit 6 `state_dir_unwritable` (these three go to stderr only), any `OSError` while rotating or appending, and a cycle killed in the middle. The store stamp is saved before the audit lines are appended, so a failure to append only the audit lines can leave the age fresh. The age rule is the guard for all of these, because it needs a completed cycle in the last 900 seconds.
-- Under `run-all`, the sweep writes no `cycle` line for some repositories, and only the age rule covers them, at the pace of the sweep: `account_rate_wait` while the account waits for its rate limit (`dispatch.py` lines 400 to 401), a repository that is not enabled or whose configuration is unreadable or invalid, and a failed pre-check (`dispatch.py` lines 447 to 463), `loop_cap` when a sweep runs out of time (`dispatch.py` lines 412 to 413 and 470 to 471), and a tick dropped by `flock -n` while the previous sweep still runs (the cron entry of `issue-watcher-zero-setup-coder-handoff.md`, line 23). A child that is killed during a sweep (`dispatch.py` lines 486 to 487) is covered by the exit code of `run-all` as well: it prints `sweep: unhealthy (a child failed)` and exits 1 (`_report` in `cli.py`). The cron entry of the zero-setup handoff writes that output to a log and mails nothing, so a monitor has to read that log or the exit code of `run-all`. These line numbers were read in this checkout and move when the files change; find the code by the name beside each number.
+- Under `run-all`, the sweep writes no `cycle` line for some repositories, and only the age rule covers them, at the pace of the sweep: `account_rate_wait` while the account waits for its rate limit (`dispatch.py` lines 400 to 401), a repository that is not enabled, a configuration that is unreadable or invalid (the exit code of `run-all` covers this one too: `sweep: unhealthy (a config was refused)`, exit 1), and a failed pre-check (`dispatch.py` lines 447 to 463), `loop_cap` when a sweep runs out of time (`dispatch.py` lines 412 to 413 and 470 to 471), and a tick dropped by `flock -n` while the previous sweep still runs (the cron entry of `issue-watcher-zero-setup-coder-handoff.md`, line 23). A child that is killed during a sweep (`dispatch.py` lines 486 to 487) is covered by the exit code of `run-all` as well: it prints `sweep: unhealthy (a child failed)` and exits 1 (`_report` in `cli.py`). The cron entry of the zero-setup handoff writes that output to a log and mails nothing, so a monitor has to read that log or the exit code of `run-all`. These line numbers were read in this checkout and move when the files change; find the code by the name beside each number.
 - Several repositories. Under zero-setup `run-all`, check each repository: run `superclaude issue-watch status --config <file>` for every `*.json` file in `<config dir>/issue-watch.d/` (not an old sibling `<name>-approvers.txt` or its `.retired-<date>` rename, which a host that moved to source mode may still hold) and raise the alert when any call exits non-zero. The default config directory is `~/.config/superclaude` (owner decision OQ-I2: the runbook loop, no new mode of `status`):
 
   ```bash
@@ -1072,7 +1058,7 @@ Hand-path fallback, in this order:
 
 - Complete the [pre-flight checks (section 1)](#1-pre-flight).
 - Create the [configuration (section 2)](#2-the-configuration-file) with `enabled: false`.
-- Prepare the [approvers list (section 3)](#3-the-approvers-list-a-local-file-or-a-file-in-the-ironclaude-repo), [labels (section 4)](#4-label-setup) and [`init-state` (section 5)](#5-create-the-state-and-re-approve-earlier-issues).
+- Prepare the [approvers (section 3)](#3-who-can-approve-and-the-optional-local-list), [labels (section 4)](#4-label-setup) and [`init-state` (section 5)](#5-create-the-state-and-re-approve-earlier-issues).
 - Complete the [24-hour shadow run (section 7)](#7-shadow-rollout) and [review it (section 8.1)](#81-review-the-shadow-run).
 - Pass the [two-process lock test (section 8.2)](#82-two-process-lock-test).
 - Pass the [state-directory restart test (section 8.3)](#83-the-state-directory-survives-a-restart).

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/docs/designs/issue-watcher-setup.md b/docs/designs/issue-watcher-setup.md
index a3be5ea97..56b205e37 100644
--- a/docs/designs/issue-watcher-setup.md
+++ b/docs/designs/issue-watcher-setup.md
@@ -10,21 +10,21 @@ Sections 0 and 9 are enough to switch a repository on and off. Sections 1 to 7 c
 
 ### 0.1 The automatic path
 
-On a host with the Coder template, nothing in sections 2 to 5 is done by hand. The cron entry runs `superclaude issue-watch run-all` (see `docs/designs/issue-watcher-zero-setup-coder-handoff.md` for the line). **Which projects are eligible.** Nothing is added to the IronClaude repository for a project. A project is served when all of these hold:
+On a host with the Coder template, nothing in sections 2 to 5 is done by hand. The cron entry runs `superclaude issue-watch run-all` (see `docs/designs/issue-watcher-zero-setup-coder-handoff.md` for the line). **Which projects are eligible.** Nothing is added to the IronClaude repository for a project. A project is eligible when all of these hold:
 
 - Its owner is `IronbellyOrg` or `IronbellyGroup`. A computer may narrow this with `allowed_owners` in `~/.config/superclaude/issue-watch-defaults.json` and can never widen it: naming any other owner there is `config_invalid`. Personal repositories, other organizations and forks held outside the two are refused, with the reason `foreign_owner` (in a config file, `config_invalid`). The owner is read from the local checkout's `origin`, so a repository that was transferred while its `origin` still names the old owner is not detected.
 - The organization has the `Approved` issue field, and the repository has one Project, or one of several named in the defaults file.
-- Orca has a record of the checkout, the `Coordinator` worktree exists, and the watcher's login has write access or more (GitHub lists role holders only to such a login).
+- Orca has a record of the checkout (one that is not under `/tmp`), the `Coordinator` worktree exists, and the watcher's login has write access or more (GitHub lists role holders only to such a login).
 
 Eligible projects switch themselves on after a passing first run; nobody has to list them. **This includes `IronbellyGroup` projects: after the upgrade, every eligible one on the computer starts by itself too** (unless that computer's `allowed_owners` leaves the organization out).
 
 For every repository Orca knows, the loop does this:
 
-1. Finds or creates the config `~/.config/superclaude/issue-watch.d/<name>.json` (two reads: the launch account and the Project; the generator makes no read of the repository's roster and reads no list). The generated config holds `"approver_roles": "on"`, `"approval_launch_account_allowed": true`, `enabled: false` and neither `approvers_file` nor `approvers_source`: the maintain and admin role holders are read by the watcher itself in every cycle (section 3.2). The `approver_logins` key of the defaults file is still accepted but generation does not use it. A leftover local `<name>-approvers.txt` is never read by a generated config.
-2. Runs the first-run check (config, approvers, trigger label, state, dry run, lock test, restart test). The `approvers` step fails when nobody could approve (`no_approver_evidence`) or the role list cannot be read (`approvers_unreadable`); no label is created then. The trigger label is created here and nowhere else. A passing check sets `enabled` to `true`; a failing one leaves it `false` and the reason is in `<state dir>/first-run.txt`. A config that is already `enabled` is left alone and runs no check.
+1. Finds or creates the config `~/.config/superclaude/issue-watch.d/<name>.json` (two reads: the launch account and the Project; the generator makes no read of the repository's roster and reads no list). The generated config holds `"approver_roles": "on"`, `"approval_launch_account_allowed": true`, `enabled: false` and neither `approvers_file` nor `approvers_source`: the maintain and admin role holders are read by the watcher itself in every cycle (section 3.2). The `approver_logins` key of the defaults file is still accepted but generation does not use it. A config generated this way never reads a leftover local `<name>-approvers.txt`. An existing config is never rewritten, so one that names a local file in `approvers_file` goes on reading it.
+2. Runs the first-run check (config, approvers, trigger label, state, dry run, lock test, restart test). The `approvers` step fails when no one can be shown to be an approver: with the reason `approvers_unreadable` when the role list could not be read, else `no_approver_evidence`. A local list with a usable id passes the step even when the role read fails. After a failed `approvers` step no label is created. The trigger label is created here and nowhere else. A passing check sets `enabled` to `true`; a failing one leaves it `false` and the reason is in `<state dir>/first-run.txt`. A config that is already `enabled` is left alone and runs no check.
 3. Before each child it checks the repository's `Coordinator` worktree (path `/home/coder/workspaces/worktrees/<repo>/Coordinator`, `origin` equal to the repository), the trigger label, the `Approved` field and the Project (the repository has one Project, or several with the defaults map naming the configured one; otherwise the reasons are `no_project`, `project_ambiguous` or `project_mismatch`). A repository that fails is skipped with a reason and nothing is created.
 
-To approve an issue, a person who passes the rule of section 3.1 (holding the maintain or admin role, or listed in a local approvers file) sets the issue field `Approved` to `Yes` (not a label) after the owner has set the Status (Research, Spec, Plan, Implement, Debug or Ready) and the Pipeline (a Ready issue needs one: at None nothing starts). The ship gate is open, so every Pipeline level launches; with the gate set back to closed only Pipeline None launches and other levels end with `level_gated`. The observations that were not run are listed in `docs/designs/sc-issue-launch-level-hook.md` section 19.8. The coordinator moves the Status to `In review` when a run succeeds. A coordinator must be running for each repository (session `COORD-<RepoName>`).
+To approve an issue, a person who passes the rule of section 3.1 (holding the maintain or admin role while `approver_roles` is `"on"`, or on a list that the config reads) sets the issue field `Approved` to `Yes` (not a label) after the owner has set the Status (Research, Spec, Plan, Implement, Debug or Ready) and the Pipeline (a Ready issue needs one: at None nothing starts). The ship gate is open, so every Pipeline level launches; with the gate set back to closed only Pipeline None launches and other levels end with `level_gated`. The observations that were not run are listed in `docs/designs/sc-issue-launch-level-hook.md` section 19.8. The coordinator moves the Status to `In review` when a run succeeds. A coordinator must be running for each repository (session `COORD-<RepoName>`).
 
 Check a host without changing anything: `superclaude issue-watch run-all --dry-run`. It lists each repository and what the sweep would do (`would_generate`, `would_run`, or `skipped` with a reason) and writes no configuration and no `first-run.txt`. A real sweep (without `--dry-run`) exits 75 when another sweep is running; a dry run takes no lock and never does.
 
@@ -131,7 +131,7 @@ Replace every placeholder value. The fields:
 | `project_id` | yes | none | `PVT_` followed by 1 to 64 letters, digits, `_` or `-` |
 | `owner_account_id` | no | absent | A whole number from 1 up to 10^20 minus 1. When present, a cycle whose logged-in account has another id exits 2 with `account_id_mismatch` |
 | `worktree` | yes | none | An absolute path to an existing directory |
-| `approvers_file` | only with `approver_roles` off | none | An absolute path to the local file of section 3 (file mode). Never give both `approvers_file` and `approvers_source`. With `approver_roles` `"on"` a config may give neither: only the role holders approve. With roles off, neither is `config_invalid` |
+| `approvers_file` | when `approver_roles` is off and there is no `approvers_source` | none | An absolute path to the local file of section 3 (file mode). Never give both `approvers_file` and `approvers_source`. With `approver_roles` `"on"` a config may give neither: only the role holders approve. With roles off, neither is `config_invalid` |
 | `approvers_source` | no | none | Retired. The only value the loader accepts is the old IronClaude list: repo `IronbellyOrg/IronClaude`, branch `integration`, path `.github/issue-watch-approvers/<name>.txt` (section 3.7). With `approver_roles` `"on"` it is ignored; with roles off it is still read. Any other repository or branch is `config_invalid` |
 | `approval_excluded_ids` | no | empty | A list of account ids whose approval never counts. It wins over every other source (section 3.1) |
 | `approver_roles` | no | `"off"` | The string `"off"` or `"on"` (not a JSON boolean). `"on"` makes everyone who holds the maintain or admin role on the repository an approver (section 3.1) and allows an approvers file with no ids, or no list at all. Set it to `"on"` only by the procedure of section 3.4 |
@@ -148,13 +148,13 @@ Rules that are easy to miss:
 
 ## 3. Who can approve, and the optional local list
 
-Who may approve is decided by one rule (section 3.1), the same for the watcher's approval check, the Implement re-arm check, `stage-status` and `claim-status`. An approval (the issue field `Approved` set to `Yes`) counts only when it was set by a user account that passes that rule. **A generated config has no list.** The maintain and admin role holders of the repository approve. Three things follow:
+Who may approve is decided by one rule (section 3.1), the same for the watcher's approval check, the Implement re-arm check, `stage-status` and `claim-status`. An approval (the issue field `Approved` set to `Yes`) counts only when it was set by a user account that passes that rule. **A config that the generator writes now has no list.** The maintain and admin role holders of the repository approve. Three things follow:
 
-- Everyone GitHub reports as maintain or admin can approve, including through a team or the organization. Read the holders with `check-config`, and remove one by putting the account id in `approval_excluded_ids`.
+- Everyone GitHub reports as maintain or admin can approve, including through a team or the organization. Read who can approve with `check-config` (with no list, its `approver_gains_authority` lines name every account id that can approve), and remove one by putting the account id in `approval_excluded_ids`.
 - The account the watcher runs as can approve through its own role, unless the config sets `approval_launch_account_allowed` to `false`. A separate agent account gets write access only, or goes in `approval_excluded_ids`.
 - Accepted risk: an agent that shares the owner's login counts as the owner, so it can approve.
 
-A hand-written config may add a static list in a local file, an additional list of accounts whose approval counts. That is **file mode** (`approvers_file`, this section), and anyone running as the same user can edit the file. The retired list in the IronClaude repository is **source mode** (`approvers_source`, section 3.7); new setups do not use it. The text rules below hold for both.
+A config may add a static list in a local file, an additional list of accounts whose approval counts. That is **file mode** (`approvers_file`, this section), and anyone running as the same user can edit the file. The retired list in the IronClaude repository is **source mode** (`approvers_source`, section 3.7); new setups do not use it. The text rules below hold for both.
 
 - One decimal account id per line, for example `1234567`. The id is the number, not the login. No spaces around it and no leading zero.
 - A line that starts with `#` in the first column is a comment. Blank lines are ignored. Any other line makes the whole file invalid.
@@ -213,7 +213,7 @@ A row counts as a role holder only when its `type` is `User` and its `role_name`
 
 **A total roster outage is a cycle-level warning, not only per-candidate denials.** When the rule is on and the roster is unreadable, the cycle writes one `warning` line with the reason `approver_roles_unreadable` before it looks at any issue (the keys `role_read_kind`, and `wait_s` for a rate limit). With a list the cycle does not stop. Each role-only approval is denied, and its decision line carries the detail `roles_unreadable`. `superclaude issue-watch status` shows the latest such warning: the line `approver roles unreadable: <kind>` (with `(wait <n>s)` for a rate limit), and the key `approver_roles_warning` of `status --json` (`null` when the last cycle wrote none). A cycle that wrote no such warning clears it.
 
-**A config with no list stops instead.** After the warning and the cleanup of old entries it looks for no issue and launches nothing: a rate limit ends it with exit 5 and stores the wait GitHub asked for; any other failure ends it with exit 3, `approvers_unreadable`, which makes the sweep unhealthy. No copy of the roles is kept, because an editable file would then grant authority. No approval is lost: the next good cycle judges the issue's event history again. During setup, an unreadable account or Project writes no config, and an unreadable role list leaves the config `enabled: false` (the `approvers` step, retried after an hour).
+**A config with no list stops instead.** After the warning and the cleanup of old entries it looks for no issue and launches nothing: a rate limit ends it with exit 5, and a real cycle stores the wait GitHub asked for (3600 seconds when GitHub gives no usable time); any other failure ends it with exit 3, `approvers_unreadable`, which makes the sweep unhealthy. No copy of the roles is kept, because an editable file would then grant authority. No approval is lost: the next good cycle judges the issue's event history again. During setup, an unreadable account or Project writes no config, and an unreadable role list leaves the config `enabled: false` (the `approvers` step, retried after an hour).
 
 **Staleness bound.** A person who is demoted stops approving at the next cycle that starts after the change is visible to GitHub: at most one cron period plus 240 s (the cycle deadline). GitHub's own delay between a role change and the list reflecting it was not measured (gate U-6, section 3.6).
 
@@ -231,7 +231,7 @@ After `configuration is valid`, `state_dir` and, in file mode, `approvers_file m
 - With no list, the two kinds of `..._without_role` line below are not printed.
 - When readable: `approvers_file_ids_without_role: <n>` with one `approvers_file_id_without_role: <id>` line for each such id (people on the file who hold no role: the residue to prune), then `approver_gains_authority_count: <n>` with one `approver_gains_authority: <id>` line each, and `approver_loses_authority_count: <n>` with one `approver_loses_authority: <id>` line each. These are the ids whose answer changes when the rule goes from `off` to `on`.
 - When not readable: `approvers_file_ids_without_role: unknown (<kind>)` and `transition: incomplete (<kind>)`.
-- `warning: no_approver_evidence`: under the config's own `approver_roles` setting, none of the listed ids and role holders may approve (all excluded, none readable, or none at all), so as it stands nobody can approve.
+- `warning: no_approver_evidence`: under the config's own `approver_roles` setting, none of the listed ids and role holders can be shown to be an approver (for example all are excluded, the role list is unreadable, or there are none).
 - `warning: approver_is_launch_account (role)`: a config with no list, where the account named by `owner_account_id` can approve through its own role.
 - `warning: approver_roles_on_unreadable`: `approver_roles` is `on` and the read was not `readable`.
 
@@ -248,7 +248,7 @@ Do these steps in this order, for each host that runs a watcher:
 5. The owner reads the report and answers in chat. Only after that answer does the agent set `"approver_roles": "on"` in that host's configuration file. The configuration file is the only record of this; nothing else is created.
 6. Watch `superclaude issue-watch status` and the audit log for `approver_roles_unreadable` warnings and for decision lines whose `approver_detail` is `roles_unreadable`. One such warning per cycle means the roster read is failing; accounts on the approvers file still approve.
 
-**Rollback.** Set `approver_roles` to `"off"` (or remove the key). The next cycle gives the earlier answers; no code is removed.
+**Rollback.** Set `approver_roles` to `"off"` (or remove the key). The next cycle gives the earlier answers; no code is removed. This works only for a config that names a list. With roles off, a config with neither `approvers_file` nor `approvers_source` is `config_invalid`, so give it an `approvers_file` first.
 
 ### 3.5 Accepted gap: a stored plan approval
 
@@ -287,19 +287,23 @@ With `approvers_source` and `approver_roles` off, the static list is the file `.
 
 The three lists are `IronClaude.txt`, `Coder.txt` and `GFxAI.txt` under `.github/issue-watch-approvers/`.
 
-**Before the first upgrade, check the roles.** The moment a computer runs the new version, a config with roles on stops reading the list: **a listed approver who holds no maintain or admin role stops being an approver on that computer at once.** Eligible `IronbellyGroup` projects also start by themselves from that moment (section 0.1).
+**Before the first upgrade, check the roles.** The moment a computer runs the new version, a config with roles on that names one of these lists stops reading it: **a listed approver who holds no maintain or admin role stops being an approver on that computer at once.** After the upgrade, eligible projects that had no list, `IronbellyGroup` projects included, also start by themselves, unless the computer's `allowed_owners` leaves their organization out (section 0.1).
 
 Do these steps in order. Each has a gate; do not go on until it holds.
 
 1. **Name the computers.** Write down every computer that runs a watcher, with the GitHub login it uses. *Gate:* at most one watching computer per login. If there are two, switch one off first.
-2. **Take a baseline on each computer, with the installed version.** Run `superclaude issue-watch check-config --roles --config <file>` for each config and `superclaude issue-watch run-all --dry-run`. Record the holder count, the listed ids without a role, whether roles are on, the source's repository and branch, the projects marked `would_generate`, and the computer's `allowed_owners`. Neither command prints `allowed_owners`: read `issue-watch-defaults.json` in the config directory.
-3. **Settle the gaps.** One row per listed id of each of the three lists: holds the role, or does not. *Gates:* (a) each id without the role is given maintain by an administrator, or the owner says in chat that they need not approve; (b) each config that names the retired source with roles off or absent gets `"approver_roles": "on"` from a person, after the owner's go (section 3.4), and `check-config` then prints `approver_roles_read: readable`; (c) a source that is not the retired one is changed or removed by a person, and `allowed_owners` names nothing outside `IronbellyOrg` and `IronbellyGroup` (the new version refuses both).
+2. **Take a baseline on each computer, with the installed version.** Run `superclaude issue-watch check-config --roles --config <file>` for each config and `superclaude issue-watch run-all --dry-run`. Record the holder count, the listed ids without a role, whether roles are on, the source's repository and branch, the projects marked `would_generate` or `skipped foreign_owner`, each config's `repo`, and the computer's `allowed_owners`. An `IronbellyGroup` project can show as `foreign_owner` on the old version and start after the upgrade; the line gives only the project's name, so look up its owner. Neither command prints a config's `repo` or the `allowed_owners`: read the config file, and `issue-watch-defaults.json` in the config directory. With no such file or key, the old version serves `IronbellyOrg` only and the new version serves both organizations.
+3. **Settle the gaps.** One row per listed id of each of the three lists: holds the role, or does not. *Gates:* (a) each id without the role is given maintain by an administrator, or the owner says in chat that they need not approve; (b) each config that names the retired source with roles off or absent gets `"approver_roles": "on"` from a person, after the owner's go (section 3.4), and `check-config` then prints `approver_roles_read: readable`; (c) a person replaces a source that is not the retired one with a local `approvers_file` or with the retired source (do not only delete it: the old version refuses a config with neither), and no config's `repo` and no `allowed_owners` entry names an owner outside `IronbellyOrg` and `IronbellyGroup`. The new version refuses all three.
 4. **Upgrade every computer**, the Coder template included. An enabled config never repeats its first run, so check by hand. *Gate per computer:* after the upgrade `superclaude issue-watch run-all --dry-run` exits 0; for every enabled config `check-config` exits 0 and prints no `no_approver_evidence`; a config that named the retired source prints the `ignored` note, and one cycle's audit line has no `approvers_commit`. A dry run during a stored rate-limit wait exits 0 without reading any config: run it again after the wait.
-5. **Prove it once.** On a project with no list in IronClaude, the automatic setup ends enabled, a dry run would launch an issue a maintain holder approved, and an approval by a write-only account gives `not_approved`.
+5. **Prove it once.** On a project with no list in IronClaude, the automatic setup ends with `"enabled": true` in the config. Then run `superclaude issue-watch once --dry-run --config <file>`: for an issue a maintain holder approved it prints `would_launch: <issue number>`, and the decision line of an issue approved by a write-only account has the reason `not_approved`. A dry run stops at the first issue it would launch, so run it again if the other issue has no decision line yet. The project is enabled, so a timed sweep can launch the approved issue for real.
 6. **The owner confirms the written list of computers** from step 1, each marked as upgraded and checked. *Gate:* any computer that is not confirmed blocks the next step.
-7. **Delete the three lists** (a later pull request) and watch one cycle per computer. A forgotten computer on the old version uses its saved copy for at most 3600 seconds, then exits 3 with `approvers_unreadable`: an error, not silence. Retire leftover local `<name>-approvers.txt` files of projects that no longer read them by renaming them with a dated suffix, never by deleting them.
+7. **Delete the three lists** (a later pull request) and watch one cycle per computer. On a forgotten computer with the old version, a config that names one of the lists uses its saved copy for at most 3600 seconds, then its cycles exit 3 with `approvers_unreadable`: an error, not silence. Retire leftover local `<name>-approvers.txt` files of projects that no longer read them by renaming them with a dated suffix, never by deleting them.
 
-**Going back.** Until the lists are deleted the old version still works for old configs. It refuses a config that was generated without a list (`config_invalid`), while its sweep can still say clean. For a project that has one of the three list files, a person adds `approvers_source` to such a config by hand; that works only while the lists exist. A project the new version set up without a list (a new `IronbellyGroup` one, for example) has no list file: on the old version give it a local `approvers_file` (section 3), or switch it off.
+**Going back.** Here the old version means the one just before this change. Until the lists are deleted it still works for old configs. It refuses a config that names no list (`config_invalid`), while its sweep can still say clean. So a project that the new version set up does not run on the old version until a person edits its config:
+
+- **The project has one of the three list files:** add `approvers_source` (section 2) to its config. That works only while the lists exist.
+- **The project has no list file:** add a local `approvers_file` (section 3) to its config.
+- **The project belongs to `IronbellyGroup`:** it needs one thing more. The old version's built-in owner list is `IronbellyOrg` only, so its sweep skips the project as `foreign_owner` unless `allowed_owners` in that computer's `issue-watch-defaults.json` names it. Write both names, `["IronbellyOrg", "IronbellyGroup"]`, because the key replaces the built-in list.
 
 ## 4. Label setup
 
@@ -536,7 +540,7 @@ While the file exists, `status` goes unhealthy (exit 1) once 900 seconds have pa
 
 The `discovery_count` warning and the skip counts that `status` shows (section 10.4) are information: they never change an exit code.
 
-`run-all` prints one line per repository and one overall line. A repository outside the two organizations (or left out by this computer's `allowed_owners`) is `skipped foreign_owner`, with the reason text; that is not a fault. A sweep that skips a config as `config_invalid` or `config_unreadable` ends `sweep: unhealthy (a config was refused)` with exit 1.
+`run-all` prints the result of each repository it considered and then one overall line. A repository outside the two organizations (or left out by this computer's `allowed_owners`) is `skipped foreign_owner`, with the reason text; that is not a fault. A sweep that skips a config as `config_invalid` or `config_unreadable` ends `sweep: unhealthy (a config was refused)` with exit 1.
 
 What to do for each:
 
@@ -868,7 +872,7 @@ out=$(superclaude issue-watch status) || echo "issue watcher needs attention: $o
 - Only `audit.jsonl` and `audit.jsonl.1` are read, and at most 256 KiB of them. After a rotation the window can be cut: `status --json` then shows `evidence` `limited` or `short`, and an undecided window never raises the alert.
 - The discovery warning (`last_discovery.warning`, true at 80 or more) and the skip counts (`skip_counts`) are information only. They never change the exit code of `status`, never raise either alert rule and never remove the trigger label from an issue.
 - Some cycles never reach the audit log, so the three-bad-cycles rule cannot see them. Not in `audit.jsonl`: exit 1 `cycle_crashed`, exit 2 from loading the configuration, exit 6 `state_dir_unwritable` (these three go to stderr only), any `OSError` while rotating or appending, and a cycle killed in the middle. The store stamp is saved before the audit lines are appended, so a failure to append only the audit lines can leave the age fresh. The age rule is the guard for all of these, because it needs a completed cycle in the last 900 seconds.
-- Under `run-all`, the sweep writes no `cycle` line for some repositories, and only the age rule covers them, at the pace of the sweep: `account_rate_wait` while the account waits for its rate limit (`dispatch.py` lines 400 to 401), a repository that is not enabled or whose configuration is unreadable or invalid, and a failed pre-check (`dispatch.py` lines 447 to 463), `loop_cap` when a sweep runs out of time (`dispatch.py` lines 412 to 413 and 470 to 471), and a tick dropped by `flock -n` while the previous sweep still runs (the cron entry of `issue-watcher-zero-setup-coder-handoff.md`, line 23). A child that is killed during a sweep (`dispatch.py` lines 486 to 487) is covered by the exit code of `run-all` as well: it prints `sweep: unhealthy (a child failed)` and exits 1 (`_report` in `cli.py`). The cron entry of the zero-setup handoff writes that output to a log and mails nothing, so a monitor has to read that log or the exit code of `run-all`. These line numbers were read in this checkout and move when the files change; find the code by the name beside each number.
+- Under `run-all`, the sweep writes no `cycle` line for some repositories, and only the age rule covers them, at the pace of the sweep: `account_rate_wait` while the account waits for its rate limit (`dispatch.py` lines 400 to 401), a repository that is not enabled, a configuration that is unreadable or invalid (the exit code of `run-all` covers this one too: `sweep: unhealthy (a config was refused)`, exit 1), and a failed pre-check (`dispatch.py` lines 447 to 463), `loop_cap` when a sweep runs out of time (`dispatch.py` lines 412 to 413 and 470 to 471), and a tick dropped by `flock -n` while the previous sweep still runs (the cron entry of `issue-watcher-zero-setup-coder-handoff.md`, line 23). A child that is killed during a sweep (`dispatch.py` lines 486 to 487) is covered by the exit code of `run-all` as well: it prints `sweep: unhealthy (a child failed)` and exits 1 (`_report` in `cli.py`). The cron entry of the zero-setup handoff writes that output to a log and mails nothing, so a monitor has to read that log or the exit code of `run-all`. These line numbers were read in this checkout and move when the files change; find the code by the name beside each number.
 - Several repositories. Under zero-setup `run-all`, check each repository: run `superclaude issue-watch status --config <file>` for every `*.json` file in `<config dir>/issue-watch.d/` (not an old sibling `<name>-approvers.txt` or its `.retired-<date>` rename, which a host that moved to source mode may still hold) and raise the alert when any call exits non-zero. The default config directory is `~/.config/superclaude` (owner decision OQ-I2: the runbook loop, no new mode of `status`):
 
   ```bash

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=scope at=docs/designs/issue-watcher-setup.md:283 anchor=src/superclaude/cli/issue_watch/predicates.py:309 chk=nynn family=source-mode-launch-role fix=say that source mode runs only with roles off, so the dropped account cannot approve by role either covers="It states that everyone GitHub reports as maintain or admin can approve" first=start origin=inherited: Section 3.7 says the account the watcher runs as, dropped from the retired list, can still approve through its role; the list is now read only with roles off, where nobody approves by role. The task-added sentence "approver_roles off" makes the older sentence false.
F1.2 sev=blocking trigger=B2 ac=T8.AC3 at=docs/designs/issue-watcher-setup.md:186 anchor=src/superclaude/cli/issue_watch/predicates.py:305 chk=nynn family=local-edit-table-exclusions fix=say it adds nobody new, only removes an approver or restores one who holds the role or is on a list the config reads first=A1 origin=new: With a local list, removing an excluded id restores a listed account that holds no role, and the same change can remove an approver.
F2.3 sev=blocking trigger=B2 ac=T8.AC5 at=docs/designs/issue-watcher-setup.md:302 anchor=docs/testing/v6.4.0/sysop/E03-issue-watch.md:458 chk=nynn family=rollback-group-project-owner fix=add that the old version serves only IronbellyOrg unless the computer's allowed_owners in issue-watch-defaults.json also names IronbellyGroup, so an IronbellyGroup project needs that entry as well as the local list first=A2 origin=fix-induced: The way back says to give a new IronbellyGroup project a local approvers_file on the old version, but the old version's built-in owner list is IronbellyOrg only, so its sweep still skips the project as foreign_owner.

Saved-probe re-check hit locations (may be empty): 
186:| Change `approval_excluded_ids` or `approval_launch_account_allowed` | Adds nobody new: it can only remove an appro
283:- **The launch account is dropped from the list.** The list file is shared by every host, so it cannot leave out eac
302:**Going back.** Here the old version means the one just before this change. Until the lists are deleted it still wor
306:- **The project belongs to `IronbellyGroup`:** it needs one thing more. The old version's built-in owner list is `Ir


Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F3.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
