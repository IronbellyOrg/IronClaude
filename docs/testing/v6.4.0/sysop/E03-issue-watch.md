# Sysop E2E Test Guide - `issue-watch` (the issue watcher) (`v6.4.0`)

Anchor: v6.4.0 (tag f06c16c61, `superclaude --version` prints 6.4.0)

Supersedes: `docs/testing/master-51f0c9a1/sysop/E03-issue-watch.md` (anchor 51f0c9a1). That guide stays as a historical record. What changed since it was written: `status` prints two more lines (`last discovery`, `skips in audit tail`) and `status --json` two more keys (`last_discovery`, `skip_counts`) (Step 6); with `owner_account_id` set, `check-config` prints `warning: approver_is_launch_account (static_list)` in place of `launch_account: unknown`, and the older `role_opt_in` warning no longer exists (Step 4); the `cli.py` and `cycle.py` line numbers moved. The command group still has the same 7 subcommands: `check-config`, `init-state`, `once`, `reset`, `run-all`, `slo`, `status`.

- **Capability:** `superclaude issue-watch` polls GitHub for issues that a trusted person approved and starts one Orca claim session (Orca is the worktree and agent manager this team uses) for each. `check-config`, `status` and `slo` only read. `init-state` creates the state folder. `once` runs one poll cycle. `run-all` runs one `once` for every Orca repository. `reset` gives up a safety guarantee on purpose.
- **Audience:** system operator / administrator (the owner of the watcher)
- **Gate:** the watcher does nothing until the operator turns it on and trusts it, in four ways. (1) The configuration key `enabled` is `false` unless set (`raw.get("enabled", False)`, `src/superclaude/cli/issue_watch/cycle.py:279`), and `once` without `--dry-run` stops with `not_enabled` when it is false (`cycle.py:1150-1151`). (2) The configuration file needs a `project_id` of the form `PVT_...`, an absolute `worktree` and exactly one of `approvers_file` or `approvers_source` (`cycle.py:246-381`). (3) The approvers file must be a regular file owned by the user who runs the watcher and not writable by group or others (`_read_checked_file`, `cycle.py:395-443`). (4) `reset` forfeits the "launch each issue at most once" guarantee and refuses to run without an explicit flag (`src/superclaude/cli/issue_watch/cli.py:486-490`). Who may approve an issue on GitHub (the `Approved` issue field, the approvers list in the IronClaude repository, the maintain and admin roles) is GitHub configuration outside this guide, `UNVERIFIED (not run: needs GitHub access)`.
- **Source of truth:** `src/superclaude/cli/issue_watch/cli.py:35-669`; `src/superclaude/cli/issue_watch/cycle.py:34-130,246-505,681-719,869-889,1147-1210`; `src/superclaude/cli/issue_watch/audit.py:28-115`; `src/superclaude/cli/issue_watch/dispatch.py:54-173,350-508`; `src/superclaude/cli/issue_watch/repos.py:72-144`; `src/superclaude/cli/issue_watch/defaults.py:25-163`; `docs/designs/issue-watcher-setup.md` (sections 0.1, 9, 10.1, 10.4, 10.5, 11); real `--help` of every subcommand and the runs below
- **Est. time:** Tier A: 3 minutes. Tier B: 30 to 40 minutes. Tier C: depends on your GitHub and Orca setup (optional).

## What each tier needs

| Tier | Needs | Writes | Status of the expected results |
|---|---|---|---|
| A (Steps 1 and 2) | `superclaude` on your `PATH`; nothing else | nothing | run for real against v6.4.0 on 15 December 2026 |
| B (Steps 3 to 10) | Linux (the watcher refuses other systems, `check_platform`, `cycle.py:383-388`), `bash`, `git`, `flock`, `python3`, `superclaude` | files under `/var/tmp/e03` only; `HOME` is a throwaway folder in every command | run for real against v6.4.0 on 15 December 2026; every output below was seen. No GitHub call, no Orca call |
| C (Step 11) | a GitHub login with the right scopes, a Project, the Orca CLI, a Coordinator worktree | GitHub and Orca state | `UNVERIFIED (not run: needs GitHub access and Orca)` |

## Preconditions

