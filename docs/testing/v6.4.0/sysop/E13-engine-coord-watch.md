# Sysop E2E Test Guide: `superclaude engine` and its three modules (`v6.4.0`)

Anchor: v6.4.0 (tag `f06c16c61`)

- **Capability:** `superclaude engine` is the periodic engine of the sweep. `engine tick` runs every module that is due for one checkout, once, and records each module's outcome in a state file. `engine status` reads those records and says whether each module is healthy, and writes nothing. Three modules are registered: `sweep` (scans Orca Runs, worktrees and sessions), `asks` (relays open worker questions; started by an Orca automation, never by `tick`) and `coord_watch` (new in 6.4.0: after each sweep it sends one `[SWEEP-CHANGE]` message to the coordinator Run when something changed).
- **Audience:** system operator / administrator (the person who runs the host where Orca and the coordinator live).
- **Supersedes:** nothing. This is a new guide (no `engine` guide in `docs/testing/master-51f0c9a1/`). The release catalogue row `cli: engine` (`docs/testing/release/G08-coordination.md:73-94`) runs `--help` of both leaves and `engine status` only; this guide adds the refusals, the state records, the health rule and the module facts, and does not repeat that row.
- **Gate:** there is no role check. The mechanisms are (1) `tick` needs a running Orca to do real work, because the `sweep` module reads Orca (a host with no Orca still runs `tick`: the module records `failed`, step 6); (2) `tick` refuses a root that holds `/`, because the worker runs in `/` (`src/superclaude/cli/engine/worker.py:517-526`, `WORKER_CWD = "/"` at `:63`; the same check also refuses a worker folder that is not owned by the user or root, or is group- or other-writable); (3) `coord_watch` sends only to the Run whose objective starts `COORD-<RepoName>`, with the fixed sender name `coord-watch` (`src/superclaude/cli/coord_watch/policy.py:29-57`, `target.py:66-85`). Nothing starts `engine tick` by itself at this tag: no crontab line and no coordinator call (`src/superclaude/cli/engine/cli.py:3-5`).
- **Source of truth:** `src/superclaude/cli/engine/{cli,registry,worker,state,schedule,contract}.py`; `src/superclaude/cli/coord_watch/{module,policy,target,state,send,pending,observation}.py`; `src/superclaude/cli/sweep/module.py:382-389`; `src/superclaude/cli/asks/module.py:98-110`; real `--help` and command output at the tag.
- **Est. time:** 20 minutes (steps 1 to 9 about 10 minutes).

## Which steps need what

Steps 1 to 9 are plain-host: no Orca, no GitHub, no Claude session, no paid model. They run in a throwaway HOME with a `PATH` that holds only `git`, so the real Orca on this host is never reached (the host that wrote this guide has a real `orca-ide` in `/usr/bin`; a `PATH` that included `/usr/bin` would have let `tick` call it). Step 6 runs `engine tick` against a throwaway git folder and proves the controller, the lock, the retry rule and the state record. It does not prove the sweep or `coord_watch` work: with no Orca the sweep fails and `coord_watch` never runs. Steps 10 and 11 need a live Orca and are marked `UNVERIFIED (not run: needs Orca)`.

## Preconditions

