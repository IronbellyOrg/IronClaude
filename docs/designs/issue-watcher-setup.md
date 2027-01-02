# Issue watcher: owner setup and runbook

## 0. Purpose and status

This runbook is for the owner of the issue watcher. On a host built from the Coder template the watcher sets each repository up on its own: the cron entry runs `superclaude issue-watch run-all`, which creates the repository's configuration file (it holds no approvers list: the people with the maintain or admin role on the repository approve), runs the first-run check (`src/superclaude/cli/issue_watch/first_run.py`, which writes `<state dir>/first-run.txt` and sets `enabled` to `true` when every step passes) and then starts one `once` child per enabled repository. Section 0.1 lists those steps and says how to switch a repository on and off. The hand steps of sections 2 to 7 are the fallback: use them on a host without the template, or to set up one repository yourself. The design is [issue-watcher.md](issue-watcher.md).

Switching on is automatic after the first-run check. One check stays yours: the live-test record `docs/designs/issue-watcher-live-test.md` (section 8.5), which you read once before the first real cycle (owner decision of 2026-11-18, `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` lines 106 and 107, kept for issue 823 on 2026-12-04). The agent that runs the live test (follow-up FU-1, section 14) writes the record during FU-1 from what it observed, you give your go in chat, and the implementation does not write it. This is an owner check and not a gate that the code enforces: the first-run check does not read the record.

Sections 0 and 9 are enough to switch a repository on and off. Sections 1 to 7 cover pre-flight, the hand setup and the shadow run; sections 8 to 16 cover the step before cron, the kill switch, exit codes, recovery, alerting, the rules while enabled, the deployment gate, the residual risks and the rollout checklist. Section 17 points back to section 0.1.

### 0.1 The automatic path

For a new project, first run `superclaude project-setup check` in its checkout ([project setup](project-setup.md)): it lists what the project still lacks.

On a host with the Coder template, nothing in sections 2 to 5 is done by hand. The cron entry runs `superclaude issue-watch run-all` (see `docs/designs/issue-watcher-zero-setup-coder-handoff.md` for the line). **Which projects are eligible.** Nothing is added to the IronClaude repository for a project. A project is eligible when all of these hold:

- Its owner is `IronbellyOrg` or `IronbellyGroup`. A computer may narrow this with `allowed_owners` in `~/.config/superclaude/issue-watch-defaults.json` and can never widen it: naming any other owner there is `config_invalid`. Personal repositories, other organizations and forks held outside the two are refused, with the reason `foreign_owner` (in a config file, `config_invalid`). The owner is read from the local checkout's `origin`, so a repository that was transferred while its `origin` still names the old owner is not detected.
- The organization has the `Approved` issue field, and the repository has one Project, or one of several named in the defaults file.
- Orca has a record of the checkout (one that is not under `/tmp`), the `Coordinator` worktree exists, and the watcher's login has write access or more (GitHub lists role holders only to such a login).