- IronClaude v6.4.0 installed (tag `f06c16c61`): `superclaude --version` prints `SuperClaude, version 6.4.0`, and `superclaude issue-watch --help` lists the 7 subcommands. Check the version first: on the host where this guide was run the `superclaude` on `PATH` (`/usr/local/bin/superclaude`) still printed `SuperClaude, version 6.1.0`, so the run used the checkout's own `.venv/bin/superclaude` as `SC` (the guide's Step 3 takes `SC` from `command -v superclaude`; set `SC` by hand before Step 3 if yours is not 6.4.0 yet).
- Linux with `bash`, `git`, `flock` (from util-linux), `python3`, `sed` and `grep`.
- `/var/tmp/e03` does not exist (`[ ! -e /var/tmp/e03 ] && echo OK` prints `OK`). The folder is under `/var/tmp` and not `/tmp` on purpose: `run-all` skips a repository whose path is under `/tmp` (`_in_tmp`, `repos.py:72-74`), and Step 10 needs fixture repositories it does not skip.
- **Privilege/gate satisfied.** Tier B needs no privilege: it uses a configuration file you write, `enabled` false, a state folder under `/var/tmp/e03` and `HOME=/var/tmp/e03/home`. The real configuration (`~/.config/superclaude/issue-watch.json`), the real state (`~/.local/state/superclaude/issue-watch/`) and the real cron entry are never touched. Tier C uses real GitHub and Orca and needs the owner's authority.
- **Safety.**
  - Every Tier B command runs through `iw` or `ra` (Steps 3 and 10), which set `HOME=/var/tmp/e03/home`. A `superclaude issue-watch` command typed without them would read your real configuration.
  - No Tier B step calls GitHub or Orca. The one `once` that gets as far as the poll (Step 8, kill switch) stops at the `DISABLED` file before any GitHub call (`_steps`, `cycle.py:1208-1210`; audit line `gh_calls: 0`). Step 10 uses a fake `orca` script that only prints a list.
  - Never run `reset` against your real configuration while following this guide.
  - Never run `once` (with or without `--dry-run`) or `run-all` without `--dry-run` against a real configuration to "see what happens": a real cycle can start an Orca session for a real issue.

## What you're verifying

- The command group has exactly the seven subcommands above (real `--help`).
- `check-config` validates the configuration, the worktree and the approvers list, writes nothing, and names the reason in one stderr line with exit 2 (`_config_exit`, `cli.py:86-95`).
- `init-state` creates a state folder with mode 0700 holding `dispatch.json` and `lock` (mode 0600), and refuses to run twice with exit 6 (`cli.py:378-391`).
- `status` and `slo` read local files only. `status` exits 1 when the watcher is unhealthy, `slo` exits 0 whenever it could compute a report (`cli.py:270-274,301-322`).
- `reset` needs exactly one of `ISSUE --forfeit-guarantee` or `--rate-limit` (`cli.py:486-490`).
- `once` obeys the `enabled` key, the `DISABLED` kill-switch file and the lock (`cycle.py:1147-1210`).
- `run-all --dry-run` lists what a sweep would do, with a closed reason per skipped repository, and writes and starts nothing (`dispatch.py:350-508`).

---

## Steps

### Tier A - the command surface (read-only)

#### Step 1 - The group lists seven subcommands `[FREE]`

**Do:**

```bash
superclaude issue-watch --help | sed -n '/^Commands:/,$p'
```

**Expected result:** seven lines, in this order (real output at v6.4.0; the group is defined at `cli.py:108-123`):

```text
Commands:
  check-config  Validate the configuration, worktree and approvers list;...
  init-state    Create the state directory, store and lock; refuse if a...
  once          Run one poll cycle and exit with its code (design 4.3).
  reset         Forfeit the launch guarantee of one issue, or clear the...
  run-all       Run one sweep over every Orca repository: one `once` child...
  slo           Report the four service-level numbers over every audit...
  status        Report health, counts, stale entries and retry commands...
```

(The descriptions are cut to the width of your terminal; the seven names and their order are what matter. There is no `repos` subcommand: `superclaude issue-watch repos` answers `Error: No such command 'repos'. Did you mean 'reset'?`, seen on 15 December 2026.)

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 2 - With no configuration file, `check-config` refuses with exit 2 `[FREE]`

**Do:**

```bash
HOME=/var/tmp/e03-nohome superclaude issue-watch check-config --config /var/tmp/e03-none.json; echo "exit=$?"
```

**Expected result:** (`load_config`, `cycle.py:254-264`; `_config_exit`, `cli.py:86-95`)

```text
{"exit": 2, "host": "<your host name>", "kind": "cycle", "reason": "config_invalid", "ts": "<UTC time>"}
issue-watch: config_invalid: the configuration file is missing or is not valid JSON
exit=2
```

The first line is the machine-readable fallback record on stderr; the second is the message. Neither `/var/tmp/e03-nohome` nor `/var/tmp/e03-none.json` is created.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

### Tier B - the watcher against a throwaway configuration (no GitHub, no Orca)

#### Step 3 - Build the fixture and the helpers `[LOCAL-WRITE]`

**Do:**