- `superclaude --version` prints `SuperClaude, version 6.4.0`.
- `git`, `jq`, `flock` (util-linux), `sha256sum`.
- **Privilege/gate satisfied:** none for steps 1 to 9. Steps 10 and 11 need an Orca that answers on the host and, for `coord_watch`, an Orca Run whose objective starts `COORD-<RepoName>` (the repository name of the checkout's `origin`).
- **Safety.** Every command uses `env -i HOME="$T/home" PATH="$T/bin"` with a folder this guide makes under `/tmp`. Never `export HOME`. Never point `--root` at a real checkout in steps 1 to 9. The only deletion is a guarded `rm -rf` of that folder at the end.

## What you're verifying

- `engine status` lists the three modules with their trigger and cadence, reads the state records, applies the 600-second health rule and writes nothing.
- `engine tick` refuses bad input and a root holding `/`, takes a lock that stops a second tick, runs a due module, retries a failed module once, and writes mode-0600 state files under `$XDG_STATE_HOME` (default `~/.local/state`) only.
- `coord_watch` only runs in a tick where the sweep ran and ended `success` or `degraded`.

---

## Steps

### Step 1: set up and read the help

**Do:**

```bash
T=$(mktemp -d /tmp/e13.XXXXXX) && echo "T=$T"
case "$T" in /tmp/e13.*) ;; *) echo "T not under /tmp"; false ;; esac
mkdir -p "$T/home" "$T/bin"
ln -s "$(command -v git)" "$T/bin/git"
git init -q "$T/root"
SC=$(command -v superclaude)
ec() { env -i HOME="$T/home" PATH="$T/bin" "$SC" engine "$@"; }
ec --help; echo "exit=$?"
```

**Expected result:** (real run at the tag; `cli.py:29-31,38,111`)

```text
Usage: superclaude engine [OPTIONS] COMMAND [ARGS]...

  Run the periodic modules of the sweep engine and show their state.

Options:
  --help  Show this message and exit.

Commands:
  status  Show each module's trigger, cadence, record and health (writes...
  tick    Run every due module once (exit 0 also when a module's own...
exit=0
```

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 2: `engine status` on an empty checkout

**Do:**

```bash
ec status --root "$T/root"; echo "exit=$?"
ls -A "$T/root"
find "$T/home" -type f | wc -l
```

**Expected result:** (real run; the lines come from `cli.py:125-137`, the modules and cadences from `registry.py:13-17` and the three `SPEC` blocks: `sweep/module.py:382-389`, `asks/module.py:98-110`, `coord_watch/module.py:145-158`)

```text
sweep: trigger=engine-tick cadence_s=300 UNHEALTHY (no state file)
asks: trigger=orca-automation cadence_s=300
coord_watch: trigger=engine-tick cadence_s=300 UNHEALTHY (no state file)
exit=0
```

then `.git` (the only entry in the root: status writes nothing there) and `0` (no file under the home either). Exactly three lines, in the order sweep, asks, coord_watch. The `asks` line has no health text because its trigger is `orca-automation`, so the engine keeps no record for it (`cli.py:97`). The catalogue row `G08-coordination.md:90` expects the same three modules after this pull request's edit of that row (at the tag `git show v6.4.0:docs/testing/release/G08-coordination.md` the row said two, `sweep, asks`: its earlier count was wrong at the baseline and this pull request corrected it). Without `--root` the command reads the current folder (`cli.py:121`): `(cd "$T/root" && ec status)` prints the same three lines.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 3: `engine status --json`

**Do:**

```bash
ec status --root "$T/root" --json | jq -c '{schema_version, root, checked_at, n: (.modules|length)}'
ec status --root "$T/root" --json | jq -c '.modules[] | {name, trigger, cadence_s, health, state, state_problem}'
```

**Expected result:** (real run; `cli.py:86-108`) One JSON object with `schema_version` 1, `root` equal to `$T/root`, a `checked_at` time of the form `YYYY-MM-DDTHH:MM:SSZ`, and `n` 3. The second command prints three objects. `sweep` and `coord_watch` carry `"health":{"healthy":false,"problem":"no state file"}`, `"state":null` and `"state_problem":"no state file"`. The `asks` object prints `health`, `state` and `state_problem` as `null` (it has no such keys in the JSON itself: `jq` shows a missing key as `null`; `cli.py:97-101`). `cadence_s` prints `300.0`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 4: refusals of `engine status` and `engine tick`

**Do:**

```bash
ec tick --root "$T/root" --module nonsuch; echo "exit=$?"
ec tick --root "$T/root" --module asks; echo "exit=$?"
ec tick --root /nonexistent; echo "exit=$?"
ec tick --module sweep; echo "exit=$?"
ec status --root /nonexistent; echo "exit=$?"
ec tick --root /; echo "exit=$?"
find "$T/home" -type f | wc -l
```

**Expected result:** (real run; `cli.py:39-61`; `worker.py:517-520`)

| command | message (last line) | exit |
|---|---|---|
| `tick --module nonsuch` | `Error: 'nonsuch' is not a registered engine-tick module` (after the two usage lines) | 2 |
| `tick --module asks` | `Error: 'asks' is not a registered engine-tick module` (asks is registered but its trigger is `orca-automation`, so `--module` refuses it) | 2 |
| `tick --root /nonexistent` | `Error: Invalid value for '--root': Directory '/nonexistent' does not exist.` | 2 |
| `tick --module sweep` | `Error: Missing option '--root'.` | 2 |
| `status --root /nonexistent` | `Error: Invalid value for '--root': Directory '/nonexistent' does not exist.` | 2 |
| `tick --root /` | `[engine tick] UntrustedCwd: root_holds_cwd` (one line on standard error, no usage text) | 1 |

The last command prints `0`: no refusal wrote a state file, because the root check runs before the lock is taken (`worker.py:550-554`). The exit 1 of `tick --root /` is the one case where the controller itself fails (`cli.py:58`); a module that fails inside a tick still gives exit 0 (step 6). The other two refusal tokens of the same check, `cwd_not_owned` and `cwd_group_or_other_writable` (`worker.py:521-525`), test the owner and mode of `/`, which a hand test cannot change: UNVERIFIED (not run: would need a host whose `/` is not owned by root or the user, or is group-writable).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 5: how the state file is read (health rule)

This step writes state records by hand into the throwaway home, to show how `status` reads them. A real record is only ever written by `tick`.

**Do:**

```bash
git init -q "$T/root2"
K2=$(printf '%s' "$T/root2" | sha256sum | cut -c1-64)
D="$T/home/.local/state/superclaude/engine/$K2"; mkdir -p "$D/sweep" "$D/coord_watch"
echo 'not json' > "$D/sweep/state.json"
echo '[]'       > "$D/coord_watch/state.json"
ec status --root "$T/root2"
echo '{"schema_version":2}' > "$D/sweep/state.json"
ec status --root "$T/root2" | head -1
NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ); OLD=$(date -u -d '-20 minutes' +%Y-%m-%dT%H:%M:%SZ)
mk() { printf '{"schema_version":1,"module_id":"%s","root_key":"%s","attempt_id":"a1","started_at":"%s","cycle_started_at":"%s","status":"success","finished_at":"%s","last_success_at":"%s","last_complete_scan_at":"%s","failure_count":0,"reason_code":null,"last_attempt_was_retry":false}\n' "$1" "$K2" "$2" "$2" "$2" "$2" "$2"; }
mk sweep "$NOW"        > "$D/sweep/state.json"
mk coord_watch "$OLD"  > "$D/coord_watch/state.json"
ec status --root "$T/root2"; echo "exit=$?"
```

**Expected result:** (real run; `state.py:124-126` for the folder name (the SHA-256 of the resolved root), `state.py:154-201` for the checks, `cli.py:72-83` for health)

- First `status`: `sweep: ... UNHEALTHY (state file unreadable (JSONDecodeError))` and `coord_watch: ... UNHEALTHY (state file is not a JSON object)`; the `asks` line is unchanged.
- Second command (first line only): `sweep: ... UNHEALTHY (unknown schema_version)`.
- Third `status`, `exit=0`:

```text
sweep: trigger=engine-tick cadence_s=300 healthy status=success reason_code=None
asks: trigger=orca-automation cadence_s=300
coord_watch: trigger=engine-tick cadence_s=300 UNHEALTHY (last complete scan older than 600 s) status=success reason_code=None
```

A module is healthy only when its last complete scan is at most 600 seconds old (`cli.py:24-26,78`). A bad file reads as absent and is never repaired by `status`. `reason_code=None` is printed as the word `None` for a success (the text path formats the Python value; the JSON path prints `null`): a cosmetic point, recorded as an observed result.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 6: `engine tick` on a throwaway root (no Orca), the retry rule, the lock

What this proves: the controller runs a worker, the worker runs the sweep module, the sweep fails because no Orca command is on `PATH`, and the engine records `failed` and retries once. It does not prove the sweep or `coord_watch` against Orca (steps 10 and 11).

**Do:**

```bash
ec tick --root "$T/root"; echo "exit=$?"
K=$(printf '%s' "$T/root" | sha256sum | cut -c1-64)
find "$T/home/.local/state/superclaude/engine/$K" -printf '%m %y %P\n' | sort
ec status --root "$T/root"
ec tick --root "$T/root"; echo "exit=$?"
ec tick --root "$T/root"; echo "exit=$?"
ec tick --root "$T/root" --module coord_watch; echo "exit=$?"
```

**Expected result:** (real run at the tag, about 1 second per tick; `worker.py:529-584`, `schedule.py:56-79`, `worker.py:324-365`)

- First tick: `exit=0` and one JSON line (keys sorted):
  `{"modules": [{"duration_s": 0.0, "name": "sweep", "reason_code": "exception", "status": "failed"}, {"duration_s": null, "name": "coord_watch", "reason_code": null, "status": null}], "root": "<T>/root", "schema_version": 1, "status": "ran"}`.
  `coord_watch` shows `status` `null`: it needs the sweep, and a need that did not end `success` or `degraded` leaves the module alone (`worker.py:226-227`). The reason token `exception` is the engine's bounded word for a module that raised; the record keeps no text, so the cause (no Orca on `PATH`) is inferred from the setup, not read from the record.
- The files under the root's own folder (mode, type, path), after `sort`: `600 f sweep/state.json`, `600 f tick.lock`, `700 d ` (the folder itself) and `700 d sweep`. There is no `coord_watch` folder. The folder name `<key>` is the SHA-256 of the root path (`state.py:124-126`); the folders above it (`.local/state/superclaude/engine`) are `700` too (real run). Files you made by hand in step 5 have the modes your umask gave them (`644`/`755`), which a real record never has.
- `status`: `sweep: ... UNHEALTHY (no complete scan yet) status=failed reason_code=exception`, `coord_watch: ... UNHEALTHY (no state file)`.
- Second tick, run at once: `status` `ran` again, with the same sweep result. A failed attempt that was not itself a retry is due again at the next tick (the `retry` clause, `schedule.py:77-78`). The sweep record now shows `failure_count` 2 and `last_attempt_was_retry` true (`jq . "$T"/home/.local/state/superclaude/engine/*/sweep/state.json`).
- Third tick: `{"modules": [], "root": "<T>/root", "schema_version": 1, "status": "nothing_due"}` and `exit=0`: the retry is used up, and the next attempt waits for the 300 s cadence (less 30 s of slack, `schedule.py:19,75`). The fourth command (`--module coord_watch`) prints the same `nothing_due`: `--module` keeps the module and the modules it needs, and a module with `needs` is due only in a tick where every need is due (`worker.py:343-360`).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 7: a second tick while one is running

**Do:**

```bash
flock -n "$T/home/.local/state/superclaude/engine/$K/tick.lock" -c "env -i HOME='$T/home' PATH='$T/bin' '$SC' engine tick --root '$T/root'; echo exit=\$?"
```

**Expected result:** (real run; `schedule.py:30-50`, `worker.py:585-586`) While another process holds the tick lock, the tick returns at once and reads nothing: `{"modules": [], "root": "<T>/root", "schema_version": 1, "status": "skipped_overlap"}` and `exit=0`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 8: the three modules and their limits (read from the registry)

**Do:**

```bash
ec status --root "$T/root" --json | jq -r '.modules[] | "\(.name) \(.trigger) \(.cadence_s)"'
```

**Expected result:** `sweep engine-tick 300.0`, `asks orca-automation 300.0`, `coord_watch engine-tick 300.0` (real run; the cadence is a float in the JSON). The module limits are not printed by any command; they come from the source (`SPEC` blocks), read by the tester if wanted: `sweep` timeout 100 s (`sweep/module.py:382-389`); `asks` timeout 120 s, not run by `tick` (`asks/module.py:95-110`); `coord_watch` timeout 60 s, `needs=("sweep",)`, and its own cadence is unused (it is due in the ticks where the sweep ran, `coord_watch/module.py:145-158`). The whole tick budget is 300 s (`registry.py:19-20`; 240 s at the tag, raised by issue 1264): `100 + 60 s` plus 30 s overhead is 190 s.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 9: what the asks entry point looks like (help only)

**Do:**

```bash
env -i HOME="$T/home" PATH="$T/bin" "$SC" asks relay --help | sed -n 1,12p
```

**Expected result:** (real run) `Usage: superclaude asks relay [OPTIONS]`, `Scan the sweep for open asks. --check is the precheck; --send relays them.` and the options `--check`, `--send`, `--ledger TEXT`, `--run TEXT` (default: the Run bound to this terminal, else the one Run whose objective starts `COORD-<repo>`; with none or several, nothing is sent). This is the entry the Orca automation uses for the `asks` module; `engine tick` never starts it. The behaviour of `asks` itself (ledger, `install-net`) belongs to guide E09 of this release (`docs/testing/v6.4.0/sysop/E09-sweep-asks-contract.md`; not the older `docs/testing/master-51f0c9a1/` guide, whose `asks relay` expectations are wrong at 6.4.0); not repeated here.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 10: a live tick

**Do:** on a host where Orca runs, with a checkout of the repository whose `origin` is a GitHub URL: `superclaude engine tick --root <checkout>`, then `superclaude engine status --root <checkout>`.

**Expected result:** UNVERIFIED (not run: needs a running Orca; the writer was told never to run `tick` against a real Orca). Per code: one JSON line with `schema_version` 1, `status` `ran`, `root`, and one row per due module; `exit=0` even when a module's own attempt failed (`cli.py:46-69`). Afterwards `status` shows `status=<s> reason_code=<c>` on each tick-module line, and `healthy` while the last complete scan is at most 600 s old (`cli.py:125-137`). A sweep that completes writes `last_success_at` and `last_complete_scan_at` (`state.py:250-267`). A tick takes at most 300 s (240 s at the tag, raised by issue 1264): at that age the controller ends the worker's process group, waits 5 s, kills what is left, and a record left at `running` becomes `interrupted` at the next tick (`worker.py:54-59,260-282`; `state.py:281-295`).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 11: `coord_watch` against a coordinator Run

**Do:** on the same host, with a Run whose objective starts `COORD-<RepoName>`; run `engine tick` twice, a change of a worker's state in between.

**Expected result:** UNVERIFIED (not run: needs Orca and a coordinator Run). Per code (`coord_watch/module.py:1-28`): with no such Run, two or more such Runs, an unreadable Run list, or less than 30 s left, the tick ends with the reason token `run_mismatch` (status `degraded`) before `watch.json` is read, and nothing is sent. With one Run, the first complete scan seeds `watch.json` (in `<state>/engine/<key>/coord_watch/`, mode 0600, `coord_watch/state.py:24`); a later change sends one message with `orchestration send --to run:<id> --type status ... --from coord-watch --json` whose subject starts `[SWEEP-CHANGE]` (`policy.py:31-57`, `pending.py:56`). Other reason tokens, in winning order: `state_invalid`, `send_refused`, `send_uncertain`, `not_seeded`, `input_unusable`, `watch_degraded`, `stuck_partial` (a row unread for 6 scans in a row). An unreadable or invalid `watch.json` is kept unchanged; the owner's recovery is to rename it to `watch.json.invalid-<UTC time>` (`coord_watch/state.py:1-10`; the runbook `docs/developer-guide/sweep-engine-runbook.md`).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

---

## Negative / gate check

| Try this (without the privilege) | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `engine tick --root /` | refused: `[engine tick] UntrustedCwd: root_holds_cwd`, exit 1, no state written (step 4) | `worker.py:519-520` | ☐ |
| `engine tick --module asks` | refused, exit 2 (not an engine-tick module) (step 4) | `cli.py:52-55` | ☐ |
| `engine tick` on a host with no Orca | exit 0, the sweep record is `failed` with `reason_code` `exception`, `coord_watch` is not run (step 6) | `worker.py:164-176,226-227` | ☐ |
| `engine status` | writes nothing, repairs nothing, takes no lock (steps 2 and 5) | `cli.py:5-6` | ☐ |
| a second tick during a running one | `skipped_overlap`, exit 0 (step 7) | `schedule.py:47-50` | ☐ |

## Cleanup

```bash
case "$T" in /tmp/e13.*) rm -rf -- "$T" ;; *) echo "skip $T" ;; esac
```

## Overall result

☐ **PASS**: `engine` refuses, records and reports as above for `v6.4.0` (steps 10 and 11 stay UNVERIFIED until run against Orca)
☐ **FAIL**: see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** `v6.4.0 (f06c16c61)`