Eligible projects switch themselves on after a passing first run; nobody has to list them. **This includes `IronbellyGroup` projects: after the upgrade, every eligible one on the computer starts by itself too** (unless that computer's `allowed_owners` leaves the organization out).

For every repository Orca knows, the loop does this:

1. Finds or creates the config `~/.config/superclaude/issue-watch.d/<name>.json` (two reads: the launch account and the Project; the generator makes no read of the repository's roster and reads no list). The generated config holds `"approver_roles": "on"`, `"approval_launch_account_allowed": true`, `enabled: false` and neither `approvers_file` nor `approvers_source`: the maintain and admin role holders are read by the watcher itself in every cycle (section 3.2). The `approver_logins` key of the defaults file is still accepted but generation does not use it. A config generated this way never reads a leftover local `<name>-approvers.txt`. An existing config is never rewritten, so one that names a local file in `approvers_file` goes on reading it.
2. Runs the first-run check (config, approvers, trigger label, state, dry run, lock test, restart test). The `approvers` step fails when no one can be shown to be an approver: with the reason `approvers_unreadable` when the role list could not be read, else `no_approver_evidence`. A local list with a usable id passes the step even when the role read fails. After a failed `approvers` step no label is created. Inside the watcher, the trigger label is created here and nowhere else; `superclaude project-setup apply` ([project setup](project-setup.md)) can also create it. A passing check sets `enabled` to `true`; a failing one leaves it `false` and the reason is in `<state dir>/first-run.txt`. A config that is already `enabled` is left alone and runs no check.
3. Before each child it checks the repository's `Coordinator` worktree (path `/home/coder/workspaces/worktrees/<repo>/Coordinator`, `origin` equal to the repository), the trigger label, the `Approved` field and the Project (the repository has one Project, or several with the defaults map naming the configured one; otherwise the reasons are `no_project`, `project_ambiguous` or `project_mismatch`). A repository that fails is skipped with a reason and nothing is created.

To approve an issue, a person who passes the rule of section 3.1 (holding the maintain or admin role while `approver_roles` is `"on"`, or on a list that the config reads) sets the issue field `Approved` to `Yes` (not a label) after the owner has set the Status (Research, Spec, Plan, Implement, Debug or Ready) and the Pipeline (a Ready issue needs one: at None nothing starts). The ship gate is open, so every Pipeline level launches; with the gate set back to closed only Pipeline None launches and other levels end with `level_gated`. The observations that were not run are listed in `docs/designs/sc-issue-launch-level-hook.md` section 19.8. The coordinator moves the Status to `In review` when a run succeeds. A coordinator must be running for each repository (session `COORD-<RepoName>`).

Check a host without changing anything: `superclaude issue-watch run-all --dry-run`. It lists each repository and what the sweep would do (`would_generate`, `would_run`, or `skipped` with a reason) and writes no configuration and no `first-run.txt`. A real sweep (without `--dry-run`) exits 75 when another sweep is running; a dry run takes no lock and never does.

**Switch a repository on.** At first setup, do nothing: when the first-run check passes, the config gets `enabled: true` and the same sweep goes on to start that repository's `once` child. That is why the owner check comes first: read the live-test record (section 8.5) before `run-all` can run on a timer, because the first sweep that finds a passing first-run check starts a real cycle for that repository. On a Coder-template host the template installs the crontab with the `run-all` line at every boot (`docs/designs/issue-watcher-zero-setup-coder-handoff.md`, row R6), so the entry can already exist: read the record before a build that contains `run-all` is deployed to the host, and look at the entry with `crontab -l`. On another host, read it before you install the entry. To switch a repository on again after you switched it off, remove its `DISABLED` file; if you switched it off with `"enabled": false` after a passed first-run check, doing nothing never switches it back on (`run-all` retries only a failed report), so set `"enabled": true` in its config by hand. Read `<state dir>/first-run.txt` for the result of the check. A generated config names its own state directory in its `state_dir` line; by default it is `~/.local/state/superclaude/issue-watch/<name>`.

**Switch a repository off.** Two ways, and only the first one holds in every case:

- Create a file named `DISABLED` in that repository's state directory (the `DISABLED` file of section 9; section 9 shows the default state directory of a hand-written config, and a generated config names its own). The `once` child checks for the file right after it takes its lock, so it ends with exit 0 and the reason `disabled` and starts nothing. `run-all` does not read the file itself: the sweep still runs and the other repositories are not affected. Remove the file to switch the repository on again.
- Set `"enabled": false` in the repository's config. The sweep then skips that repository with the reason `not_enabled`. This holds only while no failed first-run report exists: `run-all` retries a disabled config whose `first-run.txt` starts with `first-run: failed` (a failure at the `config` step on every sweep, a failure at a later step once 3600 seconds have passed since the report was written), and a retry that passes sets `enabled` to `true` again. A report that starts with `first-run: passed` is not retried.

The live-test record captures none of these switch steps: each is not captured in the live-test record, and the text above comes from the code (section 14.1.1).

The manual commands of sections 2 to 5 remain valid as a fallback: write the config and approvers file by hand, run `superclaude issue-watch check-config` and `init-state`, create the trigger label with `gh label create`, and approve with the `Approved` field (not a label). Leave `labels.approval` out of the config: the loader rejects it. A hand-written config is left alone by the generator.

> **Amended 2026-12-01 (issue 949):** where this record says the claim launches or starts the agent for `worktree` or `full`, the claim now writes a handoff record and the project's primary coordinator starts the one work agent with `worker-start`; see the amendment in `docs/designs/sc-issue-claim-pipeline-flag.md` section 19. Level `none` is unchanged.

## 1. Pre-flight

Do these checks first. Each one fails early and cheaply, before the watcher makes a single call.

### 1.1 GitHub login and scopes

```bash
gh auth status
```

This must show a logged-in account for github.com. That account is the login the watcher runs as: it is the only assignee the watcher accepts on an issue (section 6). The watcher also reads the Project that holds the issues. If that read fails, add the scope and log in again in the browser:

```bash
gh auth refresh -s read:project
```

A cycle that cannot read the Project exits 3 (section 10). Neither command above is repository-scoped, so neither carries `--repo`.

The watcher also reads each candidate's blocker list, `GET repos/<R>/issues/<N>/dependencies/blocked_by`; include this read in the token scope list of issue 815. The permission a token needs for it is not proven. A list that cannot be read does not stop a start: it writes a `blockers_unreadable` warning (section 10.2).

**Optional: a read-only token for the reads.** With no token nothing below applies. With one, every GitHub read the watcher makes runs with it, except one: `check-config` also reads the `gh` login's own account, to compare the two. The two writes, the approval-cancelled comment and the creation of the trigger label, still use the `gh` login above, so the watcher process as a whole can still write (issue 815). This has not been run with a real token.

Set it up:

- Create a fine-grained token in GitHub, on the same account that `gh auth status` shows, owned by the organization. One token covers one organization only.
- Deliver it as a Coder user secret to the file `~/.config/superclaude/issue-watch-read-token`, mode 600, or set the environment variable `SUPERCLAUDE_ISSUE_WATCH_READ_TOKEN`. Cron's environment holds only `PATH` and `HOME`, so under cron use the file. The variable wins over the file.
- Never put the value in the crontab, a configuration file or the repository.

A token file that is unreadable, empty or malformed, or a variable that holds only spaces or a malformed value, stops `once`, `run-all` and `check-config` with exit 2 (`config_invalid`). A variable set to the empty string counts as not set: the file is then tried, and with no file the reads use the login.

Expected permissions. They are **unproven** until a live run:

| Level | Permission (read only) | Used for |
|---|---|---|
| Repository | Metadata | The collaborator list (GitHub's REST documentation) |
| Repository | Issues | The issue list, events, comments, the re-read, the blocked-by list above and the label list |
| Repository | Contents | The approvers list file |
| Organization | Projects | The Project items and the Projects lookup |
| Organization | Issue Fields | The `Approved` field check (GitHub's REST documentation) |

Live check, run as the cron user with the cron job's environment, before you rely on the token. Add `--config <path>` to `check-config` and `once` when the configuration is not at the default path (generated configs are in `~/.config/superclaude/issue-watch.d/`). Cron's `PATH` does not hold the Orca shim, so give `run-all` the same `--orca <absolute path>` as the crontab line.

1. `superclaude issue-watch check-config` must print `poll_read_token: file` (or `environment`). Without that line the token is not in use and the check proves nothing. It also exits 2 when the token's account is not shown to be the `gh` login's account. Only this command compares the two, so run it after every change of the token: a token of another account stops a cycle with `account_id_mismatch` when `owner_account_id` is set, and otherwise makes the watcher look for the wrong assignee and repeat the cancelled-approval comment.
2. `superclaude issue-watch run-all --dry-run --orca <absolute path>` must show `would_run` for each repository you expect to run. Only this command makes the label, issue-field and Projects reads.
3. `superclaude issue-watch once --dry-run` on a repository with an approved test issue. Read the audit log for any failed read or skipped issue: a missing permission can skip an issue instead of stopping the poll.

Renew the token before it expires. With a token in use, `run-all` first makes one own-account read with it, unless an account rate wait is stored, and exits 3 (`gh_auth_failed`) when GitHub refuses the token (HTTP 401), so an expired or revoked token does not end in a clean sweep. Other failures of that read do not stop the sweep, and a token that only lacks a permission is not caught this way: run the live check above.

Roll back: remove the file and the variable, and delete the Coder user secret that delivers them.

### 1.2 The Orca CLI

The watcher looks for `orca-ide` first and then `orca` on the `PATH`. Find which one you have:

```bash
command -v orca-ide || command -v orca
```

The watcher accepts a binary only if its answer to the next command lists a topic named `orca-cli`. Run it with the name you found (use `orca` in place of `orca-ide` if that is the one):

```bash
orca-ide skills list --json
```

Read the reply and confirm that an entry named `orca-cli` is in it. Owner check: this runbook does not state the shape of Orca's reply. If no binary passes, a real cycle that reaches a launch ends exit 2 with `orca_not_found`.

### 1.3 The worktree and its origin

The claim session starts in one worktree, the `worktree` value of your configuration file (section 2). It must exist and its `origin` must be the fork:

```bash
git -C /absolute/path/to/worktree remote get-url origin
```

The output must name `IronbellyOrg/IronClaude` on github.com. `check-config` only tests that the worktree is an existing directory. The origin is checked by the cycle itself, which ends exit 2 with `origin_mismatch` when it differs, so run this check by hand now rather than learn it from the first dry run.

### 1.4 The watcher's own check

The watcher runs on Linux only: `once`, `check-config`, `init-state`, `reset` and `run-all` exit 2 on any other platform. (`status` and `slo` do not check the platform.) Confirm the command is installed:

```bash
superclaude issue-watch --help
```

It lists seven commands: `check-config`, `init-state`, `once`, `reset`, `run-all`, `slo` and `status`. `run-all` is the one the cron entry runs on a Coder-template host (section 0.1); the others are the single-repository commands that the hand steps and the checks below use. Then validate your setup:

```bash
superclaude issue-watch check-config
```

It writes nothing. Exit 0 means the configuration, the worktree directory and any approvers list are valid; it prints `configuration is valid`, the state directory, for a local list its modification time (in source mode the three source lines of section 3.3 instead; with no list, neither) and then the approver lines of section 3.3. `check-config --roles` also reads the repository's roster of people who hold the maintain or admin role (section 3.2). A failure is a one-line reason on stderr and exit 2, or exit 3 (`approvers_unreadable`) in source mode when the list cannot be read. On a hand setup the configuration file and the approvers file do not exist yet, so come back to this step at the end of section 3.

## 2. The configuration file

The default path is `~/.config/superclaude/issue-watch.json`. Every command takes `--config <path>` to read another file, and a leading `~` in that option is expanded. The file is JSON, so it cannot hold comments. All behaviour comes from this file: there are no flags for the labels, the project, the worktree, the approvers file or the state directory.

```json
{
  "schema_version": 1,
  "enabled": false,
  "labels": {
    "trigger": "issue-watch:trigger"
  },
  "project_id": "PVT_REPLACE_WITH_PROJECT_NODE_ID",
  "owner_account_id": 1234567,
  "worktree": "/home/coder/workspaces/worktrees/IronClaude/issue-watch",
  "approvers_file": "/home/coder/.config/superclaude/issue-watch-approvers.txt",
  "state_dir": "/home/coder/.local/state/superclaude/issue-watch"
}
```

Replace every placeholder value. The fields:

| Field | Required | Default | Rule |
|---|---|---|---|
| `schema_version` | yes | none | The integer `1` |
| `enabled` | no | `false` | A JSON boolean. `false` makes `once` exit 0 with `not_enabled` before any external call; `once --dry-run` ignores it |
| `labels.trigger` | no | `issue-watch:trigger` | 1 to 50 characters, no control character, no comma, no double quote, not starting with a dash; matched exactly, case-sensitive |
| `labels.approval` | no | none | Do not set it. The approval is the issue field `Approved` set to `Yes` (R35), not a label. A config that sets this key is rejected with `config_invalid` (`labels.approval is the Approved issue field now (R35); remove the key`) |
| `project_id` | yes | none | `PVT_` followed by 1 to 64 letters, digits, `_` or `-` |
| `owner_account_id` | no | absent | A whole number from 1 up to 10^20 minus 1. When present, a cycle whose logged-in account has another id exits 2 with `account_id_mismatch` |
| `worktree` | yes | none | An absolute path to an existing directory |
| `approvers_file` | when `approver_roles` is off and there is no `approvers_source` | none | An absolute path to the local file of section 3 (file mode). Never give both `approvers_file` and `approvers_source`. With `approver_roles` `"on"` a config may give neither: only the role holders approve. With roles off, neither is `config_invalid` |
| `approvers_source` | no | none | Retired. The only value the loader accepts is the old IronClaude list: repo `IronbellyOrg/IronClaude`, branch `integration`, path `.github/issue-watch-approvers/<name>.txt` (section 3.7). With `approver_roles` `"on"` it is ignored; with roles off it is still read. Any other repository or branch is `config_invalid` |
| `approval_excluded_ids` | no | empty | A list of account ids whose approval never counts. It wins over every other source (section 3.1) |
| `approver_roles` | no | `"off"` | The string `"off"` or `"on"` (not a JSON boolean). `"on"` makes everyone who holds the maintain or admin role on the repository an approver (section 3.1) and allows an approvers file with no ids, or no list at all. Set it to `"on"` only by the procedure of section 3.4 |
| `approval_launch_account_allowed` | no | `true` | A JSON boolean. By default the launch account approves through its role when it holds maintain or admin (section 3.1); `false` opts out |
| `state_dir` | no | `${XDG_STATE_HOME:-$HOME/.local/state}/superclaude/issue-watch/` | An absolute path, not on a network filesystem (nfs, nfs4, cifs, smb3, sshfs, fuse.sshfs, 9p); the check is skipped if the mount table cannot be read |

Rules that are easy to miss:

- The `repo` key (default `IronbellyOrg/IronClaude`) must name a repository of `IronbellyOrg` or `IronbellyGroup`; anything else is `config_invalid`.
- Unknown keys are rejected, at the top level and inside `labels`, with exit 2 `config_invalid`. A typo such as `enable` fails loudly instead of leaving the default in place.
- A `~` or `$HOME` inside a JSON value is not expanded. `worktree`, `approvers_file` (when used) and `state_dir` must be written out as absolute paths.
- Labels must not contain a comma or a double quote, because the label is passed to the GitHub CLI's issue list filter, which splits on commas.
- `project_id` is the node id of the GitHub Project, not the project number. Owner action to verify: `gh project view <number> --owner IronbellyOrg --format json` is expected to print it as a value starting with `PVT_` (this needs the `read:project` scope of section 1.1). The design does not verify that prefix for your Project (follow-up FU-3). `check-config` checks only the shape of the value, so a wrong id shows up first in the shadow run of section 7, not in `check-config`.

## 3. Who can approve, and the optional local list

Who may approve is decided by one rule (section 3.1), the same for the watcher's approval check, the Implement re-arm check, `stage-status` and `claim-status`. An approval (the issue field `Approved` set to `Yes`) counts only when it was set by a user account that passes that rule. **A config that the generator writes now has no list.** The maintain and admin role holders of the repository approve. Three things follow:

- Everyone GitHub reports as maintain or admin can approve, including through a team or the organization. Read who can approve with `check-config` (with no list, its `approver_gains_authority` lines name every account id that can approve), and remove one by putting the account id in `approval_excluded_ids`.
- The account the watcher runs as can approve through its own role, unless the config sets `approval_launch_account_allowed` to `false`. A separate agent account gets write access only, or goes in `approval_excluded_ids`.
- Accepted risk: an agent that shares the owner's login counts as the owner, so it can approve.

A config may add a static list in a local file, an additional list of accounts whose approval counts. That is **file mode** (`approvers_file`, this section), and anyone running as the same user can edit the file. The retired list in the IronClaude repository is **source mode** (`approvers_source`, section 3.7); new setups do not use it. The text rules below hold for both.

- One decimal account id per line, for example `1234567`. The id is the number, not the login. No spaces around it and no leading zero.
- A line that starts with `#` in the first column is a comment. Blank lines are ignored. Any other line makes the whole file invalid.
- At least one id, unless `approver_roles` is `"on"`: then a file that holds only comment lines and blank lines is valid, because the role holders approve without being listed. Duplicates are merged.
- It must be a regular file (a symlink is refused), owned by the user that runs the watcher, and not writable by group or other.

A safe way to create it, with the owner as the only approver (replace the id):

```bash
mkdir -p ~/.config/superclaude
printf '%s\n' '# approvers for the issue watcher' '1234567' > ~/.config/superclaude/issue-watch-approvers.txt
chmod 600 ~/.config/superclaude/issue-watch-approvers.txt
```

How to find an account id is an owner action to verify, because the design does not state it. The watcher itself reads the id of the logged-in account from `gh api user`, so `gh api user --jq .id` is expected to print your own id. For another person, `gh api users/<login> --jq .id` is expected to work but is not verified here. Compare the number you get with the account before you trust it.

`check-config` prints the file's modification time (UTC) and the number of ids, and with it the approver lines of section 3.3. Note the time and the count after each deliberate edit, so that you can notice a change you did not make.

Now run `superclaude issue-watch check-config` again. It must exit 0 before you go on.

What a local edit can and cannot do:

| Local edit | Effect |
|---|---|
| Edit the saved list copy `approvers-cache.json` | None with roles on. With roles off and the retired source it can still add an approver while the read fails |
| Point `approvers_source` at another repository or branch | Refused (`config_invalid`), roles on or off |
| Point `approvers_source` at the retired list | Ignored with roles on. With roles off the real list is read |
| Add a local `approvers_file` | **Still adds approvers.** The audit log shows `approver_source: static` for such an approval |
| Change `approval_excluded_ids` or `approval_launch_account_allowed` | Adds nobody new: it can only remove an approver, or restore one who holds the role or is on a list this config reads |
| Set `repo` to an owner outside the two, or add one to `allowed_owners` | Refused (`config_invalid`) |
| Replace `gh`, the installed package or the stored state | Defeats everything. No check that runs as the same user stops that user |

### 3.1 The rule

One function decides, in this order, for the account that set the `Approved` field:

1. An id in `approval_excluded_ids` never approves. Exclusions win over every other source, including the approvers file and the role.
2. An id in the approvers file approves. This holds for the launch account too, when you hand-list it.
3. The launch account (the account the watcher is logged in as, and `owner_account_id` when set) approves through its role when it holds maintain or admin, like any other role holder (rule 4), unless the config sets `approval_launch_account_allowed` to `false`; with `false` it does not approve through its role. Rules 1 and 2 are unchanged: an id in `approval_excluded_ids` never approves, and an approval still has to come after the trigger label.
4. When `approver_roles` is `"on"`, every account that holds the maintain or admin role on the repository approves, without being listed. When the roster could not be read, nobody approves through a role (section 3.2). With `approver_roles` off, nobody approves through a role, the launch account included.
5. Everyone else does not approve.

Role holders always approve when `approver_roles` is `"on"`; the approvers file is an additional static list beside them. With `approver_roles` absent or `"off"` the answers are the same as before this rule, with one change: the Implement re-arm check now honours `approval_excluded_ids`, as the approval check always did. The generated configs of section 17 write `"approver_roles": "on"`; a config you wrote by hand stays `"off"` until you activate it (section 3.4).

### 3.2 The role read, the fail-closed rule, the staleness bound and the cost

The watcher reads the roster once per cycle, and each verb (`stage-status`, `claim-status`) reads it once per run. Nothing is stored: the roster lives in memory for that cycle or run. The read is two list calls of the collaborators endpoint, one for each permission filter, `maintain` and `admin`. Each call is this command line (`<n>` is the page number, starting at 1):

```bash
gh api --method GET repos/<owner>/<name>/collaborators -F permission=<maintain|admin> -F affiliation=all -F per_page=100 -F page=<n> --include --jq '[.[] | {id, type, role_name, permissions: {admin: .permissions.admin, maintain: .permissions.maintain}}]'
```

A row counts as a role holder only when its `type` is `User` and its `role_name` is exactly `maintain` or `admin`; a custom repository role does not count. A row that has no `role_name`, or whose `permissions` flag for its own role is `false`, contradicts itself and makes the whole read fail.

**Fail-closed rule.** A read that fails, times out, is rate limited, returns something that is not the expected JSON or a malformed row, or cannot be shown to be complete, gives no approval through roles. With a list, the listed accounts still approve, and exclusions still apply. The failure is one of these closed words, named in the audit log and in the reports: `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed` and `cannot_list` (the token is not allowed to list collaborators).

**A total roster outage is a cycle-level warning, not only per-candidate denials.** When the rule is on and the roster is unreadable, the cycle writes one `warning` line with the reason `approver_roles_unreadable` before it looks at any issue (the keys `role_read_kind`, and `wait_s` for a rate limit). With a list the cycle does not stop. Each role-only approval is denied, and its decision line carries the detail `roles_unreadable`. `superclaude issue-watch status` shows the latest such warning: the line `approver roles unreadable: <kind>` (with `(wait <n>s)` for a rate limit), and the key `approver_roles_warning` of `status --json` (`null` when the last cycle wrote none). A cycle that wrote no such warning clears it.

**A config with no list stops instead.** After the warning and the cleanup of old entries it looks for no issue and launches nothing: a rate limit ends it with exit 5, and a real cycle stores the wait GitHub asked for (3600 seconds when GitHub gives no usable time); any other failure ends it with exit 3, `approvers_unreadable`, which makes the sweep unhealthy. No copy of the roles is kept, because an editable file would then grant authority. No approval is lost: the next good cycle judges the issue's event history again. During setup, an unreadable account or Project writes no config, and an unreadable role list leaves the config `enabled: false` (the `approvers` step, retried after an hour).

**Staleness bound.** A person who is demoted stops approving at the next cycle that starts after the change is visible to GitHub: at most one cron period plus 240 s (the cycle deadline). GitHub's own delay between a role change and the list reflecting it was not measured (gate U-6, section 3.6).

**Cost.** 2 extra `gh` calls per cycle for each repository while each filter fits one page of 100 rows, at most 10 calls. At the five-minute cron of FU-2 that is about 24 calls an hour; at a one-minute cron, about 120. The role read has its own 60 s total budget.

### 3.3 What `check-config` prints about approvers

After `configuration is valid`, `state_dir` and, in file mode, `approvers_file mtime`, `check-config` prints these lines. With a read token (section 1.1) it also prints `poll_read_token: environment` or `poll_read_token: file` right after `state_dir`, and exits 2 (`config_invalid`) when the token's account is not shown to be the `gh` login's account. A config that names the retired list with roles on prints `note: approvers_source ignored (retired IronClaude list)` and reads no list. In source mode (roles off) it prints three lines in place of the mtime: `approvers_source: <repo>@<branch>:<path>`, `approvers_commit: <the 40-character commit id the list was read at>` and `approvers_origin: fresh` or `approvers_origin: stale (<age>s)` (the saved copy of section 3.7 stood in because the read or the text failed). A source-mode run always makes one GitHub read and saves nothing; its first count line is `approvers_source static_ids: <n>` (a file-mode config prints `approvers_file static_ids: <n>`). A refusal exits 2 for a list that breaks the text rules (`approvers_invalid`) and 3 when the list could not be read (`approvers_unreadable`). The flag `--roles` reads the roster even when `approver_roles` is `"off"` (it makes one read with the rule forced on and changes nothing); with the key `"on"` the read is made without the flag.

- `approvers_file static_ids: <n>` (source mode: `approvers_source static_ids: <n>`; with no list: `approvers: maintain and admin role holders only`) and `approver_roles: off` or `approver_roles: on`.
- `launch_account: unknown` when `owner_account_id` is not set.
- `warning: approver_is_launch_account (static_list)`: the approvers file lists the launch account. `warning: approver_is_launch_account (static_list_ignored)`: the same, but with `approvers_source`: the launch account is dropped from the list and does not approve by it. Neither is printed when the launch account is in `approval_excluded_ids`. A warning only.
- `warning: owner_account_id_unset`: `approver_roles` is `on` and `owner_account_id` is not set, so the check cannot name the launch account from the configuration.
- With a role read: `approver_roles_read: readable (<n> holders)`, or `approver_roles_read: token cannot list`, or `approver_roles_read: unreadable (<kind>)`.
- With no list, the two kinds of `..._without_role` line below are not printed.
- When readable: `approvers_file_ids_without_role: <n>` with one `approvers_file_id_without_role: <id>` line for each such id (people on the list who hold no role), then `approver_gains_authority_count: <n>` with one `approver_gains_authority: <id>` line each, and `approver_loses_authority_count: <n>` with one `approver_loses_authority: <id>` line each. The gain lines are the ids that gain when the rule goes from `off` to `on`, and the loss lines are the ids that lose. For a config with roles off, this compares who can approve today with who could with role approval on. For a config that names the retired IronClaude list with roles off, the `on` side has no list, because role approval drops it, so the loss lines name the listed people who would stop approving. With a local `approvers_file` the list is kept, so the ids on the `approvers_file_id_without_role` lines keep approving, unless excluded. Without `owner_account_id` the report does not know the signed-in account, which the watcher counts as a launch account, so a gain or loss line for that account can be wrong. **Once roles are on, the report cannot show the loss of the retired list, because the list is no longer read: read the `approvers_file_id_without_role` lines with the installed version before upgrading (section 3.8).**
- When not readable: `approvers_file_ids_without_role: unknown (<kind>)` and `transition: incomplete (<kind>)`.
- `warning: no_approver_evidence`: under the config's own `approver_roles` setting, none of the listed ids and role holders can be shown to be an approver (for example all are excluded, the role list is unreadable, or there are none).
- `warning: approver_is_launch_account (role)`: a config with no list, where the account named by `owner_account_id` can approve through its own role.
- `warning: approver_roles_on_unreadable`: `approver_roles` is `on` and the read was not `readable`.

The first-run report (`first-run.txt`) holds the same lines, from the same code.

### 3.4 Activation and rollback of `approver_roles`

Do these steps in this order, for each host that runs a watcher:

1. Install the code on every host first, with the configuration unchanged. Until step 4 the role rule is off: there is no role read and no new warning, and the only change is that the Implement re-arm check honours `approval_excluded_ids`. A config that holds `approver_roles` on a host that still has the old code stops with `config_invalid` (fails closed), which is why this step comes first.
2. On each host run `superclaude issue-watch check-config --roles`.
3. Read three things: the line `approver_roles_read: readable (<n> holders)`, the transition report (`approver_gains_authority` and `approver_loses_authority`) and the `approvers_file_id_without_role` lines.
4. A report other than `readable` blocks activation. Do not set the key. Fix the cause (for the closed words, see section 3.2) and run step 2 again.
5. The owner reads the report and answers in chat. Only after that answer does the agent set `"approver_roles": "on"` in that host's configuration file. The configuration file is the only record of this; nothing else is created.
6. Watch `superclaude issue-watch status` and the audit log for `approver_roles_unreadable` warnings and for decision lines whose `approver_detail` is `roles_unreadable`. One such warning per cycle means the roster read is failing. With a local `approvers_file`, the accounts on it still approve, except excluded ids. A config that names the retired IronClaude list has no list once roles are on, so, like any config with no list, its cycle stops and nobody is approved (section 3.2).

**Rollback.** Set `approver_roles` to `"off"` (or remove the key). The next cycle gives the earlier answers; no code is removed. This works only for a config that names a list. With roles off, a config with neither `approvers_file` nor `approvers_source` is `config_invalid`, so give it an `approvers_file` first.

### 3.5 Accepted gap: a stored plan approval

A plan approval row that is already stored on disk still releases a worker after the person who gave it is demoted, because nothing re-checks the approver at release (`release.py` was not changed). Owner decision 5 of 2026-12-03 declined that re-check, and the owner chose that no issue is filed for this gap. The demotion takes effect for the watcher's approval check, the Implement re-arm check, `stage-status` and `claim-status`, not for the release of a worker from a stored plan row.

### 3.6 Rollout gates and the read-only check of 2026-12-03

The rollout rests on facts about the GitHub list endpoint. Gate U-3 asks whether the watcher's token can list collaborators; gates U-1 and U-2 ask what the filter and a list row mean. On 2026-12-03 the owner allowed one read-only check, and it was run once: two list calls (`permission=maintain`, then `permission=admin`, `affiliation=all`, `per_page=100`, page 1) and one read of the rate-limit endpoint, on the repository `IronbellyOrg/IronClaude`, with the `gh` credential of the host where the check was run (scopes `gist`, `project`, `read:org`, `repo`, `workflow`). Nothing was written to GitHub, and no login or id was recorded. The scope of each result is exactly what is stated here:

| Gate | Status | What was checked on 2026-12-03 |
|---|---|---|
| U-3 the token can list | Confirmed once, for that host's `gh` credential only | Both list calls succeeded. A watcher on another host or under another token is not covered. |
| U-2 the keys of a list row | Observed once, on one organization repository | Each row had `id`, `type`, `role_name` and a `permissions` hash with `admin`, `maintain`, `pull`, `push` and `triage`. `permissions.maintain` was present on every row, so a missing key was not observed (the code still handles it). `type` was `User` on every row. |
| U-1 meaning of the filter | Observed once, on that repository | The `maintain` read returned 3 rows (1 `admin`, 2 `maintain`), and the single row of the `admin` read was already among them: "maintain and above". One sample. Both reads stay. |
| U-7 rate limit | Observed | The core limit is 5000 per hour (4782 remaining at that time). |
| U-4 a personal repository | Observed once, 2026-12-08 | The same two list calls on a throwaway repository owned by a personal account (owner type `User`) succeeded, each with one row: the owner, `role_name` `admin`, `type` `User`, `permissions` `admin` and `maintain` both true. A personal repository can have no maintain role below its owner, so the maintain-role case there is not covered. |
| U-5 the per-user endpoint | Observed once, 2026-12-08 | `GET repos/<owner>/<name>/collaborators/<login>/permission` for the logged-in admin answered with the keys `permission`, `role_name` and `user`, both role fields `admin`. The watcher does not use this endpoint; the list reads are the only source. |
| U-6 propagation delay after a role change | Open | Not timed. |
| U-8, U-9 large rosters | Open | Not applicable to that repository (3 holders, one page). |
| U-10 does `gh api --include` combined with `--jq` print the header block before the filtered body | Observed, 2026-12-08 | Yes: the status line, the headers, a blank line, then the filtered JSON on one line (keys sorted). `check-config --roles` read it as `readable` for the four configs on this host (IronClaude 4 holders, Coder 2, IronOrca 2, orchestrator-sandbox 2). The test `test_role_read_accepts_the_live_include_jq_layout__gate_u10` pins the layout. |

Still open after 2026-12-08: U-6 (needs a real role change, which is a GitHub write) and U-8 and U-9 (need a roster of more than 100 holders). Neither can be observed with a read-only check. Every open gate fails closed in the code: an unexpected answer gives no approval through roles. The switch to `approver_roles: "on"` is a separate step that needs the owner's answer (section 3.4, step 5); it has not been done on any host.

### 3.7 Source mode: the retired list in the IronClaude repo (issues 900 and 1715)

With `approvers_source` and `approver_roles` off, the static list is the file `.github/issue-watch-approvers/<name>.txt` on the `integration` branch of `IronbellyOrg/IronClaude`. It is retired: the generator writes no `approvers_source`, a config with roles on ignores it, the loader refuses any other repository or branch, and no list file is added for a new project. The list files stay until every computer has been upgraded (section 3.8). The text rules of section 3 apply to the file (ids one per line, `#` comment lines, at most 1 MiB, UTF-8).

- **One read per cycle.** The watcher reads the file and the tip commit of the branch with one `gh api graphql` call, counted as a shared call: a source-mode cycle makes exactly one `gh` call more than a file-mode cycle. The branch is named in full (`refs/heads/<branch>`), so a tag of the same name cannot stand in. `check-config`, `stage-status` and `claim-status` read it once per run and write nothing. The first-run check reads it in its config step and again in each of its dry-run cycles (three reads in all); it saves nothing, and a dry-run cycle writes no saved copy.
- **The commit id is audited.** The `cycle` line of the audit log carries `approvers_commit` (40 hex characters) whenever a list was read and used (not when the text read was invalid and no saved copy stood in), so a decision can be tied to the exact version of the list. A file-mode cycle has no such key.
- **Fail closed.** When the read fails (reason `approvers_unreadable`, exit 3, nothing is launched) or the text is bad (`approvers_invalid`, exit 2), the cycle approves nobody and stops, unless the saved copy below can stand in.
- **The saved copy.** After each good read the watcher saves the list text, its commit id, the fetch time and the source it came from (repo, branch and path) in `approvers-cache.json` in the state directory (mode 600, replaced atomically). When the read or the text fails, that copy is used if it names the configured source (a copy read from another repo, branch or path is never used, so repointing `approvers_source` cannot revive the old list), it passes the same file checks (a regular file, owned by the watcher's user, not writable by group or other), its text passes the same text rules again, and it is at most 3600 seconds old by the fetch time stored in it (never by the file's modification time; a time in the future is refused). A cycle that uses the copy writes one `warning` line `approvers_stale` with `approvers_commit` and `approvers_age_s` and goes on; `check-config` prints `approvers_origin: stale (<age>s)`. The limit of 3600 seconds is the owner's decision of 2026-12-04. **Limit of this protection:** the copy is a local file that the same user can edit, and the fetch time is stored inside it, so the limit bounds only how old an untampered copy may be; it does not stop a same-user edit of the copy. Hardening that is not part of issue 900.
- **The launch account is dropped from the list.** The list file is shared by every host, so it cannot leave out each host's own login. In source mode the watcher removes the launch accounts (the `owner_account_id` of the config and the account `gh` is signed in as) from the list ids before it decides who may approve, so a host that is listed as an approver does not approve its own launches; `check-config` and the first-run report print `warning: approver_is_launch_account (static_list_ignored)` when it happens. Source mode runs only with roles off, so that account cannot approve by role either. With a local `approvers_file` the rule of section 3 is unchanged: a hand-listed launch account approves, with a warning.
- **Who can change the list.** `.github/CODEOWNERS` makes `@ironbelly` the code owner of `.github/issue-watch-approvers/` and of `CODEOWNERS` itself, and the two branch rulesets of `docs/developer-guide/branch-protection.md` require one approving review and code-owner review. Read that page for what the live test of 2026-12-04 did and did not show: an admin can merge a list change with no review at all (`--admin`), and the requirement is not limited to the list path (every pull request needs one review). The config file that names the source stays a local file.

### 3.8 Upgrade a computer and retire the three lists (migration runbook)

The three lists are `IronClaude.txt`, `Coder.txt` and `GFxAI.txt` under `.github/issue-watch-approvers/`.

**Before the first upgrade, check the roles.** The moment a computer runs the new version, a config with roles on that names one of these lists stops reading it: **a listed approver who holds no maintain or admin role stops being an approver on that computer at once.** After the upgrade, eligible projects that had no list, `IronbellyGroup` projects included, also start by themselves, unless the computer's `allowed_owners` leaves their organization out (section 0.1).

Do these steps in order. Each has a gate; do not go on until it holds.

1. **Name the computers.** Write down every computer that runs a watcher, with the GitHub login it uses. *Gate:* at most one watching computer per login. If there are two, switch one off first.
2. **Take a baseline on each computer, with the installed version.** Run `superclaude issue-watch check-config --roles --config <file>` for each config and `superclaude issue-watch run-all --dry-run`. Record the holder count, the listed ids without a role, whether roles are on, the source's repository and branch, the projects marked `would_generate` or `skipped foreign_owner`, each config's `repo`, and the computer's `allowed_owners`. An `IronbellyGroup` project can show as `foreign_owner` on the old version and start after the upgrade; the line gives only the project's name, so look up its owner. Neither command prints a config's `repo` or the `allowed_owners`: read the config file, and `issue-watch-defaults.json` in the config directory. With no such file or key, the old version serves `IronbellyOrg` only and the new version serves both organizations.
3. **Settle the gaps.** One row per listed id of each of the three lists: holds the role, or does not. *Gates:* (a) each id without the role is given maintain by an administrator, or the owner says in chat that they need not approve; (b) each config that names the retired source with roles off or absent gets `"approver_roles": "on"` from a person, after the owner's go (section 3.4), and `check-config` then prints `approver_roles_read: readable`; (c) a person replaces a source that is not the retired one with a local `approvers_file` or with the retired source (do not only delete it: the old version refuses a config with neither), and no config's `repo` and no `allowed_owners` entry names an owner outside `IronbellyOrg` and `IronbellyGroup`. The new version refuses all three.
4. **Upgrade every computer**, the Coder template included. An enabled config never repeats its first run, so check by hand. *Gate per computer:* after the upgrade `superclaude issue-watch run-all --dry-run` exits 0; for every enabled config `check-config` exits 0 and prints no `no_approver_evidence`; a config that named the retired source prints the `ignored` note, and one cycle's audit line has no `approvers_commit`. A dry run during a stored rate-limit wait exits 0 without reading any config: run it again after the wait.
5. **Prove it once.** On a project with no list in IronClaude, the automatic setup ends with `"enabled": true` in the config. Prepare two test issues as in section 6, each with the trigger label, the assignee and the Project Status, then approve one as a maintain holder and the other as a write-only account. Then run `superclaude issue-watch once --dry-run --config <file>`: for an issue a maintain holder approved it prints `would_launch: <issue number>`, and the decision line of an issue approved by a write-only account has the reason `not_approved`. A dry run stops at the first issue it would launch, so run it again if the other issue has no decision line yet. The project is enabled, so a timed sweep can launch the approved issue for real.
6. **The owner confirms the written list of computers** from step 1, each marked as upgraded and checked. *Gate:* any computer that is not confirmed blocks the next step.
7. **Delete the three lists** (a later pull request) and watch one cycle per computer. On a forgotten computer with the old version, a config that names one of the lists uses its saved copy for at most 3600 seconds, then its cycles exit 3 with `approvers_unreadable`: an error, not silence. Retire leftover local `<name>-approvers.txt` files of projects that no longer read them by renaming them with a dated suffix, never by deleting them.

**Going back.** Here the old version means the one just before this change. Until the lists are deleted it still works for old configs. It refuses a config that names no list (`config_invalid`), while its sweep can still say clean. So a project that the new version set up does not run on the old version until a person edits its config:

- **The project has one of the three list files:** add `approvers_source` (section 2) to its config. That works only while the lists exist.
- **The project has no list file:** add a local `approvers_file` (section 3) to its config.
- **The project belongs to `IronbellyGroup`:** it needs one thing more. The old version's built-in owner list is `IronbellyOrg` only, so its sweep skips the project as `foreign_owner` unless `allowed_owners` in that computer's `issue-watch-defaults.json` names it. Write both names, `["IronbellyOrg", "IronbellyGroup"]`, because the key replaces the built-in list.

## 4. Label setup

The trigger label must exist in the repository before anyone can apply it. The watcher's cycle never creates labels and never writes to GitHub (besides creating this label on a first run, the watcher's one GitHub write is the notice comment of section 6, posted by a separate step after the cycle), and `/sc:issue` does not create them either. You create it once, by hand (on a host with the automatic path, the first run of section 17 creates it). The approval is not a label: it is the issue field `Approved` set to `Yes` (section 6). These commands are documented here and are not run by the implementation:

```bash
gh label create issue-watch:trigger --repo IronbellyOrg/IronClaude
```

If you set another name under `labels.trigger` in the configuration file, create that name instead. `gh label create` also takes `--description` and `--color` if you want them. Confirm the result with:

```bash
gh label list --repo IronbellyOrg/IronClaude
```

Owner check: the design marks this exact `gh label create` form as not yet confirmed against the live repository. If `gh` refuses (for example because a label already exists), read its message and fix the cause. Do not substitute a different label name unless you also change the configuration file.

## 5. Create the state and re-approve earlier issues

Run `init-state` once, before the 24-hour shadow run of section 7:

```bash
superclaude issue-watch init-state
```

It creates the state directory (mode 0700), the store `dispatch.json` (0600) and the lock file `lock` (0600), and prints `state created: <state_dir>`. It never overwrites: when a store already exists it changes nothing, says so and exits 6. A cycle run before `init-state` ends exit 6 with `lock_missing`, because a cycle takes the lock before it reads the store; `store_missing` is what a cycle reports when the lock file exists but `dispatch.json` does not (section 11.5). `init-state` refuses to run when either file already exists.

The store records the time it was created, and an approval set at or before that time never counts (the decision line says `approval_before_init`). A dry run uses the same rule. So approvals from before the watcher was set up are never acted on. For every issue that was approved before `init-state` and that you want the watcher to consider, set the `Approved` field again, as one of the approvers of section 3: clear the field (or set it to another value), wait a few seconds, then set it to `Yes` again. Two field events in the same second share one event id, so do not rush it.

Do not edit the issue after you re-approve it (section 6).

## 6. Setup order for each issue

**First, a coordinator.** The watcher's claim runs at the issue's Pipeline level (the ship gate is open, so every level launches; if `GOVERNED_LEVELS_ALLOWED` is set back to `False`, only `--pipeline none` launches): it assigns the issue, posts its comments and stops, and a coordinator starts the plan-writing worker. Nothing starts for a claimed issue while the coordinator is down, so a coordinator must be running before the cron entry of section 8.7 is installed and before you approve any issue. The coordinator's rules are in `src/superclaude/core/WORKER-CONTRACT.md` (section 4, "Issue pipeline duties"); the first live test and its record are in `docs/designs/issue-pipeline-fu1.md`.

For each open issue you want the watcher to pick up, do these three steps in this order. The order matters because the approval has to be later than the trigger.

1. Assign the issue to the owner, which means the GitHub login the watcher runs as, and nobody else. The watcher accepts an issue only when the assignee set is exactly that one login. An issue with no assignee is skipped as `unassigned`; one with any other assignee, alone or in addition, is skipped as `assigned_other`.
2. Add the trigger label.
3. Wait a few seconds, then, as one of the approvers, set the issue field `Approved` to `Yes` (in the issue sidebar; it is a field, not a label). An approval that is not strictly later than the trigger label event is skipped as `approval_before_trigger`.

```bash
gh issue edit 42 --repo IronbellyOrg/IronClaude --add-assignee @me
gh issue edit 42 --repo IronbellyOrg/IronClaude --add-label issue-watch:trigger
sleep 5
# now set the issue field Approved to Yes (the approval is a field, not a label)
```

`@me` is whoever `gh` is logged in as on the machine where you run the command; it must be the watcher's login. If the approver is a different person, that person sets the `Approved` field.

Two more conditions are checked on every cycle, so prepare them before step 3:

- The issue must be on the Project of `project_id`, in one of the allowed statuses (Research, Spec, Plan, Implement, Debug or Ready; Backlog, In progress, In review and Done never act, and a new status is blocked until it is added), and not archived. A Ready issue needs a Pipeline of Worktree, Full or Full Submit (at None or empty nothing starts, `ready_level_none`); its claim has no `--stage` and `/sc:recommend` picks the steps. Implement acts only when the watcher last saw the issue in Backlog or In review (not Ready), and a person's move to Implement from one of those Statuses re-arms an issue whose dispatch entry is `claimed` (the daily cap is unchanged and every approval, assignment, label and edit check still runs); see [section 14 of the status-pipelines design](issue-watcher-status-pipelines.md#14-implement-and-stepwise-status-movement-issue-891). Otherwise it is skipped as `project_mismatch` (or `project_unreadable` when the Project cannot be read).
- Nothing may change after the approval. Three things cancel an approval when they happen at or after the approval time: an edit to the issue title or body; a new comment written by an account other than the watcher's own login; and a later edit to such a comment. Who wrote the comment decides, not who edited it. The watcher then skips the issue with the reason `edited_after_approval`. A comment written by the watcher's own login does not cancel the approval and does not stop the work, whoever edits it later. Clearing the `Approved` field keeps the watcher from launching work it has not launched yet; it does not stop a session that was already started (section 9). To approve again: finish all edits, clear the `Approved` field, wait a few seconds, and set it to `Yes` as one of the approvers.
- **The notice after a cancelled approval.** Besides the trigger label that its setup creates, the watcher makes exactly one kind of GitHub write: the approval-cancelled notice comment. A separate step after the cycle posts it on the issue, once per cancelled approval, with fixed wording that names the steps to approve again. It is never posted in a dry run and never during a rate-limit wait. It is not posted when the step finds the watcher switched off (section 9) before its reads for that approval; a switch-off made during those reads does not stop that one post. The owner agreed to it: asked where the approver should be told, the owner answered "B3 - both" (in chat, 2026-12-26 22:03 UTC, relayed by the coordinator), which means a comment on the issue and a message through the coordinator. The same step writes a note in the state directory (`approval-cancelled.json`), which `superclaude issue-pipeline pending-list` shows as a `report` row with the word `approval-cancelled`. The coordinator then tells the owner once per issue and event id, also for an issue the watcher never claimed. The limits of both notices are listed in section 13.
- A later change of the Status or the Pipeline does not void the approval (R36), and no re-approval is needed after a Pipeline change (R37). With the ship gate open (as committed) a Pipeline above None launches; with the gate set back to closed it ends `level_gated`.
- **Who may change the Pipeline.** The watcher never checks who sets the Pipeline field or when: it reads the value at launch (the in-cycle reread only catches a change during the cycle). The Pipeline is therefore as trusted as the people who can edit the Project item. The Project (`project_id` in the config) is an organization Project owned by `IronbellyOrg`; its edit rights come from GitHub's Project permissions, not from the watcher. Keep write access to that Project limited to the people who may approve a launch, because a person with write access can raise a Pipeline from `None` to `Full Submit` after the approval and the watcher launches it (owner decision R37, 2026-11-26: kept; raised in the review of PR 851).

## 7. Shadow rollout

The shadow run shows that the watcher decides the way you expect before it can start a single session. In a dry run the watcher reads GitHub, applies every rule and writes its decision lines, but it never calls Orca and never writes `dispatch.json`. `enabled` stays `false` throughout; a dry run ignores it.

Prerequisites: sections 1 to 6 are done and `check-config` exits 0.

Run this on a schedule for 24 hours, every 5 minutes (the cadence the timeouts are sized for):

```bash
superclaude issue-watch once --dry-run
```

The scheduler is your choice. This runbook does not prescribe one, and the Coder cron entry is follow-up FU-2. Each run prints `cycle: <reason>` and `exit: <code>`. When a run reaches an issue it would have launched, it also prints `probe: skipped` and `would_launch: <issue number>`. A run that finds the lock held exits 75 (`lock_held`), which is harmless when two runs overlap; if it keeps happening, make the interval longer.

Every run appends JSON lines to `<state_dir>/audit.jsonl`, one object per line, and the lines a dry run writes carry `"dry_run": true`. Look at the lines of the shadow run (use your own `state_dir` in place of the default shown):

```bash
grep '"dry_run": true' ~/.local/state/superclaude/issue-watch/audit.jsonl
```

There are two kinds of line to read:

- A `cycle` line has `exit`, `reason`, `gh_calls` and `duration_ms`. A cycle that ran to its end has `exit` 0 and the reason `cycle_complete`. Any other exit or reason is explained in section 10.
- A `decision` line has `issue`, `reason`, `approver_id`, `approval_event_id` and `approved_at`. The reason `launched` on a line with `"dry_run": true` means "would launch". Any other reason says why the issue was skipped, for example `unassigned`, `approval_before_trigger`, `not_approved`, `project_mismatch`, `edited_after_approval` or `day_cap`.

Compare these with what you expect, for each issue you prepared in section 6:

- An issue you prepared correctly shows `launched` in a dry-run decision line, with the `approver_id` of the approver you used.
- An issue you prepared wrongly shows the skip reason that names the mistake. It helps to prepare one deliberately wrong issue, for example one approved by an account that is neither in the approvers file nor a role holder of section 3.1 (which gives `not_approved`), to see that the watcher refuses it.
- At most one issue is reported as would-launch per cycle, and the candidates after it are not examined in that cycle. At most 50 would-launch decisions are made in any 24 hours; after that the reason is `day_cap`. A dry run records no launch for an issue, so the same issue may be reported as would-launch again in a later cycle (each report counts toward the day cap); judge by the first.
- `status` reflects real cycles only. Until the first real cycle, `status` reports no completed cycle and exits 1. That is expected during the shadow run and is not an error.

You can also check the shadow run with a script. `cycle.shadow_acceptance` reduces the audit lines of the run and the log your scheduler writes to one verdict, `pass`, `fail` or `inconclusive`, with counts and closed codes only (no issue title, body or log text is ever printed). In this check a *named reason* means that every `cycle` line carries a `reason` that is one of the names of section 10. The verdict is `fail` when a `cycle` line has a reason that is not a named one (`unknown_reason`), and when the cron log holds a line of the shape the stderr fallback writes (a JSON object with exactly `kind`, `ts`, `host`, `exit` and `reason`: `stderr_fallback_seen`). It is `inconclusive`, never `pass`, when no cron log was given (`no_cron_log`), when there is no `cycle` line at all (`empty_selection`) or when the audit lines or either cron-log file were cut by a read limit (`truncated_coverage`). Dry-run `cycle` lines count here, because the shadow run consists of them. The verdict is advice for your own review: it does not decide how long the shadow run lasts and it switches nothing on. Run this from a checkout of the repository, or with the Python that has `superclaude` installed in place of `uv run python`; replace the two paths with your `state_dir` and your scheduler's log:

```bash
uv run python -I - ~/.local/state/superclaude/issue-watch ~/.aidev/logs/issue-watch.log <<'PY'
import sys
from itertools import islice
from pathlib import Path

from superclaude.cli.issue_watch import audit, cycle

MAX_LINES = 20000  # at most this many lines (plus one character) are read from each cron-log file


def text_lines(path):
    """Return (lines, cut); cut is True when the file has more than MAX_LINES lines."""
    try:
        with open(path, encoding="utf-8", errors="replace") as handle:
            lines = [t.rstrip("\n") for t in islice(handle, MAX_LINES)]
            return lines, handle.read(1) != ""  # one more character, not another line
    except FileNotFoundError:
        return None, False


state, cron_path = Path(sys.argv[1]), Path(sys.argv[2])
older, older_cut = text_lines(cron_path.with_name(cron_path.name + ".1"))
newest, newest_cut = text_lines(cron_path)
cron = None if older is None and newest is None else (older or []) + (newest or [])
tail = audit.AuditLog(state).read_tail(budget_bytes=4 * 1024 * 1024)
# a cron log cut at MAX_LINES is incomplete evidence, so it can never give a clean pass
complete = not tail.exhausted and tail.read_error is None and not (older_cut or newest_cut)
print(cycle.shadow_acceptance(tail.lines, cron, complete=complete))
PY
```

When the 24 hours are up and the lines match your expectation, you may remove `--dry-run`. Do not set `enabled: true` yet: section 8 lists what else must be done before any real cycle runs on a timer.

## 8. Before cron

Section 7 ends with a shadow run that decides the way you expect. This section is the hand path. On a Coder-template host `run-all` sets `enabled` to `true` itself after the first-run check ([section 0.1](#01-the-automatic-path)), so the items below are not a gate for it; the one owner check that stays is the live-test record (section 8.5), which you read once before `run-all` can run on a timer (section 0.1). When you set a repository up by hand, do not set `enabled` to `true` until every item below is done, in this order. The commands in sections 8 to 13 use the default state directory `~/.local/state/superclaude/issue-watch`. If you set `state_dir` in the configuration file, use that path instead (`check-config` prints it). If your configuration file is not at the default path, add `--config <path>` to every `superclaude issue-watch` command.

### 8.1 Review the shadow run

Read all the audit lines of the 24 hours, not only the would-launch decisions. First list the cycles that did not end with exit 0:

```bash
grep '"kind": "cycle"' ~/.local/state/superclaude/issue-watch/audit.jsonl | grep -v '"exit": 0'
```

No output means every cycle ended with exit 0. Each line printed is a cycle that did not: look its `reason` up in section 10 and fix the cause first. An exit 75 line (`lock_held`) is harmless on its own. Then read the `warning` lines (`clock_skew`, `discovery_count` and `dry_run_shadow_reset`, explained in section 10) and repeat the comparison of section 7 for every issue you prepared.

The timeouts, the day cap of 50 launches in 24 hours, the 60-minute lease and the limit of 10 candidates per cycle are fixed in the code, not in the configuration file. The design lists them as proposals for you to confirm after the shadow run. If one of them has to change, that is a code change, not a configuration edit.

### 8.2 Two-process lock test

The lock keeps two cycles from running at the same time. Test it on the real state directory: hold the lock from one process and start a cycle in another. `flock` is the util-linux command, and it takes the same kind of lock as the watcher:

```bash
flock ~/.local/state/superclaude/issue-watch/lock sleep 60 &
sleep 1
superclaude issue-watch once --dry-run
wait
```

The second command must print `cycle: lock_held` and `exit: 75`, and the audit log gets a `cycle` line with `"reason": "lock_held"` and `"exit": 75`. Use `--dry-run`: while `enabled` is `false`, a run without it stops at `not_enabled` before it reaches the lock. When `wait` returns, run `superclaude issue-watch once --dry-run` once more. It must run normally and not report `lock_held`. If `flock` is not installed on the machine, you need another way to hold a `flock` lock on that file for a minute; this runbook has not verified one.

### 8.3 The state directory survives a restart

The at-most-once guarantee lives in the state directory. A new, empty state directory has no memory of earlier launches (risk R5 of the design). Record what the directory looks like now:

```bash
ls -ld --time-style=full-iso ~/.local/state/superclaude/issue-watch ~/.local/state/superclaude/issue-watch/dispatch.json
grep -m1 '"created_at"' ~/.local/state/superclaude/issue-watch/dispatch.json
```

Restart the workspace the way you normally do, then run both commands again and run `superclaude issue-watch status`. The directory and `dispatch.json` must still exist, the `created_at` line must be the same, and `status` must not exit 6. If the directory is gone, `$HOME` is not persistent on your workspace template. Set `state_dir` in the configuration file to an absolute path on storage that persists (follow-up FU-2 covers this), run `check-config` and `init-state` again, and set the `Approved` field again as in section 5, because the new store has a new creation time. The audit log of the shadow run is lost with the old directory.

### 8.4 The staleness alert

Wire up the alert of section 12. No real cycle has completed yet, so `status` exits 1 right now and your alert should fire. Confirm that it does. It clears after the first real cycle that ends with exit 0.

### 8.5 The live-test record

The live test (follow-up FU-1, section 14) is run by an agent on your go, and its record `docs/designs/issue-watcher-live-test.md` is written and committed. Read the record once, before the first real cycle: this is the one owner check that stays on both paths, and the first-run check does not read the record. On the hand path it comes before section 8.6; on a Coder-template host it comes before a build that contains `run-all` is deployed, because the template installs the cron entry at every boot (sections 0.1 and 16). What the record has to show for your go is in section 14.1 (what the test captures) and section 14.2 (the permission-mode rows). The agent that runs the live test writes that file from what it observed, and you give your go and any acceptance in chat; you write no file. The implementation does not write it.

The coordinator handoff has its own first live test, run by you and recorded in `docs/designs/issue-pipeline-fu1.md` (one `RECORDED:` line for each of the preconditions a to k, and the line `RUN BY OWNER:`). It needs: a separate live-test grant for the one test issue, a reachable Orca, a named owner of the watcher worktree, and your acceptance for that one issue, given in chat and recorded by the agent (you write no file), which must cover the loss of the launch-level guard itself (the worker runs with no block on commit, push, merge, GitHub writes or `/sc:implement`; you write that issue's text). Before any other issue runs through the flow, the guard is changed for a bound worker (`docs/designs/issue-pipeline-guard-g2.md`).

### 8.6 Set enabled

On the hand path, only now change `"enabled": false` to `"enabled": true` in the configuration file:

```json
"enabled": true
```

On the automatic path you do not edit the file: the first-run check sets `enabled` to `true` when every step passes ([section 0.1](#01-the-automatic-path)), and the same sweep then starts the first real cycle. On the hand path, run `superclaude issue-watch check-config` again. The first real cycle starts a session for any issue that passes every check, so before you change the file, list which issues carry both labels, and keep the kill switch of section 9 at hand. Once a real cycle has ended with exit 0 and the reason `cycle_complete`, `superclaude issue-watch status` exits 0.

### 8.7 Install the cron entry (FU-2)

Only after section 8.6, install the cron entry for `superclaude issue-watch once`, adding `--config <path>` when the configuration file is not at the default path. Its schedule is `0 */5 * * * *`: six fields, seconds first, every 5 minutes at second 0; use the scheduler chosen in section 7 with that six-field interpretation. This work does not install or enable the entry.

Before installing it, run `superclaude issue-watch check-config` and confirm that the `state_dir` it prints is on storage that survives a workspace restart, as tested in section 8.3. If `$HOME` is not persistent, set `state_dir` in the configuration file to an absolute path on persistent storage and repeat that check before scheduling anything. After the first scheduled cycles, run `superclaude issue-watch status` and confirm it exits 0.

## 9. The kill switch

To stop the watcher from starting anything new, create a file named `DISABLED` in the state directory:

```bash
touch ~/.local/state/superclaude/issue-watch/DISABLED
```

To enable it again, remove the file:

```bash
rm ~/.local/state/superclaude/issue-watch/DISABLED
```

The file's content does not matter, and a dangling symlink with that name counts as present. Nothing else needs to change and no lock is taken. What it does:

- A cycle checks for the file right after it takes the lock, before any call to GitHub. If it is there, the cycle ends with exit 0 and the reason `disabled`. This holds for `once --dry-run` as well.
- A cycle checks again just before the launch step. If the file appeared in between, the cycle starts nothing and ends with exit 0 and the reason `disabled_mid_cycle`.
- `status` shows the time the file was last touched as `disabled since`.
- `check-config`, `init-state` and `reset` do not look at the file.

What it cannot do: a session that has already been started cannot be stopped by it (risk R15). Neither does clearing the `Approved` field after the spawn has started stop that session. To end a running session, close it in Orca yourself; this runbook gives no command for that.

While the file exists, `status` goes unhealthy (exit 1) once 900 seconds have passed since the last completed cycle, because a cycle that ends `disabled` is not counted as completed. Expect the staleness alert of section 12 to fire during a planned stop. Setting `enabled` to `false` in the configuration file has the same effect on `once` (exit 0, `not_enabled`), except that `--dry-run` ignores it.

## 10. Exit codes and reason codes

### 10.1 Exit codes

`once` prints `cycle: <reason>` and `exit: <code>`, then ends with that code. The same code is in the `cycle` line it appends to the audit log. The other commands use the codes that the table marks.

| Exit | Meaning | Cycle reasons that give it |
|---|---|---|
| 0 | The cycle ended without a fault: it ran to its end or stopped on purpose. Skipped issues are not faults | `cycle_complete`, `disabled`, `disabled_mid_cycle`, `not_enabled` |
| 1 | `status`: unhealthy. `once`: an unexpected exception ended the cycle | `cycle_crashed` |
| 2 | Usage, configuration, platform, origin or Orca probe. `status` uses it for an invalid configuration file. `reset` also uses it for a refused request | `config_invalid`, `approvers_invalid`, `platform_unsupported`, `worktree_invalid`, `origin_mismatch`, `orca_not_found`, `account_id_mismatch` |
| 3 | GitHub login, scope, timeout or a reply that is not JSON, or the approvers list (on a config with no list, the role list) could not be read from GitHub | `login_invalid`, `gh_auth_failed`, `gh_timeout`, `gh_non_json`, `project_read_failed`, `approvers_unreadable` |
| 4 | Discovery was cut off or repeated an issue | `truncated`, `discovery_duplicate` |
| 5 | Rate limited | `rate_limited`, `rate_limit_clamped` |
| 6 | Store or lock. `status`, `init-state` and `reset` also use it | `store_invalid`, `store_missing`, `lock_missing`, `lock_invalid`, `state_dir_unwritable` |
| 7 | An entry was written `failed`, `unknown` or `abandoned` (`spawn_error`) in this cycle, or the one replay of an `unknown` launch did not end in a started session | `prompt_invalid`, `revalidation_transient`, `launch_unknown`, `spawn_error`, `retry_unknown`, `retry_refused`, `retry_protocol_fault`, `retry_spawn_error` |
| 75 | The lock is held by another process, or the lock file was replaced. `reset` also uses it | `lock_held` |

The `discovery_count` warning and the skip counts that `status` shows (section 10.4) are information: they never change an exit code.

`run-all` prints the result of each repository it considered and then one overall line. A repository outside the two organizations (or left out by this computer's `allowed_owners`) is `skipped foreign_owner`, with the reason text; that is not a fault. A sweep that skips a config as `config_invalid` or `config_unreadable` ends `sweep: unhealthy (a config was refused)` with exit 1.

What to do for each:

- **0.** Nothing. For `disabled` see section 9, for `not_enabled` see section 8.6.
- **1 from `status`.** The last completed cycle is more than 900 seconds old, or there is none yet. See section 12.
- **1 from `once` (`cycle_crashed`).** Stderr shows `issue-watch: cycle_crashed: <exception class name>` and one JSON line. Only the class name is printed, never the message, and no audit line is written for it. The lock was released. A `pending` entry may already have been saved; the next cycle makes it `abandoned` (`pending_orphan`) and does not launch it again, so check that issue's session (section 11). Run `check-config` and then `once --dry-run`. If the crash repeats, it is a defect to report. A cycle that dies from something that is not an ordinary exception, such as a signal or `SystemExit`, writes no audit line and no `cycle_crashed` line either; the operating system releases the lock when the process ends.
- **2.** Run `superclaude issue-watch check-config`; its stderr line names the reason. `origin_mismatch`: section 1.3. `orca_not_found`: section 1.2; it is found only when a launch is about to happen. `account_id_mismatch`: the logged-in account is not the one in `owner_account_id`; check `gh auth status`, or correct the value. `reset` exits 2 as well, as `reset_refused`, when you gave it wrong arguments or the issue has no `abandoned` or `unknown` entry (section 11).
- **3.** Run `gh auth status`. If the Project read is refused, run `gh auth refresh -s read:project` (section 1.1). `gh_timeout` is often transient; it also covers a cycle whose 240-second budget left no time to start the origin check, which then runs no git call. On the two shared reads (login and discovery), a `gh` failure the watcher cannot classify is reported as `gh_auth_failed` (design question Q4), so a persistent `gh_auth_failed` is not always a login problem. `gh_non_json`: `gh` printed something that is not the expected JSON; check that `gh` is current.
- **4.** `truncated` means 100 or more open issues carry the trigger label and are assigned to the watcher's login. Remove the trigger label from issues that are already claimed (section 13). The `discovery_count` warning appears at 80. `discovery_duplicate` means GitHub's reply repeated an issue number; the cycle launches nothing. The design gives no operator fix for it, so if it repeats, report it.
- **5.** Wait. `status` shows `next permitted at`; a cycle that starts before that time ends `rate_limited` without calling GitHub. When GitHub's reply carries no usable reset time, the wait is 3600 seconds (`rate_limit_clamped`; design question Q3). `reset --rate-limit` clears the wait (section 11); do that only when you know the limit has been lifted.
- **6.** `lock_missing` on a new setup (you have not run `init-state` yet, or the state directory is gone): run `init-state` (section 5); if the directory existed before and is gone, see section 8.3. `store_missing` (the lock file exists but `dispatch.json` does not), `store_invalid`, `lock_invalid`, and a `lock_missing` that appears where the directory still exists: section 11. `state_dir_unwritable`: writing failed (full disk, read-only mount or permissions); fix the cause. This reason is written to stderr only, because the audit log lives in the same directory.
- **7.** Run `superclaude issue-watch status` and find the issue in the cycle's decision lines (section 10.3). Section 11 says what to do for each entry state.
- **75.** Another cycle or a `reset` holds the lock. One occurrence is harmless. If every cycle reports it, look for a long-running `superclaude issue-watch` process, or make the interval longer. A cycle needs at most 240 seconds, inside the 5-minute cadence.

**Precedence.** When several conditions hold in one cycle, the exit code is the first present of 2, 6, 7, 5, 3, 4. Exit 75 is returned only when nothing else happened. A 7 (an entry written `failed`, or the `launch_unknown` or `spawn_error` outcome of a launch) ends the cycle's work: nothing after a launch-step outcome is read or written, so no `gh` call and no rate-limit stop can follow it, and in practice 7 is the last condition a cycle raises. Only a 6 can still follow it (the final write of the store), and then the exit is 6.

### 10.2 Reason codes

The audit log accepts only the 86 names of `REASON_TABLE` in the package's `audit.py` (the table below lists 85 of them; the other one is `ready_level_none`, described in `issue-watcher-status-pipelines.md` section 14.11); a name outside the table cannot be written. The rows are grouped by exit code and then by the kind of line that carries the reason. Two names, `cycle_complete` and `cycle_crashed`, are [PROPOSAL] names added while the watcher was built; confirm or rename them after the shadow run.

| Exit | Line | Reason | Meaning |
|---|---|---|---|
| 0 | cycle | `disabled` | The `DISABLED` file exists (section 9) |
| 0 | cycle | `disabled_mid_cycle` | `DISABLED` appeared just before the launch; nothing was started |
| 0 | cycle | `not_enabled` | `enabled` is `false` and this was not a dry run; no external call was made |
| 0 | cycle | `cycle_complete` [PROPOSAL] | The cycle ran to its end with no stop |
| 0 | decision, skip | `not_approved` | No approval counts: the label is absent or was removed later, or its latest application was not by a user account that passes the rule of section 3.1 (in the approvers file, or a maintain or admin role holder when `approver_roles` is `"on"`, and not excluded). When the roster was unreadable, the decision line carries the detail `roles_unreadable` (see the warning `approver_roles_unreadable` below) |
| 0 | decision, skip | `approval_before_trigger` | The approval is not strictly later than the trigger label |
| 0 | decision, skip | `approval_before_init` | The approval is at or before the store's creation time (section 5) |
| 0 | decision, skip | `events_incomplete` | The label history cannot be trusted: two label events in the same second, or no trigger label event found |
| 0 | decision, skip | `events_unreadable` | The label history could not be read |
| 0 | decision, skip | `edited_after_approval` | The approval was cancelled: at or after the approval time the issue title or body was edited, or a comment written by an account other than the watcher's own login was added or later edited (who wrote the comment decides, not who edited it). A comment written by the watcher's own login does not cancel the approval and does not stop the work. Clearing the `Approved` field keeps the watcher from launching work it has not launched yet; it does not stop a session that was already started (section 9). To approve again: finish all edits, clear the `Approved` field, wait a few seconds, and set it to `Yes` as one of the approvers. The approver is told by a comment on the issue and through the coordinator (section 6) |
| 0 | decision, skip | `project_mismatch` | The issue is not on the configured Project, not in Research, Spec, Plan, Implement, Debug or Ready, or archived |
| 0 | decision, skip | `project_unreadable` | The Project could not be read for this issue |
| 0 | decision, skip | `unassigned` | The issue has no assignee |
| 0 | decision, skip | `assigned_other` | The assignee set is not exactly the watcher's login |
| 0 | decision, skip | `already_dispatched` | The store holds an entry for the issue that blocks a launch |
| 0 | decision, skip | `in_backoff` | An earlier attempt `failed`; the watcher waits 10 minutes |
| 0 | decision, skip | `day_cap` | 50 launches already count in the last 24 hours |
| 0 | decision, skip | `budget_exhausted` | The limit of 35 `gh` calls per cycle or the cycle's time ran out; the issue is not marked as examined and is tried again |
| 0 | decision, skip | `revalidation_failed` | The re-read just before the launch found a change: the issue closed, a label gone, another assignee, the approval voided or replaced, or the Project check failed |
| 0 | decision, skip | `marker_unreadable` | The issue's comments, where a claim marker would be, could not be read |
| 0 | decision, skip | `edits_unreadable` | The issue's edit history could not be read |
| 0 | decision, skip | `level_gated` | The issue's Pipeline is not None while the ship gate is closed (`GOVERNED_LEVELS_ALLOWED` is False); nothing was started |
| 0 | decision, skip | `blocked` | Before a start: the issue has an open blocker (GitHub's "blocked by" link to an issue that is not closed); nothing was started, and it is checked again in a later cycle. The approval rules are unchanged while it waits: a comment by an account other than the watcher's own login, or a title or body edit, still cancels the approval, so the issue must be approved again. After a start: the watcher marked the started claim as stopped by a blocker, because no claim comment appeared for 60 minutes and the list shows a blocker open or closed since the start. That start no longer counts toward the day cap, the issue stays skipped after the blocker closes, and only `reset` (section 11.2) or a claim comment changes it. The cause is not proven. Only an issue the watcher still discovers can be marked |
| 0 | decision, skip | `implement_source_unknown` | The issue is in Implement and the watcher has no record of the Status it came from |
| 0 | decision, skip | `implement_source_invalid` | The issue is in Implement and came from a Status other than Backlog, Ready or In review |
| 0 | decision, skip | `implement_coordinator_move` | The move to Implement was made by the watcher's own login (an advance marker newer than the last observed Status) |
| 0 | decision, skip | `implement_mover_unauthorized` | The newest Project Status move was not a move to Implement by a person who passes the rule of section 3.1 (the approvers file, or a role holder when `approver_roles` is `"on"`; `approval_excluded_ids` is honoured). When the roster was unreadable, a role-only mover is refused here |
| 0 | decision, skip | `implement_move_not_newer` | A claimed issue was not re-armed: its move to Implement is not newer than the launch, or than the replay of a lost launch, so it is the move the entry already used. Move the issue out of Implement and back in to re-arm it |
| 0 | decision, skip | `implement_level_none` | The issue is in Implement and its Pipeline is None |
| 0 | decision, skip | `retry_due` | A dry run only: an `unknown` entry is due for its one replay; nothing was written or started |
| 0 | decision, skip | `retry_stage_changed` | The stage prompt rebuilt from the issue's current Status and Pipeline differs from the prompt of the first launch; the replay is not made and the retry is closed |
| 0 | decision, entry | `attempts_exhausted` | The third `failed` attempt; the entry is `abandoned` and the issue is not launched again unless you reset it |
| 0 | decision, entry | `pending_orphan` | A `pending` entry was found at the start of a cycle; it is now `abandoned`. A session may have started, so check it (section 11) |
| 0 | decision, entry | `claim_not_observed` | A `launched` entry whose 60-minute lease ended with no claim marker; it is now `abandoned` |
| 0 | decision, entry | `launched` | The launch call succeeded and the entry is `launched`. In a dry run it means "would launch" and no entry is written |
| 0 | decision, entry | `claimed` | The session's own claim marker was seen (also when someone claimed the issue by hand); this state is final |
| 0 | decision, entry | `retry_started` | The one retry of an `unknown` entry was saved as closed just before Orca is called; it stays as the last reason only if the cycle died before the result was recorded |
| 0 | decision, entry | `retry_launched` | The replay succeeded with the same operation id; the entry is `launched` with a new 60-minute lease |
| 0 | decision, entry | `retry_not_attempted` | The one retry was closed with no replay: the re-read found the issue changed since the approval (the re-read check, the assignee or Project check, an edit after the approval, or a different stage prompt). It is the entry's last reason in every case; the decision line shows it, or `edited_after_approval` or `retry_stage_changed` for those two causes. The entry stays `unknown` |
| 0 | decision, note | `re-approved` | Not a reason: the value of the `note` key, written when the approval event differs from the stored one |
| 0 | warning | `discovery_count` | 80 or more trigger-labelled issues were found; at 100 the exit is 4 |
| 0 | warning | `clock_skew` | GitHub's clock and the machine's clock differ by more than 60 seconds |
| 0 | warning | `approver_roles_unreadable` | `approver_roles` is `"on"` and the role read failed: one line per cycle, with `role_read_kind` (a closed word of section 3.2) and `wait_s` for a rate limit. No one is approved through a role. With a list the cycle goes on; a config with no list stops (exit 3, or 5 for a rate limit). `status` shows the latest one |
| 0 | warning | `approvers_stale` | A config that reads `approvers_source` (roles off): the list could not be read or was bad, and the saved copy of section 3.7 (at most 3600 seconds old) was used. The line carries `approvers_commit` (40 hex characters) and `approvers_age_s`. The cycle goes on |
| 0 | warning | `blockers_unreadable` | The issue's blocker list could not be read in full. Before a start an open blocker seen in it still skips the issue; otherwise the start goes on, so a blocked issue can be started. On a started entry nothing is marked. One line per issue per cycle |
| 0 | warning | `store_size_limit` | The saved `dispatch.json` is above 1,048,576 bytes (1 MiB) after the cycle's save, or the cycle removed entries to get under it, or the cycle compacted entries into rows (the line is then also written when the saved file is under 1 MiB). The line carries `store_bytes` (the size in bytes of the saved file), `trimmed_entries` (how many launch-free `failed` entries were removed; 0 when none could go) and `compacted_entries` (how many finished tombstones and claimed entries older than 10 days became compact rows, issue 821; 0 when none did). You read it in `audit.jsonl`; `status` does not show it. It is written after the save returns, once per saving cycle in which the store is over the limit or entries were removed or compacted. The cycle goes on and its exit code does not change |
| 0 | warning | `notice_sent` | The notice step after the cycle posted the approval-cancelled comment on the issue (section 6). The line carries `issue` |
| 0 | warning | `notice_failed` | The notice step could not make the comment for this issue: a read or the post failed, or the step met an error for it. The post is not confirmed: a post that timed out or lost its reply may still have landed, and a later run then finds its marker and posts no second one; otherwise a later run tries again. The line carries `issue` |
| 0 | warning | `notice_rate_limited` | GitHub answered a read or the post of the notice step with a rate limit. The step tried to store the hour's wait (a held lock or a failed save leaves it unstored) and made no further GitHub call in that run. The line carries `issue` |
| 0 | warning | `note_failed` | The note for the coordinator (`approval-cancelled.json`) could not be written for this issue; this does not stop the comment half, which runs under its own conditions. The line carries `issue` |
| 0 | warning | `dry_run_shadow_reset` | `dry-run.json` could not be read and was replaced by an empty one |
| 0 | decision or warning | `operator_reset` | Written by `reset`: a decision line for a reset issue, a warning line for `--rate-limit` |
| 1 | cycle | `cycle_crashed` [PROPOSAL] | An unexpected exception ended `once`; written to stderr only |
| 2 | cycle | `config_invalid` | The configuration file is missing or malformed, or breaks a rule of section 2 (including a `state_dir` on a network filesystem, a `repo` outside the two organizations and an `approvers_source` other than the retired list) |
| 2 | cycle | `approvers_invalid` | The approvers file (or, with `approvers_source`, the list text read from GitHub, with no usable saved copy) breaks a rule of section 3 |
| 2 | cycle | `platform_unsupported` | The machine is not Linux |
| 2 | cycle | `worktree_invalid` | `worktree` is not an existing directory |
| 2 | cycle | `origin_mismatch` | The worktree's `origin` is not the fork (section 1.3); checked at the start and again just before a launch |
| 2 | cycle | `orca_not_found` | No Orca binary passed the `orca-cli` check (section 1.2) |
| 2 | cycle | `account_id_mismatch` | The logged-in account's id differs from `owner_account_id` |
| 2 | warning | `reset_refused` | `reset` refused the request and changed nothing |
| 3 | cycle | `login_invalid` | The logged-in login does not have the shape of a GitHub login |
| 3 | cycle | `gh_auth_failed` | `gh` refused, or a failure on a shared read could not be classified |
| 3 | cycle | `gh_timeout` | A call timed out, or the 240-second budget left no time to start one |
| 3 | cycle | `gh_non_json` | `gh` printed something that is not the expected JSON |
| 3 | cycle | `project_read_failed` | The Project read failed, usually for a missing scope (section 1.1) |
| 3 | cycle | `approvers_unreadable` | A config with no list: the role list could not be read (a rate limit gives exit 5 instead). A config that reads `approvers_source`: the approvers list could not be read from GitHub (timeout, rate limit, no login, a missing branch or file, a truncated or binary file) and no saved copy inside the 3600-second window exists (section 3.7). Nothing is launched. The `cycle` line carries `approvers_commit` only when a list was read |
| 4 | cycle | `truncated` | 100 or more matching issues were returned |
| 4 | cycle | `discovery_duplicate` | An issue number appeared twice in the discovery reply |
| 5 | cycle | `rate_limited` | A rate limit applies: GitHub gave a reset time within 3600 seconds, or `next_permitted_at` is still in the future |
| 5 | cycle | `rate_limit_clamped` | GitHub gave no usable reset time, so the wait is 3600 seconds |
| 6 | cycle | `store_invalid` | `dispatch.json` is unreadable or invalid |
| 6 | cycle | `store_missing` | `dispatch.json` does not exist although `lock` does (section 11.5) |
| 6 | cycle | `lock_missing` | The `lock` file does not exist (on a new setup: run `init-state`) |
| 6 | cycle | `lock_invalid` | `lock` is a symlink, a directory, or not owned by you |
| 6 | cycle | `state_dir_unwritable` | Writing to the state directory failed; stderr only |
| 7 | decision, entry | `prompt_invalid` | The prompt builder refused the issue number; the entry is `failed` |
| 7 | decision, entry | `revalidation_transient` | The re-read before the launch timed out or got a server error; the entry is `failed`, retried after 10 minutes, and abandoned after the third failure |
| 7 | decision, entry | `spawn_error` | Orca could not be started; the entry is `abandoned` |
| 7 | decision, entry | `launch_unknown` | Orca's outcome is not known (timeout, malformed reply or non-zero exit); the entry is `unknown` |
| 7 | decision, entry | `retry_unknown` | The replay's outcome is not known (timeout, reply that is not JSON, or no recognisable reply); the entry stays `unknown` and the retry is closed |
| 7 | decision, entry | `retry_refused` | Orca refused the replay with an error code; the entry stays `unknown` and the retry is closed |
| 7 | decision, entry | `retry_protocol_fault` | Orca's replay reply was an error with exit 0, or carried a different operation id; the entry stays `unknown` and the retry is closed |
| 7 | decision, entry | `retry_spawn_error` | The Orca process for the replay could not be started; the entry stays `unknown` and the retry is closed |
| 75 | cycle | `lock_held` | Another process holds the lock, or the lock file was replaced |

### 10.3 Reading the audit log

`audit.jsonl` has one JSON object per line, with sorted keys. It is rotated at 5 MiB into `audit.jsonl.1` to `audit.jsonl.4`. No issue title, body, label name or error text is ever written to it. A cycle writes its decision lines first and its one `cycle` line last. Every line has `kind`, `ts`, `host`, `login`, `cycle_id`, `dry_run` and `reason`. The kinds add these keys:

| Kind | Further keys |
|---|---|
| `cycle` | `exit`, `gh_calls`, `duration_ms`, `blocker_reads` (the requests made for blocker lists this cycle); optional `discovery_count`, and `clock_skew_s` (the offset in whole seconds between GitHub's clock and the machine's, on every cycle that read GitHub's date; the `clock_skew` warning is written only above 60 seconds) |
| `decision` | `issue`, `approver_id`, `approval_event_id`, `approved_at`; optional `state` (only when an entry was written, never in a dry run) and `note` |
| `warning` | optional `issue`, `discovery_count`, `clock_skew_s` |

To follow one issue, search for its decision lines:

```bash
grep '"issue": 42,' ~/.local/state/superclaude/issue-watch/audit.jsonl
```

Three facts help when you read it:

- The candidate that stops a cycle gets no decision line. The `cycle` line carries the stop reason, so a cycle that ends `origin_mismatch` or `rate_limited` shows no line for the issue it was examining.
- A cycle looks at 10 candidates at most and launches at most one issue.
- When the audit file cannot be written, or a failure happens before the state directory is known, the same facts go to stderr as one JSON line with `kind`, `ts`, `host`, `exit` and `reason`. `reset` also writes that line for the usage errors it finds before it reads the configuration.

`status` reads this log too (section 10.4). The `discovery_count` of a `cycle` line is the sample that `status` shows as `last_discovery.count`. The `discovery_count` warning line is written only when a cycle finds 80 or more issues, so its absence does not mean that no count was recorded. `status` counts the `decision` lines of this log in `skip_counts`.

### 10.4 The status command

`superclaude issue-watch status` reads local files only: `dispatch.json`, the `DISABLED` file and the tail of the audit log (the last 256 KiB of `audit.jsonl` and `audit.jsonl.1`). It takes no lock, writes nothing and calls neither GitHub nor Orca. It exits 0 when healthy, 1 when unhealthy (the last completed cycle is more than 900 seconds old, or there is none) or when three bad cycles ended in a row (exit 3, 4, 5, 6 or 7 with no completed cycle between them; section 12), 2 when the configuration file is invalid and 6 when the store cannot be read. `superclaude issue-watch status --json` prints these fields:

| Field | Type | Meaning |
|---|---|---|
| `healthy` | bool | The last completed cycle is no more than 900 seconds old |
| `last_completed_cycle_age_seconds` | int or null | Seconds since the last cycle that ended with exit 0 and no stop; null when there is none |
| `disabled_since` | UTC string or null | The time the `DISABLED` file was last touched |
| `next_permitted_at` | UTC string or null | The end of a rate-limit wait |
| `counts` | object | The number of entries in each state |
| `day_cap_used` | int | Launches that count in the last 24 hours, out of 50; the start of a blocked entry does not count |
| `stale` | list of `{issue, state, last_reason, updated_at}` | `unknown` entries, and `abandoned` entries with the reason `pending_orphan`, that are older than 24 hours |
| `blocked` | list of `{issue, updated_at}` | Entries the watcher marked as stopped by a blocker (reason `blocked`); `counts` still shows them under `abandoned` |
| `retry` | list of `{issue, operation_id, cwd, argv, retry_state, retry_at, retry_reason}` | `unknown` entries that carry an operation id and a directory, with the command to retry them by hand while the retry gate is closed and the retry is not closed (section 11.4). `retry_state` is `pending` (a replay is allowed and the gate is open), `closed` (the one retry was used or closed) or `not_possible`. `retry_at` is the UTC time the retry was closed, else null. `retry_reason`: for `not_possible`, why no replay is possible (`retry_id_unusable`, `retry_no_prompt`, `retry_context_changed` or `retry_too_old`), or `gate_closed` when the entry could be replayed but the gate is closed; for `closed`, the entry's last reason; for `pending`, the issue's last skip reason in the audit tail, or null. `argv` is null once the retry is closed, while the gate is open, and when no valid claim prompt was recorded |
| `cycle_streak` | object | The three-bad-cycles rule: `count` (0 to 3), `alert` (bool), `last_bad_reason`, `window_complete`, `skipped_lines`, `unknown_exits`, `evidence` (`complete`, `error`, `missing`, `limited` or `short`) and, only after a read error, `read_error` |
| `approver_roles_warning` | object or null | The newest `approver_roles_unreadable` warning of the last cycle in the audit tail: `role_read_kind` and `wait_s` (seconds; each is null when the warning line has no usable value). Null when that cycle wrote none. A warning with no `cycle` line after it belongs to a cycle that is still running |
| `last_discovery` | object | The discovery count in the audit tail: `count` (int or null: the `discovery_count` of the newest real `cycle` line that has a valid one; null when there is none, and when no audit file was read), `sample` (`latest`: the newest real `cycle` line carries that count; `previous`: a newer real `cycle` line has no valid count, so the number is from an older cycle; `unknown`: there is no count), `warning` (bool or null: true when `count` is 80 or more, the `DISCOVERY_WARN` threshold; null when `count` is null) and `evidence` (below). Dry-run `cycle` lines are ignored |
| `skip_counts` | object | Skip decisions in the audit tail: `by_reason` (object of reason code to number of recorded decisions, sorted alphabetically by reason code; `{}` when the tail was read and holds none; null when no audit file was read), `evidence` (the same token as in `last_discovery`) and `ignored_lines` (int: the lines the reader could not use, plus the `decision` and `cycle` lines these two objects rejected as malformed; a torn fragment at the end of a file is not counted) |

After the `stale` lines the text form prints `blocked: N` and, for each blocked entry, `issue <n>: marked blocked <time>; the cause is not proven. Confirm that no claim session runs, then reset <n> --forfeit-guarantee`.

Dry runs never count as completed cycles, so `status` reflects real cycles only. The text form prints the same facts, one per line, and the retry commands under `retry:`. Two of its lines are new, `last discovery:` and `skips in audit tail:`, printed after the roles line and before `counts:`. The evidence tag is left off when the evidence is `complete`, and the skips line adds `; ignored lines: <n>` to it when `ignored_lines` is above 0:

```text
last discovery: 85 (warning: 80 or more) [evidence: limited]
skips in audit tail: day_cap=2, not_approved=14 [evidence: limited]
```

With `previous` the first line reads `last discovery: 85, previous sample`; with no count or no audit file it reads `last discovery: unknown`, and the skips line reads `skips in audit tail: unknown` when no audit file was read and `none` when the tail was read and holds no skip decision.

How to read the two new objects:

- **The window.** They count only the retained tail: at most 256 KiB across `audit.jsonl` and `audit.jsonl.1`. How much time that covers depends on how much the log grows. `audit.jsonl.2` to `.4` are never read.
- **What is counted.** `by_reason` counts recorded skip-decision occurrences, not different issues: an issue skipped in 20 cycles adds 20. Dry-run decisions are not counted. A `decision` line counts when its reason is of kind `skip` in the reason table (section 10.2); `operator_reset`, the launch outcomes and the warnings do not. A skip reason added to the table later is counted without any change to `status`. A decision line with a missing or unknown reason, a reason that is not text, an issue that is not a whole number from 1 up to the largest issue number the watcher accepts or a `dry_run` that is not true or false is not counted and adds to `ignored_lines`.
- **The evidence token** is the first that applies, in this order: `error` (the read failed; the numbers read before the failure are kept and tagged `error`, and `cycle_streak.read_error` shows the cause), `missing` (no audit file was read), `partial` (the reader skipped damaged lines, the two objects rejected lines, or a file read ends in a torn fragment; one torn fragment at the end of `audit.jsonl.1` can keep `partial` on until `audit.jsonl` grows past 256 KiB), `limited` (the 256 KiB budget cut the window; this is the usual reading once `audit.jsonl` passes 256 KiB) and `complete`. `complete` describes the read window only. It does not say that every skip was recorded: a decision line that could not be written is not in the log. To look for lost lines, check the cron log for the stderr fallback lines (section 10.3), as the `stderr_fallback_seen` check of `cycle.shadow_acceptance` does.
- **Missing is not zero.** With no audit file read, `count`, `warning` and `by_reason` are null, never 0, and the text form says `unknown`.
- **No lock.** `status` takes none, so while a cycle is writing, the counts can already include that cycle's decision lines while `last_discovery` still shows the previous cycle's count, because the `cycle` line is written last (section 10.3).
- **Retry reasons.** `retry[].retry_reason` of a `pending` entry still takes the newest skip decision of that issue in the tail, dry runs included. The new counts leave dry runs out.

### 10.5 The SLO numbers

The design defines four service numbers: the 95th percentile of the time from approval to launch, the share of cycles in the last 7 days that ended with exit 0, the share of launched entries that were claimed within the 60-minute lease, and the count of stale entries. The command `superclaude issue-watch slo` prints them, with a word that says how complete the evidence was. Like `status`, it reads local files only: `dispatch.json` and every audit file, `audit.jsonl` and `audit.jsonl.1` to `.4`, up to about 26 MiB in total. It takes no lock, writes nothing, creates no audit file and calls neither GitHub nor Orca. It is a report and not an alert: it exits 0 whenever it could compute the numbers (also when a number has no samples), 2 when the configuration file is invalid and 6 when the store is missing or cannot be read.

```bash
superclaude issue-watch slo
superclaude issue-watch slo --json
superclaude issue-watch slo --config <path to another repository's config>
```

The text form prints one `key: value` line per field, in the order below; `--json` prints the same keys sorted by name. A number with no samples prints `none` (`null` in JSON).

| Field | Meaning |
|---|---|
| `approval_to_launch_p95_s` | The 95th percentile (nearest rank) of the seconds from approval to the `launched` line, over every launched line that was read |
| `cycle_exit0_share` | The share of counted cycles in the last 7 days that ended with exit 0. Cycles that ended `disabled` or `not_enabled`, and dry-run lines, are left out |
| `claimed_within_lease_share` | The share of launched entries whose `claimed` line came before the 60-minute lease ended, over every launched line that was read. A launch whose lease still runs is not counted yet. Dry-run lines count toward none of the first three fields |
| `stale_count` | From the store: entries that are `unknown`, or `abandoned` with the reason `pending_orphan`, and older than 24 hours (the `stale` list of `status`) |
| `window_days` | `7`. The window of `cycle_exit0_share` only |
| `evidence` | How complete the audit evidence was; the four words are below |
| `lines_read` | The number of audit lines read and parsed |
| `skipped_lines` | The number of complete lines that were damaged and left out |
| `files_read` | The audit files from which at least one byte was read, oldest first |
| `oldest_line_ts` | The earliest time on a line that was read, or `none` |
| `read_error` | `audit_unreadable` when an audit file could not be read, else `none` |

The `evidence` word:

- `complete`: every audit file that was opened was read from its start. It does not prove the files reach back seven days: the oldest file is dropped at each rotation, and a rotation that lands during the read (the reader takes no lock) can drop it before it is opened. Check `oldest_line_ts` for the span.
- `limited`: the size budget cut a file before its start, so the numbers cover only the newest lines that were read.
- `missing`: no audit file was read. The three audit numbers print `none`; `stale_count` still comes from the store.
- `error`: an audit file could not be read (`read_error` says so). The numbers cover only the lines read before the failure.

Read `evidence` before you read a number: a week of numbers needs `complete`, a `skipped_lines` of 0 (`evidence` does not count damaged lines, which are left out of every number) and an `oldest_line_ts` at least 7 days before now.

### 10.6 Seven-day review (FU-10)

Wait until the watcher has been live for seven days. Then:

- Run `superclaude issue-watch slo` (or with `--json`). If `evidence` is not `complete`, say so in the review and do not read the numbers as the whole week.
- Record the printed block as an issue comment on issue 820, or as a ledger line. A person writes it: neither the watcher nor this command posts anything.
- Take the decision to keep the watcher on or to switch it off from the owner, in chat.

Who posts the numbers and the first live enable date are open owner decisions, and this runbook fixes neither. The live-test record `docs/designs/issue-watcher-live-test.md` is where the enable date will be known, once its steps U5, U9 and U11, which have not been run, have run.

**Deferred.** The seven-day review itself is not done yet: it waits for the first live enable. The first live enable date will be written in `docs/designs/issue-watcher-live-test.md`; this runbook states none. When seven days have passed from that date, take these three steps:

- Run `superclaude issue-watch slo` and check that `evidence` is `complete`.
- Record the printed block as an issue comment or a ledger line.
- Take the keep-or-switch-off decision from the owner, in chat.

## 11. Recovery

Recover only with the commands below. Never edit `dispatch.json`, `lock` or `audit.jsonl` by hand. `reset` takes the same lock as `once`; if it exits 75, wait a moment and run it again. Each `reset` outcome writes one audit line, a `decision` or `warning` line and never a `cycle` line.

### 11.1 Look first

Run `superclaude issue-watch status`. The `counts` line shows how many entries are in each state:

| State | What it means | Your action |
|---|---|---|
| `failed` | A step before the launch failed. The watcher tries again after 10 minutes, up to 3 attempts | None |
| `pending` | A launch was being started. It is seen only inside a cycle; a later cycle makes it `abandoned` (`pending_orphan`) | Check the session (11.2) |
| `launched` | Orca was asked to start the session. The watcher waits up to 60 minutes for the claim marker | None |
| `unknown` | Orca's outcome is not known. The entry leaves this state by a claim, a `reset`, the blocked mark (it becomes `abandoned` with the reason `blocked`), or (once the gate is on, which it is not yet) the one gated replay to `launched` | 11.2 or 11.4 |
| `abandoned` | The watcher gave up: `spawn_error`, `pending_orphan`, `claim_not_observed` or `attempts_exhausted`, or it marked a started claim as stopped by a blocker (`blocked`) | 11.2 |
| `claimed` | The session's claim marker was seen. This state is final | None |

For an `unknown` or `abandoned` entry, every cycle also looks in the issue's comments for the session's claim marker. If the session did start after all, the entry becomes `claimed` by itself and needs no reset. The `stale` list of `status` holds `unknown` entries and `pending_orphan` entries older than 24 hours.

### 11.2 Forfeit the guarantee for one issue

By default the watcher launches an issue at most once. `reset` removes that protection for one issue. Use it only for an entry in the state `abandoned` or `unknown`, and only after you have checked the session:

1. Look at the issue for the claim comment written by the watcher's login (it carries the hidden text `<!-- sc:issue:claim -->`) and look in Orca for a session for that issue. This runbook gives no Orca command for the second check. Owner check: use whatever Orca view you normally use.
2. If a session exists or the comment is there, do not reset. The next cycle records `claimed` from the comment.
3. If there is no session, run:

```bash
superclaude issue-watch reset 42 --forfeit-guarantee
```

On success it prints `issue 42 may now be launched a second time` and exits 0. That sentence is a warning: the entry is removed, and the issue goes through every check again. If its labels and approval are still valid, a later cycle launches it again. The earlier launch still counts toward the day cap for 24 hours, except for an entry that `status` lists as blocked, whose start `reset` gives back. For a blocked entry the cause is not proven and no claim comment is expected, so confirm in Orca that no claim session runs before you reset it.

The command refuses with exit 2, and changes nothing, when the issue has no entry or the entry is in another state; it prints `issue-watch: reset refused: issue 42 has no abandoned or unknown entry; nothing changed`. `reset` also clears a compact tombstone, the short record the watcher keeps for an issue that failed three times (issue 821); a compact `claimed` record is refused as a `claimed` entry is. It also exits 2 for a wrong argument list: an issue number without `--forfeit-guarantee`, or `--rate-limit` together with an issue number, or neither of the two. It exits 6 for a store or lock fault and 75 when the lock is held.

### 11.3 Clear a rate-limit wait

```bash
superclaude issue-watch reset --rate-limit
```

It prints `rate limit cleared` and clears only `next_permitted_at`. Use it when `status` shows `next permitted at` in the future and you know the limit is over. If the limit is still in force, the next cycle meets it again and sets a new wait.

### 11.4 The retry command for an unknown entry

**State of the feature.** The live test of the retry (steps U1 to U12, follow-up FU-1 and FU-8) has been run only in part. The results are copied from `issue-watcher-live-test.md` (Parts A and B of 2026-12-02 and the U2 line at the end of Part B) as it states them: U1 PASS (by hand, and in the watcher run of Part B); U2 PASS (normal launch, issue 1098; the first hand run of U2 was a FAIL on the path of the operation id, which is fixed); U3 NOT OBSERVED; U4 ADMITTED-AS-NEW; U5 NOT RUN; U6 NOT RUN; U7 PASS; U8 PASS; U9 NOT RUN; U10 NOT OBSERVED; U11 NOT RUN; U12 PASS. U5, U9 and U11 need the Orca restart and are not done, so the gate, which needs a recorded PASS for U1, U2 and U9, still lacks its U9 PASS, and the gate `AUTO_RETRY_ALLOWED` in the package's `launch.py` is False. So the watcher does not replay an `unknown` launch yet: today only the hand command below exists. Nothing but a reviewed commit, made after the live test, opens the gate; no setting or environment variable does.

**The automatic replay (only when the gate is on).** The watcher tries the replay once by itself, in the next cycle, for an `unknown` entry that meets all of these: it carries an operation id in Orca's format, the prompt of the first launch, and the directory it was launched from, which is the configured `worktree`; and its launch began less than 24 hours ago. The cycle reads the claim marker first: a marker means `claimed` and no replay. Otherwise it re-reads the issue like a launch does, and it re-reads the issue's edits and comments against the approval before it calls Orca. An edit after the approval, a changed stage prompt, or an issue that no longer passes the re-read (closed, a label or the approval gone, another or no assignee, a wrong Project) closes the retry with no replay (`edited_after_approval`, `retry_stage_changed`, then the entry's last reason `retry_not_attempted`). A transient read failure, an exhausted budget or a closed ship gate defers it to a later cycle and spends nothing. The retry is saved as closed (`retry_started`) before Orca is called, so a crash can never lead to a second replay. A replay that succeeds with the same operation id makes the entry `launched` (`retry_launched`) with a new 60-minute lease; any other result leaves it `unknown` and exits 7 (section 10.2). The cycle starts no fresh launch after a replay.

**Blockers.** An open blocker defers the automatic replay (`blocked`) and spends nothing. Once the entry is marked blocked (section 10.2) it is no longer due for a replay, so it stops delaying other replays. A blocker list that cannot be read lets the replay go on, with a `blockers_unreadable` warning. A deferred replay is lost at the 24-hour retry age limit. Until the blocked entry is marked or ages out, if it is the lowest-numbered due one, it takes each cycle's one re-check.

**What `status` shows.** For each `unknown` entry that carries an operation id and a directory, `status` prints the issue number, the directory to run from (the one stored with the entry), the retry state, and a command or an instruction:

```text
retry: 1
  issue 42: run from /absolute/path/to/worktree
    retry not_possible (gate_closed)
    <orca> agent launch ... --retry-launch <operation id> --json
```

The state line is `pending`, `not_possible` or `closed`, with the time the retry was closed and the reason in brackets when there are any. A closed retry reads like this, and no command is printed:

```text
retry: 1
  issue 42: run from /absolute/path/to/worktree
    retry closed at <UTC time> (retry_unknown)
    the one retry is closed: inspect the session in Orca first; run `reset 42 --forfeit-guarantee` only after confirming that no session runs
```

The command is printed only while the gate is closed and the retry is not closed. Run it by hand only then. Once the gate is on, `status` prints no command and you run nothing by hand: the watcher owns the one replay, and a second one started by hand could start a second session. After the retry is closed, inspect the session in Orca (11.2, step 1) before any `reset N --forfeit-guarantee`; `closed` means the one retry was used or closed, not that a session ran.

The command is the original launch command with `--retry-launch <operation id>` inserted before `--json`, and it starts with the bare name `orca-ide` or `orca`, whichever is first on your `PATH`. Change to the printed directory and run the printed line unchanged. It does not change the store. If the session starts, the next cycle sees the claim marker and records `claimed`. If it does not, the entry stays `unknown` and shows under `stale` after 24 hours; then use 11.2. Owner check: what Orca does with a retry for an operation id it does not know is not verified here; the live test (follow-up FU-1) records it.

### 11.5 A broken store or lock

The reasons `store_invalid`, `store_missing` and `lock_invalid` (exit 6), and a `lock_missing` where the state directory still exists, mean the store or the lock file is damaged. (`lock_missing` on a new setup is not damage: run `init-state`, section 5.) Do not repair the files and do not restore an older copy of the store, because an older copy allows launches that already happened (risk R11). Move the whole state directory aside and create a new one. First stop whatever runs `once` on a timer, if anything does. Then keep the old directory as evidence:

```bash
mv ~/.local/state/superclaude/issue-watch ~/.local/state/superclaude/issue-watch.broken
```

Then create the new state and check it:

```bash
superclaude issue-watch init-state
superclaude issue-watch check-config
```

The new store has a new creation time, so every earlier approval is void. Set the `Approved` field again on the issues you want considered, as in section 5. The new store also does not remember earlier launches; that record is in the `.broken` directory. Do not re-approve an issue whose session already started. `state_dir_unwritable` is different: it is not damage. Fix the disk, the mount or the permissions, and nothing else needs to change.

## 12. Alerting

The watcher sends no alerts itself. Two rules say when to alert, and `superclaude issue-watch status` applies both:

- The age rule: alert when `last_completed_cycle_age_seconds` is above 900 or null. 900 seconds is three missed 5-minute cycles.
- The three-bad-cycles rule: alert when the three newest counted cycles in the audit log each ended with exit 3, 4, 5, 6 or 7 and no completed cycle came in between (`cycle_streak.alert` in `status --json`).

`status` exits 1 when either rule is met, 2 when the configuration is invalid and 6 when the store cannot be read, so the check can be one command whose non-zero exit raises the alert:

```bash
superclaude issue-watch status > /dev/null || echo "issue watcher needs attention"
```

The `echo` stands in for your alert. A second form passes the `status` text into the alert, so the message shows which rule fired:

```bash
out=$(superclaude issue-watch status) || echo "issue watcher needs attention: $out"
```

`status` reads only local files (the store, the `DISABLED` file and the last 256 KiB of the audit log), takes no lock and calls neither GitHub nor Orca, so it is cheap to run often. Things to know:

- A planned stop raises the alert too. A cycle that ends `disabled` or `not_enabled` does not count as completed (section 9), and neither does a dry run, so `status` is unhealthy during the shadow run and while the kill switch is on.
- A check that runs inside the same workspace is silent when that workspace is stopped, and a stopped workspace polls nothing (risk R9 of the design). Run the check somewhere else if you need to hear about that.
- The sink is the exit code of `status`, and nothing else is built (follow-up FU-4 is done in that form). The watcher writes no marker file and posts nothing; the transport that turns a non-zero exit into a message is your choice, and a monitor decides how often to repeat it, because every check made while the rule is met exits non-zero.
- How `status` counts a cycle in the audit log. Only a cycle that ended exit 0 with the reason `cycle_complete` is good and clears a run. Exit 0 with any other reason (`disabled`, `not_enabled`) is neutral, so a planned stop cannot clear an alert. Exits 3, 4, 5, 6 and 7 are bad. Exits 1, 2 and 75 are neutral by default: exit 2 can hide a 3 or 4 of the same cycle, because a cycle writes one exit and exit 2 outranks both, and the owner may add 2 to the bad set (`ALERT_EXITS`). A dry run is neutral. A line that is damaged is counted and skipped in `status --json` as `skipped_lines`, and never changes the exit.
- The poller must run `status` at least once per cycle period (5 minutes here). The rule is level-triggered and `status` keeps nothing: one completed cycle clears a run of bad cycles, so a slower poller can miss an alert that a later good cycle already cleared. A cleared run is not shown anywhere (owner decision OQ-I1: documented only).
- Only `audit.jsonl` and `audit.jsonl.1` are read, and at most 256 KiB of them. After a rotation the window can be cut: `status --json` then shows `evidence` `limited` or `short`, and an undecided window never raises the alert.
- The discovery warning (`last_discovery.warning`, true at 80 or more) and the skip counts (`skip_counts`) are information only. They never change the exit code of `status`, never raise either alert rule and never remove the trigger label from an issue.
- Some cycles never reach the audit log, so the three-bad-cycles rule cannot see them. Not in `audit.jsonl`: exit 1 `cycle_crashed`, exit 2 from loading the configuration, exit 6 `state_dir_unwritable` (these three go to stderr only), any `OSError` while rotating or appending, and a cycle killed in the middle. The store stamp is saved before the audit lines are appended, so a failure to append only the audit lines can leave the age fresh. The age rule is the guard for all of these, because it needs a completed cycle in the last 900 seconds.
- Under `run-all`, the sweep writes no `cycle` line for some repositories, and only the age rule covers them, at the pace of the sweep: `account_rate_wait` while the account waits for its rate limit, a repository that is not enabled, a configuration that is unreadable or invalid (the exit code of `run-all` covers this one too: `sweep: unhealthy (a config was refused)`, exit 1), and a failed pre-check, `loop_cap` when a sweep runs out of time, and a tick dropped by `flock -n` while the previous sweep still runs (the cron entry of `issue-watcher-zero-setup-coder-handoff.md`, line 23). A child that is killed during a sweep is covered by the exit code of `run-all` as well: it prints `sweep: unhealthy (a child failed)` and exits 1 (`_report` in `cli.py`). The cron entry of the zero-setup handoff writes that output to a log and mails nothing, so a monitor has to read that log or the exit code of `run-all`. The sweep cases above are in `run_sweep` in `dispatch.py`.
- Several repositories. Under zero-setup `run-all`, check each repository: run `superclaude issue-watch status --config <file>` for every `*.json` file in `<config dir>/issue-watch.d/` (not an old sibling `<name>-approvers.txt` or its `.retired-<date>` rename, which a host that moved to source mode may still hold) and raise the alert when any call exits non-zero. The default config directory is `~/.config/superclaude` (owner decision OQ-I2: the runbook loop, no new mode of `status`):

  ```bash
  for f in ~/.config/superclaude/issue-watch.d/*.json; do
    [ -e "$f" ] || continue  # no file matches: the pattern stays literal, so check nothing
    superclaude issue-watch status --config "$f" > /dev/null || echo "issue watcher needs attention: $f"
  done
  ```

  A bare `status` checks only `~/.config/superclaude/issue-watch.json` and exits 2 when that file does not exist.

## 13. While enabled

These rules hold from the moment `enabled` is `true`:

- **Never claim by hand an issue that carries the trigger label** (risk R14). A hand claim and a launched session can then run at the same time and do the same work twice. If you want to work an issue yourself, remove the trigger label from it first.
- **Remove the trigger label from issues that are claimed** (risk R3). The watcher reads at most 100 open trigger-labelled issues assigned to its login and ends exit 4 (`truncated`) at 100, so claimed issues that keep the label eventually stop all dispatch. The `discovery_count` warning appears at 80. The command is shown below the list.
- **Run one enabled workspace per GitHub login** (OD-8 of the design). The local record cannot see another workspace, so two enabled workspaces on one login could launch the same issue twice. Every audit line carries `host`, so a double enablement shows up as lines from two hosts for one `login`. Every workspace also multiplies the GitHub calls. By the design's proposed figures, one workspace makes 2 calls in an idle cycle (24 an hour, 0.48% of the 5,000-an-hour limit) and at most 37 in a busy one. The notice step after the cycle adds, for each cancelled approval, one or more pages of the marker read, one read of the field events and at most one post, all inside the same 240 seconds.
- **Leave an approved issue alone.** An approval is cancelled by any of these made at or after the approval time: an edit to the title or body; a new comment written by an account other than the watcher's own login; or a later edit to such a comment (who wrote the comment decides, not who edited it). The issue is then `edited_after_approval`, and anyone who can comment can cause that (risk R17). A comment written by the watcher's own login does not cancel the approval and does not stop the work. Clearing the `Approved` field keeps the watcher from launching work it has not launched yet; it does not stop a session that was already started (section 9). To approve again: finish all edits, clear the `Approved` field, wait a few seconds, and set it to `Yes` as one of the approvers (section 5).
  - **The issue now carries a notice.** After the cycle, a separate step posts one comment on the issue with the steps to approve again and writes a note that the coordinator reads (section 6). The limits of the comment:
    - A comment posted under the approver's own account may not send that person a GitHub notification, which is why the coordinator is told too.
    - Both notices are made on the first run that reaches the cancel rule for the issue, which waits while the daily launch limit is reached.
    - The notice is also made on an issue where approving again starts nothing by itself (an issue in Backlog, In progress, In review or Done, off the board, or Ready with no Pipeline level), because the cancel rule runs before those checks; its wording says "If the issue should still be worked on" for that reason.
    - A run with too little time left, for example after a slow launch, posts nothing and leaves the comment to a later run.
    - Once a run has stored a rate-limit wait it posts no further comment, and notes exist only for the approvals it found before the limit; later runs inside the wait write neither.
    - On a full disk the wait is not saved, and the step may call GitHub until its own first rate-limit reply.
    - A rate limit met by the notice step is stored for that repository only, so the sweep over all repositories goes on to the next repository, whose own run is expected to meet the limit and report it (not tested).
    - A failed comment is tried again on each later run that reaches the rule, with one `notice_failed` line per try.
    - Two machines running the watcher under one login can both post, and so can two runs that overlap on one machine (for example a manual `once` beside a scheduled one), because `once` takes no all-repository lock and the store lock is released when the cycle returns.
    - An approval given in the seconds between the last approval read and the post still gets the comment.
    - Nothing is sent at the retry re-check. An issue the watcher has already dispatched gets neither notice, except a claimed issue that a person's move to Implement re-armed: it gets both if its approval is then found cancelled.
  - **The limits of the coordinator row:**
    - It is read only when a coordinator wakes.
    - It is state: a row is kept while the watcher keeps seeing the cancelled approval, it is removed when the approval was last seen more than 14 days ago or when a newer cancelled approval of the same issue replaces it, and above 500 rows the one seen longest ago is removed.
    - After the watcher was off or rate limited for more than 14 days a row comes back with a new first time, and the coordinator's own record decides whether the owner is told again.
    - The notes file is written without a lock, so one update can be lost when runs overlap, and the next run writes it again.
    - The coordinator tells the owner once, so an approval given again since the note still appears in that one telling, and a lost coordinator note repeats it once.
    - When the comment that cancelled the approval is deleted, the same approval may count again and be claimed, and the row stays listed until it is no longer seen for 14 days (whether GitHub still returns a deleted comment was not tested).
    - A project whose approvals folder or worktrees folder is missing, or whose store cannot be read, gets no listing at all and so no cancelled row.
    - If the state directory cannot be written, neither the note nor an audit line can be written, and the notice step's only local record is one line on the command's error stream.
  - **The first runs after this change.** They post one notice comment, and list one coordinator row, for every issue whose approval is already cancelled, in every repository the watcher serves. A posted comment cannot be taken back.
- **Change the approvers file deliberately.** It is an additional, static list of who can approve; with `approver_roles` `"on"`, the maintain and admin role holders approve as well, and `approval_excluded_ids` overrides both. After each edit, run `check-config` and compare the modification time, the count and, with `--roles`, the transition report with your notes (section 3; risk R10). Removing a person's role takes effect within one cron period plus 240 s, but an id that is still in the file keeps approving until you remove it.
- **Expect sessions to stay open.** A launched session runs until it ends (risk R7 of the design). The watcher starts at most one session per cycle and counts at most 50 starts in 24 hours (a start given back for a blocked claim no longer counts, so more than 50 can happen), so look at the open sessions now and then. Since 2026-11-17 each of those claim sessions ends after its comments at level `none` (the only level that launches while the ship gate is closed) and the coordinator, not the watcher, starts the worker in worktree `issue-<N>` (before that date the claim started a governed agent of its own at the default `worktree` level, superseded). Risk to monitor: the watcher's caps count only its own launches, not the workers a coordinator starts, so the number of open sessions can be higher than the caps suggest (see `docs/designs/issue-pipeline-fu1.md`).
- **Check `status` regularly.** It lists `stale` entries (section 11) and shows the day cap used.

To remove the trigger label from a claimed issue (42 here):

```bash
gh issue edit 42 --repo IronbellyOrg/IronClaude --remove-label issue-watch:trigger
```

## 14. Deployment gate and permissions

### 14.1 The live test (follow-up FU-1)

One live test is run on a test issue by an agent, on your go in chat, and its record is written and committed. Reading that record is the one owner check that stays before the first real cycle (owner decision of 2026-11-18, kept for issue 823 on 2026-12-04): the automatic path ([section 0.1](#01-the-automatic-path)) turns `enabled` on after its first-run check without reading the record, so nothing in the code enforces this check, and on the hand path `enabled` becomes `true` in section 8.6. The test must:

- show that a prompt that begins with `/sc:issue` runs as a slash command in the launched session; if it does not, nothing works (risk R1);
- record the permission mode of each session kind the test starts (section 14.1.2);
- capture Orca's real replies for a successful launch and for an `unknown` outcome, and the real shapes of the issue events, the `lastEditedAt` field and the `projectItems` field;
- replace every `_assumed_shape` fixture in `tests/issue_watch/` with those captured replies, with `uv run pytest tests/issue_watch/` still passing.

#### 14.1.1 Capture sheet

These are commands for the agent that runs the live test, not commands run by the implementation. Replace angle-bracket placeholders before running them; `<orca>` is the binary accepted in section 1.2. The query and projection placeholders `<EDITS_QUERY>`, `<PROJECT_ITEMS_QUERY>`, `<EVENTS_JQ>`, `<MARKER_JQ>` and `<REREAD_JQ>` mean the exact string constants of those names in `src/superclaude/cli/issue_watch/github.py`, not the placeholder text itself. For another page, use `<page>` or append `-f 'after=<cursor>'` to the GraphQL commands, as their builders do. The Project query returns all items; compare `<project id>` locally, not as an extra command argument. Capturing gaps does not waive the deployment gate above.

| Fixture file | What it stands for | Command or situation producing the reply | On demand? |
|---|---|---|---|
| `gh_issue_list.json` | Discovery JSON: issue number, label names, assignee logins and open state | `gh issue list --repo IronbellyOrg/IronClaude --state open --label '<trigger label>' --assignee '<owner login>' --json number,labels,assignees,state -L 100` | Yes, with prepared test issues |
| `gh_issue_reread.json` | Projected REST issue re-read, including lower-case state and label/assignee arrays | `gh api --method GET 'repos/IronbellyOrg/IronClaude/issues/<test issue>' --jq '<REREAD_JQ>'` | Yes |
| `gh_api_user_include.json` | Own login and account id with the HTTP status line, headers and blank line | `gh api user --include` | Yes |
| `gh_api_user_include_429.json` | Rate-limited login reply with headers, Retry-After and accompanying stderr | `gh api user --include` when it returns HTTP 429; preserve stdout and accompanying stderr separately | No: capture if seen; otherwise the record says it stayed assumed |
| `rest_events_page.json` | Projected label/unlabel/rename events, actor fields and nulls | `gh api --method GET 'repos/IronbellyOrg/IronClaude/issues/<test issue>/events' -F per_page=100 -F 'page=<page>' --jq '<EVENTS_JQ>'` | Yes for prepared events; record null/deleted-actor cases only if seen |
| `rest_comments_marker.json` | Projected comment ids, logins, times and claim-marker booleans, including null login | `gh api --method GET 'repos/IronbellyOrg/IronClaude/issues/<test issue>/comments' -F per_page=100 -F 'page=<page>' --jq '<MARKER_JQ>'` | Yes for prepared comments; record null-login cases only if seen |
| `graphql_edits.json` | Issue/comment edit timestamps, null lastEditedAt or author, and comment paging | `gh api graphql -f 'query=<EDITS_QUERY>' -F 'number=<test issue>'` | Yes for test issue edits; deleted-author cases only if seen |
| `graphql_project_items.json` | Project items, archived flag, Project node id, Status value and paging | `gh api graphql -f 'query=<PROJECT_ITEMS_QUERY>' -F 'number=<test issue>'` | Yes with a test issue on `<project id>` |
| `gh_graphql_rate_limited.json` | GraphQL RATE_LIMITED error type and message | `gh api graphql -f 'query=<PROJECT_ITEMS_QUERY>' -F 'number=<test issue>'` when rate limited | No: capture if seen; otherwise the record says it stayed assumed |
| `gh_graphql_insufficient_scopes.json` | GraphQL INSUFFICIENT_SCOPES error type and message | `gh api graphql -f 'query=<PROJECT_ITEMS_QUERY>' -F 'number=<test issue>'` with a separate test credential lacking Project read access | With a controlled test credential, if GitHub returns this form |
| `gh_stderr_auth_401.json` | HTTP 401 authentication-failure stderr and login advice | `gh api user --include` with a separate invalid test credential; capture stderr | With a controlled test credential |
| `gh_stderr_rate_403.json` | HTTP 403 rate-limit stderr | `gh api user --include` when a secondary rate limit returns HTTP 403; capture stderr | No: capture if seen; otherwise the record says it stayed assumed |
| `gh_stderr_rate_429.json` | HTTP 429 rate-limit stderr | `gh api user --include` when rate limited with HTTP 429; capture stderr | No: capture if seen; otherwise the record says it stayed assumed |
| `gh_stderr_http_502.json` | HTTP 502 transient-failure stderr | `gh api --method GET 'repos/IronbellyOrg/IronClaude/issues/<test issue>/events' -F per_page=100 -F 'page=<page>' --jq '<EVENTS_JQ>'` during a gateway failure; capture stderr | No: capture if seen; otherwise the record says it stayed assumed |
| `gh_stderr_scope_read_project.json` | Missing read:project scope stderr | `gh api graphql -f 'query=<PROJECT_ITEMS_QUERY>' -F 'number=<test issue>'` with a separate test credential lacking Project read access; capture stderr | With a controlled test credential, if GitHub returns this form |
| `orca_launch_success.json` | Successful launch JSON, outcome, receipt detail and non-empty operation id | `<orca> agent launch --agent claude --worktree 'path:<worktree>' --surface terminal --prompt '/sc:issue --claim <test issue>' --json` | Yes: the single test launch |
| `orca_launch_unknown.json` | Lost-reply error JSON on stderr, unknown-outcome code and error operation id | `<orca> agent launch --agent claude --worktree 'path:<worktree>' --surface terminal --prompt '/sc:issue --claim <test issue>' --json` if the launch reply is lost; preserve the actual error channel | No: capture if seen; otherwise the record says it stayed assumed |
| `orca_launch_no_operation_id.json` | Exit-0 launch JSON with no operation id, treated as unknown | `<orca> agent launch --agent claude --worktree 'path:<worktree>' --surface terminal --prompt '/sc:issue --claim <test issue>' --json` if its exit-0 reply omits the id | No: capture if seen; otherwise the record says it stayed assumed |
| `orca_launch_empty_operation_id.json` | Exit-0 launch JSON with an empty operation id, treated as unknown | `<orca> agent launch --agent claude --worktree 'path:<worktree>' --surface terminal --prompt '/sc:issue --claim <test issue>' --json` if its exit-0 reply has an empty id | No: capture if seen; otherwise the record says it stayed assumed |

- Save each reply exactly as the command printed it, one file per fixture named after that fixture: stdout normally, stderr for the `gh_stderr_*` rows and the Orca error row; retain accompanying stderr separately where the fixture uses both channels, without rewriting the reply shape.
- Before handing a file over, replace real logins, numeric ids, node ids, issue titles, bodies and any token with placeholder values of the same type, keeping JSON numbers numeric and nulls unchanged.
- List every fixture that was not captured in the live-test record, explicitly saying it stayed assumed; never manufacture an error reply or repeat a launch to fill the sheet.

**State of the capture.** The record `docs/designs/issue-watcher-live-test.md` says that the sanitized replies of its Part A (the retry live test of 2026-12-02) are in `tests/issue_watch/fixtures/captured/`: `orca_launch_success.json`, `orca_retry_conflict.json` and `orca_retry_success.json`. Of the rows of the sheet above only `orca_launch_success.json` shares a name with one of those files. The record does not say that it fills the row, and it lists the captured fixtures of section 14.1 among the items it does not cover, so every row of the sheet is not captured in the live-test record. The record also captures no switch-on and no switch-off step of the watcher: the switch-on by the first-run check, the `DISABLED` file and `"enabled": false` (section 0.1) are each not captured in the live-test record, and this runbook describes them from the code (`first_run.py`, `dispatch.py`, `record.py` and `cycle.py`), not from a live observation.

The agent that runs the test writes the record as `docs/designs/issue-watcher-live-test.md` from what it observed, and you give your go in chat; you write no file (the precedent is section 6 of `docs/designs/issue-pipeline-fu1.md`). The design and the implementation do not write it. The design says only "one owner-run launch on a test issue" and does not say how to run it while `enabled` is `false`. Launch it by hand with the Orca CLI while `enabled` is still `false`, and say in the record exactly how you did it. On a Coder-template host that means before a build that contains `run-all` is deployed (the template installs the cron entry at every boot), because a passing first-run check turns `enabled` on and the same sweep starts a real cycle (section 0.1). Do not run a real `once` with `enabled` set to `true` for the test: such a cycle examines up to 10 candidates and launches the first eligible one, which need not be the test issue, and the safeguards of section 8.6 (list the issues that carry both labels first, keep the kill switch of section 9 at hand) apply whenever you switch a repository on, by hand or through `run-all`. `enabled` becomes `true` in one of two places: on the automatic path when the first-run check passes (section 0.1), and on the hand path in section 8.6. Either way you read the live-test record yourself once, before the first real cycle.

#### 14.1.2 Permission-mode record

The live test records the permission mode of every session kind it starts, in a table in `docs/designs/issue-watcher-live-test.md`. The agent that runs the test writes the rows from what it observed. You give your go and any acceptance in chat and write no file.

Session kinds: `claim` (started by the launch command, `orca agent launch --agent claude`), `worker` (started by the coordinator with `orca orchestration worker-start`), and `coordinator` (`COORD-<RepoName>`) when the test starts one. A row for one kind never covers another kind.

Write one row for each session kind and each observation, with these fields:

- session kind;
- session id, or another demonstrated terminal or session association; write "unavailable" when there is none, and never infer one from timing;
- timestamp with timezone;
- launch method: `hand` or `poll`;
- evidence reference: the argv line, the in-session indicator text or the raw hook value, exactly as seen;
- acceptance reference: the line of `docs/designs/issue-pipeline-fu1.md` that covers this kind, or "none";
- verdict.

The verdict is exactly one of these:

- `bypass (at launch)`: the argv of the live `claude` process (for example `ps -o args= -p <pid>`) holds the token `--dangerously-skip-permissions` or the token pair `--permission-mode bypassPermissions`, or the in-session indicator shows bypass. It says nothing about later changes.
- `default`: only an explicit in-session observation of default mode on that session, or a raw hook payload of that session that holds `permission_mode: "default"`.
- `other: <mode>`: an explicit other mode read from the argv or the indicator, for example `acceptEdits` or `plan`.
- `conflict`: two sources you read disagree. Record both values and pick neither.
- `unobserved`: no acceptable source was read. Say what was tried.

Never take a verdict from a missing flag, a missing `mode=` item in the session-context envelope, the hook's fallback to `default`, an environment value, the ccsession or Orca source, the launch receipt, or the absence of prompts. Match tokens exactly: `--allow-dangerously-skip-permissions` is not bypass. Do not read the process environment, because it can carry auth tokens; both ccsession knobs (`CCSESSION_PERMISSIONS`, `CC_CLAUDE_FLAGS`) end up on the argv.

A `hand` row answers only the hand launch. The watcher's own launch is a `poll` launch, which this test must not run (section 14.1). The record therefore keeps a `claim` row with launch method `poll` and verdict `unobserved` until the first real cycle after `enabled` is `true`, and says so.

The record holds these rows today, as it states them: `worker`, launch method `hand`, 2026-11-17 (date only), verdict `bypass (at launch)`, cited from `docs/designs/issue-pipeline-fu1.md` section 6, line a (Orca 1.4.245, throwaway issue 452), with the acceptance reference "none recorded"; `claim`, `hand`, 2026-12-02T06:07:57Z, verdict `unobserved` (no test launch was made); `claim`, `poll`, verdict `unobserved` (the row cannot exist before the watcher's first real poll launch); `coordinator`, `hand`, 2026-12-02T06:08:25Z, verdict `unobserved` (nothing ties a process to a `COORD-<RepoName>` terminal). The record also lists as not observed: a recorded owner acceptance for the worker, the in-session indicator of any session kind, and whether Orca applies default arguments to a launched agent.

### 14.2 Permissions of the launched session

The launch command carries no permission flag; a test pins it to its 12 elements with nothing extra (threat T10), and the retry command to 14. That pins the argv, not the mode. The mode comes from Orca's Claude command and its environment (when that command is `ccsession-orca`, ccsession adds `--dangerously-skip-permissions` unless `CCSESSION_PERMISSIONS=default` is set), from `CC_CLAUDE_FLAGS`, and from Claude Code settings. The worker the coordinator starts was observed with `--dangerously-skip-permissions` on 2026-11-17 (`docs/designs/issue-pipeline-fu1.md`, section 6, line a); the record gives that worker row no mode pass, because no acceptance for the worker is recorded there (acceptance reference "none recorded"). The `coordinator` row and both `claim` rows (hand and poll) are `unobserved` in the record. The mode of the claim session that the watcher launches has not been read. That matters because the session reads text that anyone with comment access can write: the claim reads the issue's title, body and comments (risks R13 and R18). The rules are:

- **Default: no override.** Do not add a permission flag or a default argument to the launch.
- **A bypass mode needs your acceptance.** Any mode that skips permission prompts is allowed only after you have accepted the risk, in chat. The agent records the acceptance in `docs/designs/issue-pipeline-fu1.md`, which is the one home for acceptances.
- **Owner acceptance recorded 2026-11-14.** The owner's written words: "Yes, first test session runs with permission checks off". It names the first test session only. Since 2026-11-17 the first session is the claim, which ends after its comments (design decision D2, superseded 2026-11-14 and again 2026-11-17), and the second session is a worker the coordinator starts, with no launch-level guard for the one test issue (owner decision Q34, guard G1). This acceptance is not assumed to cover that worker or the loss of the guard: give your acceptance for both in chat, where the agent records it in `docs/designs/issue-pipeline-fu1.md`; see section 8.5.
- **Record the mode you saw.** Read the mode off each session kind in the live test with the rule of section 14.1.2, and do not assume it. Tracing whether Orca applies its own default arguments to a launched agent is part of FU-1 (section 15.3).

Before the first real cycle (on the hand path: before `enabled` changes to `true` in section 8.6), each session kind needs a row with launch method `hand` whose verdict is `default`, or whose verdict is `bypass (at launch)` or `other: <mode>` together with an acceptance of yours that covers that kind. `conflict` and `unobserved` in that row give no mode pass. The `poll` row of the `claim` kind cannot exist before `enabled` is `true` (section 14.1.2), so it is not part of this condition: it stays `unobserved` until the first real cycle. The claim's `hand` row is the only evidence available before enabling: it answers the hand launch only (section 14.1.2) and says nothing about the poll launch, so your go to enable is given knowing that the poll-launched mode is still unread. This condition is an owner check, not a gate that the code enforces. The automatic path ([section 0.1](#01-the-automatic-path)) sets `enabled` to `true` after its first-run check (`src/superclaude/cli/issue_watch/first_run.py`) without reading the live-test record, so on that path the check is yours alone: you read the record (section 8.5) once, before the first real cycle, which on a Coder-template host means before a build that contains `run-all` is deployed, because the template installs the cron entry at every boot (sections 0.1 and 16). On the hand path the same check comes before section 8.6. The owner decided on 2026-11-18 that switching on is automatic and that the live-test record stays an owner check before the first real cycle (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md`, lines 106 and 107), and kept that rule for issue 823 on 2026-12-04 (decision 2, option A): the first-run check does not read the record, and this runbook does not ask for a check in `first_run`.

## 15. Residual risks and follow-ups

### 15.1 Residual risks R10 to R19

The design accepts R10 to R18. R19 (this runbook) is accepted by the owner for now (2026-12-03). Their likelihood and impact ratings are proposals in the design and are not repeated here.

| Id | Risk | Mitigation or acceptance |
|---|---|---|
| R10 | An approver who is demoted, removed or compromised stays valid until you edit the approvers file | Closed for role holders (issue 753): with `approver_roles` `"on"`, a demoted person stops approving within one cron period plus 240 s (section 3.2). The remaining residue is a file, generated or hand-written, that still holds a demoted person's id: that id keeps approving until you remove it, as a static id. `check-config --roles` lists the file ids that hold no role (`approvers_file_id_without_role`). The stricter rule is tracked by issue 1138. A stored plan approval row still releases a worker after its approver is demoted (section 3.5; accepted, no issue filed) |
| R11 | A restored older store allows launches that already happened | Restoring a backup of the store is unsupported |
| R12 | Two stores on one login (two workspaces) can launch an issue twice | One enabled workspace per login; the `host` key on every audit line; the API cost multiplies by the number of workspaces |
| R13 | Edits or comments made after the re-read reach the session | The deployment gate and the permission mode recorded per session kind in the live-test record (section 14.1.2) |
| R14 | A hand claim at the same time as a launch duplicates work | Section 13: never claim a trigger-labelled issue by hand |
| R15 | An approval removed, or `DISABLED` created, after the spawn has started cannot stop the session | Accepted; the check before the launch stops anything not yet started |
| R16 | Clock jumps distort the lease, the backoff, the day cap and the ordering, but never the launch count | Accepted; the 300-second tolerance for claim markers and the `clock_skew` warning make a skew visible |
| R17 | Any commenter can stall an approved issue until it is approved again | Set the `Approved` field again (section 13). The issue now carries a notice comment with the steps to approve again, and the coordinator tells the owner; the limits of both are in section 13 |
| R18 | The integer-only prompt keeps issue text out of the prompt but not out of the session, because the claim reads title, body and comments | The deployment gate, the permission mode recorded per session kind in the live-test record (section 14.1.2; a verdict of `default` still runs allow-listed tools without a prompt), and the rule "unchanged since approval"; accepted |
| R19 (this runbook) | An approval is trusted by login only: while the owner and the AI helpers share one login (#722) the watcher cannot tell a person's approval from an agent's, whatever the number of approvers (#753) | The `Approved` field is set by hand (section 13), the `warning: approver_is_launch_account (static_list)` line of `check-config` (the launch account approves through its role by default; `approval_launch_account_allowed: false` stops that, and a hand-listed launch account is flagged by this warning), and the verdict of section 14.1.2; accepted by the owner for now (2026-12-03) |

### 15.2 When to revisit the design

The design chose a poller in each workspace (option A). Follow-up FU-7 tracks the nine conditions under which to revisit that choice:

1. Stopped workspaces cause excessive waiting.
2. Latency or API use becomes unacceptable.
3. Centralized approval or audit becomes necessary.
4. Duplicate claims persist.
5. Account binding becomes available.
6. Workspace tokens cannot read Projects.
7. Event-time Project changes matter.
8. A shared ledger becomes necessary.
9. Recurring workspace execution proves impossible.

### 15.3 Follow-ups

None of these is built by this work.

| Id | Item | When |
|---|---|---|
| FU-1 | Live test; replace every `_assumed_shape` fixture; trace whether Orca applies default agent arguments to a launched agent. State in `issue-watcher-live-test.md`: the retry live test of 2026-12-02 (Parts A and B) is recorded (see FU-8), the permission-mode table has a `bypass (at launch)` row for the 2026-11-17 worker and `unobserved` rows for the claim (hand and poll) and the coordinator, and the slash-command check, the capture-sheet fixtures and whether Orca applies default arguments are listed there as not observed | Its record is read once before the first real cycle (sections 0.1 and 8.5) |
| FU-2 | Cron entry `"0 */5 * * * *"` (six fields, seconds first), and a persisted `state_dir` if `$HOME` is not | After FU-1 and the shadow run |
| FU-3 | Fine-grained token scope. The code reads an optional read-only token (section 1.1); the run with a real token, which confirms the permissions, is still open. The `read:project` note of section 1.1 applies to the `gh` login. A GitHub label relay (option D) is the first fallback if workspace Project access fails | When the owner creates the token |
| FU-4 | Alerting on staleness, and after three bad cycles in a row: built, with the exit code of `status` as the sink; the transport is the operator's choice | Done; add a transport when you want one |
| FU-5 | ETag conditional reads to cut the cost of unchanged reads | When the call budget is under pressure |
| FU-6 | Per-actor permission checks in the launched session | After #722 gives agents their own login |
| FU-7 | Track the nine revisit conditions of section 15.2 | Ongoing |
| FU-8 | Automatic retry with `--retry-launch`: built as W11 (issue 819) behind the gate `AUTO_RETRY_ALLOWED`, which is False; the live test (steps U1 to U12) is only partly done: U1, U2, U7, U8 and U12 PASS; U4 ADMITTED-AS-NEW; U3 and U10 NOT OBSERVED; U5, U6, U9 and U11 NOT RUN; the gate needs a U9 PASS, so the watcher does not replay yet (section 11.4) | After FU-1 confirms the retry command and a reviewed commit opens the gate |
| FU-9 | The role check itself is built (issue 753, section 3). What is left: confirm that the token every watcher host uses can list collaborators (gate U-3 was confirmed once, for one host's `gh` credential on 2026-12-03; section 3.6) | Before `approver_roles` is set to `"on"` on a host (`check-config --roles` reads `readable`) |
| FU-10 | DEFERRED: the seven-day review itself waits for the first live enable (steps U5, U9 and U11 of `issue-watcher-live-test.md` are not run yet). SLO review with `superclaude issue-watch slo` (sections 10.5 and 10.6) | After 7 days live |
| FU-11 | A size bound or pruning rule for finished entries, which grow by about 2,200 a year at the day cap. Issue 821 trims launch-free `failed` entries and compacts finished tombstones and claimed entries older than 10 days into rows; a compact row is less than a third of the size of a full entry. The rows are never removed, so the file can still pass 1 MiB (the `store_size_limit` warning keeps reporting it) | When the store is above 1 MiB |
| FU-12 | Replace the network-filesystem deny-list for `state_dir` with an allow-list of local filesystem types | When per-host facts are gathered |
| FU-13 | Approving again in one step after an approval was cancelled. Not built. Until then the approver clears the `Approved` field by hand, waits a few seconds, and sets it to `Yes` | With issue 776 (the approval skill) |
| FU-14 | Only approvers' comments cancel an approval. Not built. Until then any comment written by a login other than the watcher's own still cancels an approval, and an edit to the title or body always does; the approver approves again by clearing and setting the `Approved` field by hand | After issue 722 (the owner and the AI helpers share one login) |

### 15.4 Coder#477

> Option A makes IronbellyOrg/Coder#477 unnecessary unless B or C is revisited. Options B and C, and Coder#477, return only on a revisit condition: the workspace cannot run a reliable cron, or one poller per login becomes unworkable.

## 16. Rollout checklist

On a Coder-template host the first five items below are the whole list: the cron entry runs `superclaude issue-watch run-all`, which sets each repository up and switches it on after its first-run check ([section 0.1](#01-the-automatic-path)). The items after them are the hand-path fallback, for a host without the template or for one repository you set up yourself. You run these items; the live test and its record (sections 14.1 and 8.5) are run by an agent on your go, and nothing in the implementation runs any of it.

- Owner check, once, before `run-all` can run on a timer (on a Coder-template host: before a build that contains `run-all` is deployed, because the template installs the cron entry at every boot, row R6 of `docs/designs/issue-watcher-zero-setup-coder-handoff.md`): read the live-test record ([section 8.5](#85-the-live-test-record)). The agent that runs the [live test (section 14.1)](#141-the-live-test-follow-up-fu-1) with the [capture sheet (section 14.1.1)](#1411-capture-sheet) writes the record, which is then committed; the agent also replaces the fixtures with the [captured replies (section 14.1.1)](#1411-capture-sheet), and `uv run pytest tests/issue_watch/` must pass, as the [live-test gate (section 14.1)](#141-the-live-test-follow-up-fu-1) requires. The first-run check does not read the record, so this check is yours.
- Check the host with `superclaude issue-watch run-all --dry-run`. It lists what the sweep would do and writes no configuration and no `first-run.txt`. On a Coder-template host this comes before the first real sweep only if you do it before the build that contains `run-all` is deployed (run the dry run with the new build's own `superclaude`); after the deploy the entry may already be sweeping, and the dry run only shows what later sweeps would do.
- Keep the [kill switch (section 9)](#9-the-kill-switch) at hand: create `DISABLED` in the repository's state directory to stop it from starting anything. Before the first sweep that directory does not exist yet, so create it first with `mkdir -p`. While `DISABLED` exists, the dry-run cycles of the first-run check end at once with the reason `disabled`, so those steps pass without doing any work. As with the dry run, on a Coder-template host this comes before the first real sweep only if it is done before the deploy.
- Install or confirm the cron entry for `superclaude issue-watch run-all` (the line is in `docs/designs/issue-watcher-zero-setup-coder-handoff.md`; a Coder-template host already gets it at every boot, so look at it with `crontab -l`). A passing first-run check switches a repository on and the same sweep starts its first real cycle. That is why the record check comes first, and why the dry run and the kill switch come first only when they are done before the deploy.
- Read `<state dir>/first-run.txt` once the first real sweep has written it. A first line of `first-run: passed` means the repository is enabled; `first-run: failed <step>: <reason>` leaves it off and names the step ([section 0.1](#01-the-automatic-path)).

Hand-path fallback, in this order:

- Complete the [pre-flight checks (section 1)](#1-pre-flight).
- Create the [configuration (section 2)](#2-the-configuration-file) with `enabled: false`.
- Prepare the [approvers (section 3)](#3-who-can-approve-and-the-optional-local-list), [labels (section 4)](#4-label-setup) and [`init-state` (section 5)](#5-create-the-state-and-re-approve-earlier-issues).
- Complete the [24-hour shadow run (section 7)](#7-shadow-rollout) and [review it (section 8.1)](#81-review-the-shadow-run).
- Pass the [two-process lock test (section 8.2)](#82-two-process-lock-test).
- Pass the [state-directory restart test (section 8.3)](#83-the-state-directory-survives-a-restart).
- Verify the [staleness alert (section 8.4)](#84-the-staleness-alert).
- Only then [set `enabled` to `true` (section 8.6)](#86-set-enabled).
- Install the [cron entry for `once` (section 8.7)](#87-install-the-cron-entry-fu-2).

## 17. The automatic path (replaces the hand steps of sections 2 to 5)

The text of this section moved to [section 0.1](#01-the-automatic-path), so that the reader meets it before the hand steps. This heading stays so that citations of section 17 still resolve. The 2026-12-01 amendment (issue 949) that this section carried is kept at the end of section 0.1.