```bash
SC="$(command -v superclaude)"; [ -n "$SC" ] || { echo "superclaude is not on PATH"; false; }
[ ! -e /var/tmp/e03 ] || { echo "/var/tmp/e03 exists: run Cleanup first"; false; }
mkdir -p /var/tmp/e03/home /var/tmp/e03/worktree /var/tmp/e03/bin && chmod 700 /var/tmp/e03
printf '12345\n' > /var/tmp/e03/approvers.txt && chmod 600 /var/tmp/e03/approvers.txt
cat > /var/tmp/e03/issue-watch.json <<'EOF'
{
  "schema_version": 1,
  "enabled": false,
  "project_id": "PVT_e03test",
  "worktree": "/var/tmp/e03/worktree",
  "approvers_file": "/var/tmp/e03/approvers.txt",
  "state_dir": "/var/tmp/e03/state"
}
EOF
printf 'SC=%q\n' "$SC" > /var/tmp/e03/e3.sh
cat >> /var/tmp/e03/e3.sh <<'EOF'
iw() {  # iw <subcommand> [options]: issue-watch against the throwaway configuration and HOME
  local c=$1; shift
  HOME=/var/tmp/e03/home XDG_STATE_HOME=/var/tmp/e03/xdg "$SC" issue-watch "$c" --config /var/tmp/e03/issue-watch.json "$@"
}
ra() {  # ra [options]: run-all against the fake Orca and throwaway folders
  HOME=/var/tmp/e03/home "$SC" issue-watch run-all --orca /var/tmp/e03/bin/orca --superclaude "$SC" \
    --config-dir /var/tmp/e03/cfg --state-dir /var/tmp/e03/rstate --worktrees-dir /var/tmp/e03/wts "$@"
}
EOF
source /var/tmp/e03/e3.sh
iw check-config; echo "exit=$?"
```

**Expected result:** (`check_config_command`, `cli.py:325-375`; `roster_report`, `cycle.py:681-719`; seen on 15 December 2026 against v6.4.0)

```text
configuration is valid
state_dir: /var/tmp/e03/state
approvers_file mtime: <UTC time of the file>
approvers_file static_ids: 1
approver_roles: off
launch_account: unknown
exit=0
```

`launch_account: unknown` is printed because the configuration has no `owner_account_id` (`cycle.py:706-707`). No GitHub call is made: the roster is read only with `--roles` or when `approver_roles` is `on` (`cli.py:336,373`). The state folder is not created yet: `ls /var/tmp/e03/state` fails.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 4 - `check-config` refuses a bad configuration or approvers file, with the reason `[LOCAL-WRITE]`

**Do:** each case writes one variant of the configuration next to the good one and checks it. The helper `cc` prints only the message lines and the exit code:

```bash
source /var/tmp/e03/e3.sh
cfg() {  # cfg <name> <python statements that change the dict d>
  python3 - /var/tmp/e03 "$1" "$2" <<'EOF'
import json, sys
h, name, edit = sys.argv[1:4]
d = {"schema_version": 1, "enabled": False, "project_id": "PVT_e03test",
     "worktree": f"{h}/worktree", "approvers_file": f"{h}/approvers.txt", "state_dir": f"{h}/state"}
exec(edit)
json.dump(d, open(f"{h}/{name}.json", "w"))
EOF
}
cc() {  # cc <name>: check-config on /var/tmp/e03/<name>.json
  HOME=/var/tmp/e03/home "$SC" issue-watch check-config --config "/var/tmp/e03/$1.json" 2>&1 | grep -v '^{'
  echo "  -> $1 exit=${PIPESTATUS[0]}"
}
cfg unknown 'd["bogus"]=1'; cc unknown
cfg schema2 'd["schema_version"]=2'; cc schema2
cfg badproject 'd["project_id"]="nope"'; cc badproject
cfg enabledstr 'd["enabled"]="yes"'; cc enabledstr
cfg relworktree 'd["worktree"]="~/wt"'; cc relworktree
cfg noworktree 'd["worktree"]=f"{h}/missing"'; cc noworktree
cfg both 'd["approvers_source"]={"repo":"IronbellyOrg/IronClaude","branch":"integration","path":".github/issue-watch-approvers/x.txt"}'; cc both
cfg neither 'del d["approvers_file"]'; cc neither
cfg badsource 'del d["approvers_file"]; d["approvers_source"]={"repo":"IronbellyOrg/IronClaude","branch":"integration","path":"other/x.txt"}'; cc badsource
cfg approval 'd["labels"]={"approval":"x"}'; cc approval
cfg roles 'd["approver_roles"]="maybe"'; cc roles
chmod 664 /var/tmp/e03/approvers.txt; iw check-config 2>&1 | grep -v '^{'; echo "  -> writable exit=${PIPESTATUS[0]}"
chmod 600 /var/tmp/e03/approvers.txt
ln -s /var/tmp/e03/approvers.txt /var/tmp/e03/link.txt; cfg link 'd["approvers_file"]=f"{h}/link.txt"'; cc link
printf 'abc\n' > /var/tmp/e03/bad.txt; chmod 600 /var/tmp/e03/bad.txt; cfg badlist 'd["approvers_file"]=f"{h}/bad.txt"'; cc badlist
: > /var/tmp/e03/empty.txt; chmod 600 /var/tmp/e03/empty.txt; cfg emptylist 'd["approvers_file"]=f"{h}/empty.txt"'; cc emptylist
cfg owner 'd["owner_account_id"]=12345'; cc owner
```

**Expected result:** one message and `exit=2` per refusal; the last case is valid. All lines were seen on 15 December 2026 against v6.4.0 (`load_config`, `cycle.py:246-381`; `_read_checked_file`, `cycle.py:395-443`; `parse_approvers`, `cycle.py:446-474`; `validate_setup`, `cycle.py:493-505`):

| Case | Message after `issue-watch: ` | Source |
|---|---|---|
| `unknown` | `config_invalid: unknown configuration key: bogus` | `cycle.py:267-271` |
| `schema2` | `config_invalid: schema_version must be the integer 1` | `cycle.py:273-277` |
| `badproject` | `config_invalid: project_id must match PVT_ followed by 1 to 64 letters, digits, _ or -` | `cycle.py:300-304` |
| `enabledstr` | `config_invalid: enabled must be a JSON boolean` | `cycle.py:279-281` |
| `relworktree` | `config_invalid: worktree must be an absolute path (a ~ is not expanded)` | `cycle.py:331-332` |
| `noworktree` | `worktree_invalid: the worktree is not an existing directory` | `cycle.py:499-502` |
| `both` | `config_invalid: give exactly one of approvers_file and approvers_source, not both` | `cycle.py:333-336` |
| `neither` | `config_invalid: approvers_file must be an absolute path, or give approvers_source instead (exactly one of the two)` | `cycle.py:342-347` |
| `badsource` | `config_invalid: approvers_source.path must be a .txt file under .github/issue-watch-approvers/` | `cycle.py:236-242` |
| `approval` | `config_invalid: labels.approval is the Approved issue field now (R35); remove the key` | `cycle.py:295-298` |
| `roles` | `config_invalid: approver_roles must be the string "off" or "on"` | `cycle.py:324-326` |
| `writable` (mode 664) | `approvers_invalid: the approvers file is group- or other-writable` | `cycle.py:433-436` |
| `link` | `approvers_invalid: the approvers file is not a regular file` | `cycle.py:408-409` |
| `badlist` | `approvers_invalid: the approvers file holds a line that is not an account id` | `cycle.py:467-470` |
| `emptylist` | `approvers_invalid: the approvers file holds no account id` | `cycle.py:472-473` |
| `owner` | valid: the same lines as Step 3 with `launch_account: unknown` replaced by `warning: approver_is_launch_account (static_list)`, `exit=0` (so the output is `configuration is valid`, `state_dir:`, `approvers_file mtime:`, `approvers_file static_ids: 1`, `approver_roles: off`, then the warning). A launch account that is not on the list prints neither line. With an `approvers_source` configuration the word in the parentheses is `static_list_ignored` | `cycle.py:706-711` |

Not run: a `state_dir` on a network filesystem is refused with `config_invalid: state_dir is on a network filesystem` (`cycle.py:362-364`), and a `~` inside a JSON path value is not expanded. Both need a mount you may not have: `UNVERIFIED (not run: needs a network filesystem)`.

Extra case (no Step uses it; run on 15 December 2026 with the Step 3 files and one added key): the configuration key `approval_launch_account_allowed` now defaults to true (`cycle.py:133,327-329`; the key is in the allowed-key list at `cycle.py:72`), and `check-config` does not print it. Adding `"approval_launch_account_allowed": "x"` to a copy of the configuration gives `issue-watch: config_invalid: approval_launch_account_allowed must be true or false`, `exit=2` (`cycle.py:329`); with `false` the output is the six Step 3 lines, `exit=0`, so the setting is not visible in the output.

Put the approvers file back before going on: `chmod 600 /var/tmp/e03/approvers.txt` (it is already 600 after the `writable` case).

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 5 - `init-state` creates the store once `[LOCAL-WRITE]`

**Do:**

```bash
source /var/tmp/e03/e3.sh
iw init-state; echo "exit=$?"
stat -c '%a %n' /var/tmp/e03/state /var/tmp/e03/state/*
iw init-state; echo "exit=$?"
```

**Expected result:** (`init_state_command`, `cli.py:378-391`)

```text
state created: /var/tmp/e03/state
exit=0
700 /var/tmp/e03/state
600 /var/tmp/e03/state/dispatch.json
600 /var/tmp/e03/state/lock
issue-watch: a store already exists; nothing changed
exit=6
```

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 6 - `status` and `slo` read local files and report an empty watcher `[LOCAL-WRITE]`

**Do:**

```bash
source /var/tmp/e03/e3.sh
iw status; echo "exit=$?"
iw slo; echo "exit=$?"
iw status --json | head -n 40
```

**Expected result:** (`_print_status`, `cli.py:172-249`; `status_command`, `cli.py:252-274`; `_print_slo`, `cli.py:277-298`; `slo_command`, `cli.py:301-322`)

```text
healthy: no
last completed cycle age: never
disabled since: no
next permitted at: now
day cap used: 0
bad cycles in a row: 0 [evidence: missing]
last discovery: unknown [evidence: missing]
skips in audit tail: unknown [evidence: missing]
counts: none
stale: 0
retry: 0
exit=1
```

```text
approval_to_launch_p95_s: none
cycle_exit0_share: none
claimed_within_lease_share: none
stale_count: 0
window_days: 7
evidence: missing
lines_read: 0
skipped_lines: 0
files_read: none
oldest_line_ts: none
read_error: none
exit=0
```

- `status` exits 1 because no cycle has completed yet, so `healthy` is `no` (`cli.py:270-274`). `slo` exits 0: it is a report, not an alert (`cli.py:305-309`).
- `status --json` prints the same facts as keys (sorted): `approver_roles_warning` (null), `counts` (`{}`), `cycle_streak` (an object with `alert`, `count`, `evidence`, `last_bad_reason`, `skipped_lines`, `unknown_exits`, `window_complete`), `day_cap_used`, `disabled_since`, `healthy`, `last_completed_cycle_age_seconds`, `last_discovery`, `next_permitted_at`, `retry`, `skip_counts` and `stale`. The two new keys read `"last_discovery": {"count": null, "evidence": "missing", "sample": "unknown", "warning": null}` and `"skip_counts": {"by_reason": null, "evidence": "missing", "ignored_lines": 0}` on an empty watcher (`status_report`, `cycle.py:2478,2519,2598-2611`); the JSON is 31 lines, so the `head -n 40` in the command shows all of it (the older guide's `head -n 30` would cut the closing brace). `retry` is `[]` and `stale` is `[]`.
- Not covered by a step (coverage gap, `UNVERIFIED (not run: needs a populated audit tail from real cycles)`): `last discovery` and `skips in audit tail` with real numbers, and the warning that fires when a discovery returns `DISCOVERY_WARN` (80) results (`cycle.py:47,2492,2520`); the replay hint lines printed under `retry:` (`cli.py:240-249`); an operation id made by the watcher before a launch (`cycle.py:1892-1912`); the refusals `replay_refused_locally` (`cycle.py:1910`) and `retry_id_unusable` (`record.py:752`). These need cycles that really launched or were refused.
- Neither command takes a lock, writes a file or calls GitHub or Orca (`docs/designs/issue-watcher-setup.md`, sections 10.4 and 10.5).

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 7 - `reset` refuses without an explicit, single intent `[LOCAL-WRITE]`

**Do:**

```bash
source /var/tmp/e03/e3.sh
iw reset 2>&1 | grep -v '^{'; echo "exit=${PIPESTATUS[0]}"
iw reset 7 2>&1 | grep -v '^{'; echo "exit=${PIPESTATUS[0]}"
iw reset 7 --rate-limit 2>&1 | grep -v '^{'; echo "exit=${PIPESTATUS[0]}"
iw reset 7 --forfeit-guarantee; echo "exit=$?"
iw reset --rate-limit; echo "exit=$?"
ls -A /var/tmp/e03/state
```

**Expected result:** (`reset_command`, `cli.py:459-525`)

```text
issue-watch: reset needs ISSUE --forfeit-guarantee or --rate-limit, not both
exit=2
issue-watch: reset 7 needs --forfeit-guarantee
exit=2
issue-watch: reset needs ISSUE --forfeit-guarantee or --rate-limit, not both
exit=2
issue-watch: reset refused: issue 7 has no abandoned or unknown entry; nothing changed
exit=2
rate limit cleared
exit=0
audit.jsonl
dispatch.json
lock
```

- A `reset` can only forfeit the guarantee of an issue whose entry is `abandoned` or `unknown`; issue 7 has no entry, so nothing changes (`reset_entry`, `cli.py:422-425`). The success message for a real forfeit is `issue <N> may now be launched a second time` (`cli.py:513-514`); that path needs an entry in the store, which only a real cycle creates: `UNVERIFIED (not run: needs a real launch)`.
- `reset --rate-limit` clears only `next_permitted_at`; with none set it still succeeds (`cli.py:419-421`).
- Each outcome that reaches the store writes one audit line, never a `cycle` line: `audit.jsonl` appeared in the state folder (`_write_reset`, `cli.py:432-456`). `tail -n 2 /var/tmp/e03/state/audit.jsonl` shows a `warning` line with `"reason": "reset_refused", "issue": 7` and one with `"reason": "operator_reset"`.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 8 - `once`: the `enabled` key, the kill switch and the lock `[LOCAL-WRITE]`

**Do:**

```bash
source /var/tmp/e03/e3.sh
iw once; echo "exit=$?"
touch /var/tmp/e03/state/DISABLED
iw once --dry-run; echo "exit=$?"
iw status | sed -n '3p'
rm /var/tmp/e03/state/DISABLED
flock -n /var/tmp/e03/state/lock sleep 15 &
sleep 1
iw once --dry-run; echo "exit=$?"
wait
tail -n 3 /var/tmp/e03/state/audit.jsonl | cut -c1-260
```

**Expected result:** (`once_command`, `cli.py:126-157`; `_Cycle.run`, `cycle.py:1147-1170`; `_steps`, `cycle.py:1208-1210`; `docs/designs/issue-watcher-setup.md`, sections 9 and 10.1)

```text
cycle: not_enabled
exit: 0
exit=0
cycle: disabled
exit: 0
exit=0
disabled since: <UTC time you touched the file>
cycle: lock_held
exit: 75
exit=75
```

- `enabled` is `false`, so a plain `once` ends `not_enabled` with exit 0 before any lock or GitHub call (`cycle.py:1150-1151`). (`once --dry-run` ignores `enabled`, which is why the kill-switch case uses it.)
- With the `DISABLED` file present, a cycle ends `disabled`, exit 0, "right after it takes the lock, before any call to GitHub", and `status` shows its time as `disabled since` (`docs/designs/issue-watcher-setup.md` section 9). The audit lines show `"gh_calls": 0`.
- While another process holds the lock (here `flock` on the state folder's `lock` file for 15 seconds), a cycle ends `lock_held` with exit 75 (`cycle.py:1166-1167`; exit table `cycle.py:869-884`).
- The last three audit lines are `cycle` lines: `not_enabled` (`"dry_run": false`), `disabled` (`"dry_run": true`) and `lock_held` (`"dry_run": true`), each with `"exit"` and `"gh_calls": 0`.
- Not run: a cycle that gets past these gates reads GitHub (login, origin check, approvers, discovery) and may call Orca: `UNVERIFIED (not run: needs GitHub access and Orca)`. Exit codes 3, 4, 5, 6 and 7 of a real cycle come from `audit.REASON_TABLE` (`audit.py:28-115`) and the runbook table (`docs/designs/issue-watcher-setup.md` section 10.1); they were not provoked here.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 9 - `run-all --dry-run` without Orca, and its refusals `[LOCAL-WRITE]`

**Do:**

```bash
source /var/tmp/e03/e3.sh
mkdir -p /var/tmp/e03/cfg /var/tmp/e03/rstate
HOME=/var/tmp/e03/home "$SC" issue-watch run-all --dry-run --orca /nonexistent/orca --superclaude "$SC" --config-dir /var/tmp/e03/cfg --state-dir /var/tmp/e03/rstate; echo "exit=$?"
HOME=/var/tmp/e03/home "$SC" issue-watch run-all --dry-run --orca orca --superclaude "$SC" --config-dir /var/tmp/e03/cfg --state-dir /var/tmp/e03/rstate 2>&1 | grep -v '^{'; echo "exit=${PIPESTATUS[0]}"
echo '{"bogus": 1}' > /var/tmp/e03/cfg/issue-watch-defaults.json
HOME=/var/tmp/e03/home "$SC" issue-watch run-all --dry-run --orca /nonexistent/orca --superclaude "$SC" --config-dir /var/tmp/e03/cfg --state-dir /var/tmp/e03/rstate 2>&1 | grep -v '^{'; echo "exit=${PIPESTATUS[0]}"
rm /var/tmp/e03/cfg/issue-watch-defaults.json
```

**Expected result:** (`run_all_command`, `cli.py:583-669`; `_report`, `cli.py:552-580`; `list_repos`, `repos.py:106-124`)

```text
sweep: error list_failed (dry run)
exit=1
issue-watch: config_invalid: orca was not found; pass --orca <absolute path>
exit=2
issue-watch: config_invalid: issue-watch-defaults.json: it holds an unknown key
exit=2
```

- An Orca that cannot run is an error result, never a clean one: an empty list would look like "nothing to watch" (`repos.py:13-15`; `dispatch.py:376-379`). This shows the dependency on Orca.
- `--orca` and `--superclaude` must be absolute paths, because cron has no `PATH` (`cli.py:637-647`).
- The central defaults file `issue-watch-defaults.json` in `--config-dir` accepts only the keys `approver_logins`, `trigger_label`, `approval_field`, `approval_option`, `allowed_owners` and `projects`; any other key is refused (`defaults.py:38-47,146-148`).
- Defaults when you give no option: `--config-dir ~/.config/superclaude`, `--state-dir ~/.local/state/superclaude`, `--worktrees-dir /home/coder/workspaces/worktrees` (`generate.py:42-44`). The last one is specific to the Coder template.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 10 - `run-all --dry-run` over a fake Orca: what it says about each repository `[LOCAL-WRITE]`

**Do:** the fake `orca` prints a repository list from a file; the repositories are empty local git folders with different `origin` URLs. A dry run only reads the origin (a local git command):

```bash
source /var/tmp/e03/e3.sh
mkdir -p /var/tmp/e03/repos
for spec in "no-origin:" "foreign:https://github.com/someoneelse/Foreign.git" "gitlab:https://gitlab.com/IronbellyOrg/G.git" "fresh:https://github.com/IronbellyOrg/Fresh.git"; do
  n=${spec%%:*}; u=${spec#*:}
  git init -q /var/tmp/e03/repos/$n
  [ -n "$u" ] && git -C /var/tmp/e03/repos/$n remote add origin "$u"
done
printf '%s\n' \
  'r1  TmpRepo  /tmp/e03-nowhere' \
  'r2  NoOrigin  /var/tmp/e03/repos/no-origin' \
  'r3  Foreign  /var/tmp/e03/repos/foreign' \
  'r4  Gitlab  /var/tmp/e03/repos/gitlab' \
  'r5  Fresh  /var/tmp/e03/repos/fresh' > /var/tmp/e03/orca-list.txt
cat > /var/tmp/e03/bin/orca <<'EOF'
#!/bin/sh
if [ "$1 $2" = "repo list" ]; then cat /var/tmp/e03/orca-list.txt; exit 0; fi
echo "fake orca: not supported: $*" >&2
exit 64
EOF
chmod 755 /var/tmp/e03/bin/orca
ra --dry-run; echo "exit=$?"
find /var/tmp/e03/cfg /var/tmp/e03/rstate
: > /var/tmp/e03/orca-list.txt
ra --dry-run; echo "exit=$?"
mkdir -p /var/tmp/e03/rstate/issue-watch
flock -n /var/tmp/e03/rstate/issue-watch/run-all.lock sleep 10 &
sleep 1
ra; echo "exit=$?"
ra --dry-run; echo "dry exit=$?"
wait
```

**Expected result:** (`run_sweep`, `dispatch.py:350-508`; `list_repos`, `repos.py:106-144`; `_report`, `cli.py:552-580`; `loop_lock`, `dispatch.py:154-173`)

```text
Fresh: would_generate
TmpRepo: skipped path_in_tmp
NoOrigin: skipped origin_unreadable
Foreign: skipped foreign_owner
Gitlab: skipped origin_not_github
sweep: clean (dry run)
exit=0
/var/tmp/e03/cfg
/var/tmp/e03/rstate
sweep: clean (dry run)
exit=0
issue-watch: run-all: another sweep holds the loop lock
exit=75
sweep: clean (dry run)
dry exit=0
```

- The lines of one sweep are, in this order: `<repo>: ran ...` (children), `<repo>: would_generate`, `<repo>: would_run`, `<repo>: skipped <reason>`, `<repo>: generated`, then one overall line (`cli.py:552-580`). Here only `would_generate` and `skipped` lines occur.
- `Fresh` has an allowed owner (`IronbellyOrg`, the built-in `allowed_owners`, `defaults.py:36`) and no configuration file yet, so a real sweep would generate one; the dry run only says so (`dispatch.py:417-422`). The other four are skipped for a closed reason each: a path under `/tmp`, an origin git cannot read, an origin owner that is not allowed, and an origin that is not on `github.com` (`repos.py:132-141`).
- The dry run created no `issue-watch.d` configuration folder, no rotation file and no lock: `find` shows only the two folders you made (`dispatch.py:462-464,492-493`).
- An empty but successful list is a clean sweep (`dispatch.py:389-393`).
- A real sweep (no `--dry-run`) takes an exclusive lock first and never waits: while another process holds it the sweep prints `issue-watch: run-all: another sweep holds the loop lock` and exits 75. A dry run takes no lock, so it still runs (`cli.py:657-665`; `dispatch.py:154-173`).
- Not run: a repository that already has a configuration is checked against GitHub (trigger label, `Approved` field, Project) before a child starts, and a child is `superclaude issue-watch once --config <file>`. These give `would_run` or a skip reason such as `label_missing`, `no_project` or `project_mismatch` (`dispatch.py:276-313,462-464`): `UNVERIFIED (not run: needs GitHub access)`.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

### Tier C - against GitHub and Orca (optional, owner only)

#### Step 11 - Roster check and a real dry-run cycle `[EXTERNAL]`

`UNVERIFIED (not run: needs GitHub access and Orca)`. Do this only on a host that already has the watcher set up, against a configuration you own (`docs/designs/issue-watcher-setup.md`, sections 0.1 and 1).

**Do:**

```bash
superclaude issue-watch check-config --roles
superclaude issue-watch once --dry-run
superclaude issue-watch run-all --dry-run
```

**Expected result, derived from code and the runbook:**

- `check-config --roles` prints the Step 3 lines and then reads the repository roster once. On success it adds `approver_roles_read: readable (<n> holders)`, `approvers_file_ids_without_role: <n>`, `approver_gains_authority_count: <n>` and `approver_loses_authority_count: <n>` with one line per account id; a roster the token cannot read gives `approver_roles_read: token cannot list` or `unreadable (<kind>)` (`_roster_read_lines`, `cycle.py:722-781`). With an `approvers_source` configuration it also prints `approvers_source: <repo>@<branch>:<path>`, `approvers_commit: <40 hex>` and `approvers_origin: fresh` or `stale (<n>s)` (`cli.py:359-367`).
- `once --dry-run` reads and decides but writes no store and never calls Orca (`once --help`). It prints `cycle: <reason>`, `exit: <code>`, and for a dry run `probe:` and `would_launch:` lines when they apply (`cli.py:145-157`). An unapproved queue ends `cycle: cycle_complete`, `exit: 0`. The exit codes and what to do for each are in the runbook (`docs/designs/issue-watcher-setup.md` section 10.1).
- `run-all --dry-run` lists every Orca repository with `would_run`, `would_generate` or `skipped <reason>`, and takes no lock.
- Do not run `once` or `run-all` without `--dry-run` as part of this guide: a real cycle may start an Orca session for a real issue.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ N/A - notes: `______`

---

## Negative / gate check (recommended)

Verify the watcher does **not** act without the operator's explicit setup. A row that behaves otherwise is a finding.

| Try this (without privilege) | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `[LOCAL-WRITE]` `iw once` with `"enabled": false` (Step 8) | `cycle: not_enabled`, `exit: 0`, no lock, no GitHub call | `cycle.py:1150-1151` | ☐ |
| `[LOCAL-WRITE]` An approvers file writable by group or others (Step 4, `writable`) | `approvers_invalid: the approvers file is group- or other-writable`, exit 2 | `cycle.py:433-436` | ☐ |
| `[LOCAL-WRITE]` An approvers file that is a symlink (Step 4, `link`) | `approvers_invalid: the approvers file is not a regular file`, exit 2 | `cycle.py:408-409` | ☐ |
| `[LOCAL-WRITE]` `reset 7` without `--forfeit-guarantee`, and `reset 7 --rate-limit` (Step 7) | Refused, exit 2, nothing changed | `cli.py:486-490` | ☐ |
| `[LOCAL-WRITE]` `reset 7 --forfeit-guarantee` for an issue with no entry (Step 7) | `reset refused: issue 7 has no abandoned or unknown entry; nothing changed`, exit 2 | `cli.py:422-425,517-522` | ☐ |
| `[LOCAL-WRITE]` Run `init-state` a second time (Step 5) | `a store already exists; nothing changed`, exit 6: the existing store (and so the launch record) is never overwritten | `cli.py:385-387` | ☐ |
| `[LOCAL-WRITE]` The `DISABLED` file (Step 8) | `cycle: disabled`, exit 0, no GitHub call; `status` shows `disabled since` | `cycle.py:1208-1210`; runbook section 9 | ☐ |
| `[LOCAL-WRITE]` A second process while the lock is held (Step 8) | `cycle: lock_held`, exit 75 | `cycle.py:1166-1167` | ☐ |
| `[LOCAL-WRITE]` `run-all` with a relative or missing `--orca` (Step 9) | `config_invalid: orca was not found; pass --orca <absolute path>`, exit 2; an Orca that fails gives `sweep: error list_failed`, exit 1 | `cli.py:637-647`; `repos.py:123-124` | ☐ |
| `[EXTERNAL]` Who may approve an issue on GitHub | Only a person on the approvers list or holding maintain or admin may set the `Approved` field: `UNVERIFIED (not run: needs GitHub access)` | `cycle.py:654-678`; runbook section 3.1 | ☐ |

## Cleanup

Nothing in your real `~/.config/superclaude`, `~/.local/state/superclaude` or crontab was changed. Remove the fixture folder this guide created:

```bash
cd /tmp && D=/var/tmp/e03 && case "$D" in /var/tmp/e03) rm -rf -- "${D:?}" ;; esac
[ ! -e /var/tmp/e03 ] && echo "clean"
```

The command removes the throwaway `HOME`, the configuration and state, the approvers files, the fake `orca` and the fixture repositories. Step 2 created nothing.

## Overall result

☐ **PASS** - admin capability works and is correctly gated for `v6.4.0`
☐ **FAIL** - see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** `v6.4.0 (tag f06c16c61)`
