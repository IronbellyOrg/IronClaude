# Design spec: the change watcher for the coordinator sweep (issue 757)

Type: architecture. Format: spec. Input: `.dev/brainstorms/20261204-issue-757-sweep-outside-session/merged-requirements.md` (the merged requirements; called "the requirements" below, with its decisions D1 to D12, requirements FR-001 to FR-031, edits 1 to 9, live checks LC1 to LC11 and owner decisions OD-1 to OD-7). Date: 2026-12-04. Base: origin/integration 55fb2a574 (this worktree).

Grounding: index_state: fresh, checked_at 2026-12-04T06:34:50Z, worktree_root and projectPath `/home/coder/workspaces/worktrees/IronClaude/issue-757`. Codegraph tools used: `codegraph_status`, `codegraph_files`, `codegraph_search`, `codegraph_node` (symbol source and one file outline), `codegraph_callers`, `codegraph_impact`. Everything quoted below from code was read as source (through `codegraph_node` with `includeCode` or the Read tool) and is cited by file and symbol, not by line. No Orca command could be run (the launch-level guard blocks any command that names it); every Orca fact is taken from the requirements, which cite measurements of 2026-11-24, and stays marked as such.

Scope of this document: the design of the pieces the requirements call for, down to module boundaries, interfaces, state schema, algorithms and state machines, the hook points in existing code, the test layout and the work order. It writes no implementation code and changes no existing architecture: every existing file named below is edited only in the places listed in section 11, and only when the owner has given the go the requirements name. Every new name (package, module, function, verb, flag, file, field, outcome, exit code) is PROPOSED. Nothing live was run: no Orca action, no install, no crontab edit, no commit, no push. All live checks stay owner-gated.

Output path note: `/sc:design` was run without `--output`, so by its own text it would write no file. The design is written here, next to its source, so that the stage has an artifact; this is a deviation from the command text and is reported in the result file.

Revision 2026-12-04 (owner decisions A, B and C, given in chat to the coordinator). A: `latest.json` is backed up and overwritten in place, no longer replaced by rename (new section 10.5; requirements D11). B: OD-1 is answered with option (b), ask coverage moves into the sweep's own JSON (new section 10.6; requirements D12; the timestamped report pair is Phase A2). C: the modularity evaluation is `sweep-modularity-evaluation.md` in this folder, verdict YES (Sweep Engine sub-issue, owner to file). Sections changed: 1, 6.1 (V1), 10.5, 10.6, 11, 12.2, 13.1, 14, 15, 16. If the sub-issue is filed, sections 3.1 (module layout), 10.1 to 10.4 (hosting) and the packages WP5 and WP6 are re-scoped to the engine's module interface; 10.5 and 10.6 are not.

## 1. What this design settles, and what it leaves

Settled here (the "design stage must produce next" list of the requirements):

| Requirements list item | Where settled |
|---|---|
| 1 Module layout, verbs, flags, exit codes, how `asks relay --check` calls the step | sections 3, 4, 10 |
| 2 State schema with types, lock protocol, write sequence, `recover` flow | section 5 |
| 3 Row-to-source mapping, including transcript-only rows | section 6.3 (design finding F2: the mapping already exists as row `notes`; supersedes the source-name pin) |
| 4 Stable decision token, or the accepted limit | section 6.5 (accepted limit for waiting rows; `ask_id` stays for asks; design finding F1 adds a result signal) |
| 5 Pending-event and receiver state machines; run-notes format | sections 8, 9 |
| 6 Edits 1 to 9 checked against the current contract and design doc, re-derived pins | section 9.4, 11, 12.3 |
| 7 Test list mapped to FR-001 to FR-031 and T-A to T-Q | section 12 |
| 8 Runbook for LC1 to LC11 | section 13.3 |
| 9 Worst-case lapse time, stale alarm design if wanted | section 9.3, 13.4 |

Left open on purpose (they are the owner's, or need a live measurement): OD-2 to OD-7 (OD-1 was answered on 2026-12-04) and LC1 to LC11 of the requirements, plus the design-time questions in section 14.

## 2. Architecture

### 2.1 Components

```
 existing, unchanged in Phase A                          new (PROPOSED)
 ------------------------------------------              ----------------------------------------------
 Orca automation "ironclaude-ask-net"  (*/5)             superclaude coord-watch <verb>
   precheck: superclaude asks relay --check  ---hosts?-->   coord_watch.hosted.step(payload, now, deadline)
        |                                                      |
        v                                                      v
   asks.relay.check -> _scan -> run_sweep ---------------> coord_watch.core.tick(input, now)
        |                 |                                    |            |            |
        |                 v                                    v            v            v
        |        superclaude sweep run                  observation.py  changes.py   state.py + pending.py
        |        writes report + latest.json            (validate,      (candidate   (state file, lock,
        |        (3 writers, 12 Orca templates)          rows, read      machine,      atomic write, recover)
        |                                                predicate)      event build)        |
        v                                                                          notify.py  (the one Orca send)
   paid agent: asks relay --send (own sweep)                                              |
        |                                                                                 v
        +----------------------------- Orca Run inbox  <--  `orchestration send --type status --from <handle>`
                                                 |
                                                 v
                                   coordinator session: check --wait
                                   [ASK-RELAY] clause, then [SWEEP-CHANGE] clause (contract edits 3, 4)
```

Alternative host (chosen by the live gate, requirements D1): a crontab line runs `superclaude coord-watch tick` with its own state path, and the input is the validated `latest.json`.

### 2.2 Responsibilities

| Component | Does | Never does |
|---|---|---|
| `coord_watch.core` | One tick: lock, load, validate binding, take input, detect, persist pending, send, move baseline, stamp, return an outcome | Run a sweep, call Orca except through `notify`, write outside the state folder and its log |
| `observation` | Turn the sweep JSON (or the in-memory payload) into a validated row set with a read flag per row | Read files other than `latest.json`, call Orca |
| `changes` | Compare the observation with the delivered baseline: candidates, confirmation, change list, decision set | Know about transport |
| `pending` | One pending slot: create, retry, supersede, clear; event ids | Decide whether something changed |
| `state` | Typed load and validate, atomic write, lock, recovery, bounds | Interpret rows |
| `notify` | Build the one `orchestration send` argv, check it against its own one-template allowlist, run it through the shared Orca runner, parse the receipt | Call any other Orca verb, ever call `check` |
| `hosted` | The single entry the ask relay calls: time check, catch-all, outcome stamp | Change the relay's exit code |
| `commands` | The click group and the verbs, exit codes | Hold logic |
| Coordinator (contract text) | Records `received` then `handled`, re-reads the sweep report, owns the 15-minute ask reminder, runs `set-run` | Trust the sender, act on the message body alone |

### 2.3 Data flow of one tick

1. Take the lock without waiting (section 5.3). Busy: exit 6, write nothing.
2. Load state (section 5.4). Missing or invalid: stop with a state outcome (exit 5), unless the verb is `set-run` or `recover`.
3. Take the input: the in-memory payload (hosted) or the validated `latest.json` (section 6.1). Unusable: outcome `input_unusable` or `run_mismatch`, stamp, exit 3.
4. Build the observation and the read flags (section 6).
5. Compare with the delivered baseline and the candidate table (section 7). Build the change list.
6. If a pending event exists, retry it first; else if changes exist, create the pending slot. Write state (pending slot and baseline in one atomic write) before the first send (section 8).
7. Send. On `ok: true` move the baseline and `seq` in a second atomic write. On refusal keep everything and count the refusal.
8. Stamp outcome and `last_tick_at`, append to `recent_ticks`, write, release the lock, exit.

### 2.4 Sequence of one wake

```
tick N        state file          Orca inbox          coordinator
 | compare ->    |                    |                    |
 | write pending+baseline-unchanged -> |                    |
 | send (--from handle) ----------------> stored            |
 | write baseline+seq (ok:true) ->      |                    |
 |                                      |-- check --wait returns the batch
 |                                      |   record "received <id>" in run notes, then --ack
 |                                      |   re-read latest.json (fresh and scoped) else /sc:sweep
 |                                      |   act under the state table
 |                                      |   record "handled <id>"
```

A crash after the send and before the baseline write gives the same event again on the next tick (same id); a crash of the coordinator between `received` and `handled` is repaired by the start-up rule (section 9.2).

## 3. Module design

### 3.1 Layout

```
src/superclaude/cli/coord_watch/
  __init__.py        exports coord_watch_group (the pattern of cli/asks/__init__.py)
  commands.py        click group and verbs: tick, set-run, status, recover (section 4)
  core.py            tick(): the algorithm of section 2.3; returns TickResult
  hosted.py          step(payload, now, deadline) for asks.relay.check (section 10)
  observation.py     validate_input, rows_from_json, read_flag
  changes.py         candidates, confirmation, change list, decision set
  pending.py         the one pending slot and event ids
  state.py           schema, load, write, lock, recover, bounds
  notify.py          the one Orca send and its allowlist
  models.py          frozen dataclasses: Binding, Row, Observation, Change, Pending, TickResult
tests/coord_watch/
  __init__.py  test_state.py  test_observation.py  test_changes.py  test_pending.py
  test_notify.py  test_core.py  test_cli.py  test_hosted.py  test_boundaries.py  conftest.py
```

No detector interface and no `detectors/` folder: only the sweep change check is built in Phase A, and a second check is a later module (requirements D4 and section 3 "Rejected"). The seam is the `changes.py` function `detect(observation, baseline, candidates, now)`; Phase B adds a sibling function with the same return type and one call in `core.tick`.

### 3.2 Reused code (checked against the source)

| Symbol | File | Used for | Status |
|---|---|---|---|
| `locked(path, timeout=LOCK_TIMEOUT_SECONDS, lock_name=LOCK_NAME)` | `sweep/ledger.py` | The state lock (sidecar file `lock_name` next to `path`) | CODE-VERIFIED. It waits up to `timeout` seconds (default `LOCK_TIMEOUT_SECONDS`) and raises `LockTimeout`; it is not a skip lock. The tick calls it with `timeout=0` and `lock_name="coord-watch.lock"`; an immediate busy lock raises `LockTimeout` and means exit 6 (finding F3) |
| `LockTimeout`, `iso_utc`, `parse_time` | `sweep/ledger.py` | Errors and timestamps | CODE-VERIFIED (imported by `asks/store.py` and `asks/relay.py`) |
| `write_atomic(path, data: dict)` | `sweep/ledger.py` | Not used (finding F4): it syncs the file but not the folder, writes with `indent=1` and default permissions, and has about a dozen callers in `sweep/ledger.py`, `asks/store.py` and tests, so it is not changed | CODE-VERIFIED |
| `orca_runner` | `sweep/ledger.py` | The Orca runner `notify.send` calls, as `asks.relay.orca_send` does | CODE-VERIFIED (relay imports it; it returns `(code, out)`) |
| `RUN_ID_RE` | `sweep/probes.py` | Validate a Run id | CODE-VERIFIED |
| `NOTE_*` constants | `sweep/classify.py` | Per-row read flag (section 6.3) | CODE-VERIFIED (module level constants) |
| `SHOW_CAP_REASON`, `TIME_BUDGET_REASON` | `sweep/models.py` | Recognise a cut `worker-show` source | CODE-VERIFIED |
| `SWEEP_FILE_MAX_BYTES`, `LATEST_NAME` | `observe/sweepfile.py` | The 2 MiB cap and the file name | CODE-VERIFIED |
| `single_run(payload)` | `asks/relay.py` | One-Run test of a payload when hosted | CODE-VERIFIED |
| `store_path` pattern (`SUPERCLAUDE_ASK_LEDGER`, `XDG_STATE_HOME`) | `asks/store.py` | Model for the state path rule | CODE-VERIFIED |

Dependency rule: `coord_watch` imports from `sweep` and `observe.sweepfile` (read-only helpers) and never from `asks`; `asks.relay` imports `coord_watch.hosted` only. This keeps the import graph acyclic (`asks.store` already imports from `sweep.ledger`).

### 3.3 Registration

`src/superclaude/cli/main.py` registers command groups with a deferred import and `main.add_command(<group>, name="<name>")`, for example `from superclaude.cli.asks import asks_group` followed by `main.add_command(asks_group, name="asks")` (CODE-VERIFIED). The new group is registered the same way, name `coord-watch`, directly after the `asks` pair. A test mirrors `test_the_asks_group_is_registered_and_install_net_dry_run_prints_the_command` in `tests/asks/test_asks.py` and the registration test in `tests/sweep/test_cli_registration.py`.

## 4. CLI contract

### 4.1 Verbs

| Verb | Purpose | Flags (all PROPOSED) |
|---|---|---|
| `coord-watch set-run` | Create or refresh the binding. First call creates the state file and the binding; later calls are idempotent (same root and Run keep epoch, baseline, pending and receiver progress and only update the sender handle; a different Run needs `--migrate`). Replaces the requirements' separate `bind` verb: one verb, so a coordinator has one command to remember (finding F6) | `--run <id>` (default: the Run id from `superclaude sweep ledger` state when exactly one project Run is known), `--root <path>` (default: checkout root as `sweep run` finds it), `--state <file>`, `--migrate` |
| `coord-watch tick` | One tick (section 2.3) | `--state <file>`, `--run <id>`, `--root <path>`, `--input <latest.json path>` (cron host only), `--max-seconds <n>` (default 100) |
| `coord-watch status` | Read the state without a lock and print one JSON object; no Orca call; no write | `--state <file>`, `--json` (always JSON; the flag is accepted for symmetry) |
| `coord-watch recover` | Explicit recovery of invalid or lost state (section 5.5) | `--state <file>`, `--yes` |

The sender handle is read from the environment variable `ORCA_TERMINAL_HANDLE` in the coordinator's terminal (measured present in a coordinator terminal, requirements section 6 and the risk results of 2026-11-24); `set-run` refuses with exit 2 when it is unset and no `--handle` is given (PROPOSED flag).

### 4.2 Exit codes (tick)

| Code | Outcome name | Meaning |
|---|---|---|
| 0 | `quiet` or `sent` | Nothing changed, or a wake was accepted by Orca |
| 2 | `usage` | Bad arguments or binding (also `set-run` without a handle) |
| 3 | `input_unusable`, `run_mismatch`, `unreadable` | Input could not be used; no wake, no baseline move |
| 4 | `send_refused`, `send_uncertain` | Orca refused or did not answer; pending kept |
| 5 | `state_error` | State missing, invalid or oversize; nothing changed |
| 6 | `overlap` | Another tick holds the lock; nothing written |
| 7 | `skipped_time` | Hosted step skipped for lack of time |

Failures win over successes, in the order 5, 2, 4, 3 (a tick that sent a wake and also found a refused retry returns 4). `status` returns 0 healthy, 3 degraded (`stuck_partial`, `input_unusable` over the limit), 5 state error, 8 stale (past the health limit). Under the hosted path none of these codes is the process exit code: the relay keeps its asks-only code (section 10).

### 4.3 Output

A quiet tick prints nothing on stdout or stderr. Any other tick prints one JSON object to stdout with `outcome`, `event_id` (or null), `coverage`, `reason` and `state_path`; errors add one sanitised line to stderr. `status` always prints one JSON object (fields in section 5.2 plus `state_path`, `health`, `lapsed`, `input_age_s`). Under cron the stdout and stderr go to a log file under the state folder (section 10.3), never to mail.

## 5. State

### 5.1 Location

The state file is `<state folder>/coord-watch.json` with the sidecar lock `<state folder>/coord-watch.lock`. State folder rule, copied from `asks/store.store_path`: the `--state` value, else the environment variable `SUPERCLAUDE_COORD_WATCH_STATE`, else `$XDG_STATE_HOME/superclaude/`, else `~/.local/state/superclaude/`. The cron line sets `--state` explicitly, and `set-run` records the absolute path it used; `status` prints the path it read (requirements D2).

### 5.2 Schema (version 1; all names PROPOSED)

| Field | Type | Rule |
|---|---|---|
| `version` | int | exactly 1; any other value is invalid state |
| `binding` | object | `run` (string, matches `RUN_ID_RE`), `root` (absolute path string), `handle` (string), `epoch` (string, 16 random hex characters), `set_at` (UTC string) |
| `profile` | int | fingerprint profile version; a bump re-baselines silently (FR-025) |
| `seq` | int >= 0 | raised only after an accepted send |
| `delivered` | object | `observed_at` (string or null), `rows` (map `row_id` to row record, section 6.2), `decisions` (sorted list of strings), `fingerprint` (16 hex) |
| `candidates` | map | `row_id` to candidate record (section 7.2) |
| `pending` | object or null | the one pending slot (section 8.1) |
| `obligations` | list | retained unconfirmed positive changes carried across a replacement (section 8.3), at most 50 |
| `unread_ticks` | map | `row_id` to count of ticks that did not read the row, at most 500 entries |
| `last_input_observed_at` | string or null | the observation consumed last, for the distinct-observation rule |
| `last_tick_at`, `last_complete_tick_at` | string or null | UTC |
| `last_outcome` | string | one of the outcome names of section 4.2 plus `seeded`, `error` |
| `consecutive_unreadable`, `send_refusals` | int | counters, reset by a complete tick and an accepted send |
| `degraded` | bool | true after `watch_degraded` was sent and before `watch_recovered` |
| `recent_ticks` | list | at most 100 records `{at, outcome, duration_ms, event_id}` |

Bounds (requirements section 5): file at most 8 MiB, `recent_ticks` 100, `obligations` 50, `unread_ticks` 500, `delivered.rows` at most 5,000 rows. A reached bound sets `degraded` with reason `bound` and sends one `watch_degraded` wake; it never deletes obligations silently.

### 5.3 Lock protocol

One lock covers the whole tick, including collection of input and the send: `with locked(state_path, timeout=0, lock_name="coord-watch.lock")`. The ask store lock (`asks.lock`) and the run ledger lock are different sidecar files and are never taken inside this lock (they are not taken at all by `coord_watch`). When hosted, the relay has already finished its own ledger work before it calls the step, so no lock is held across the call. `status` takes no lock: the atomic replace guarantees it reads a whole old or new file.

### 5.4 Write sequence

`state.write(path, obj)` (a local function, finding F4):

1. Serialise with sorted keys, compact separators, UTF-8; refuse above 8 MiB.
2. Create the temporary file in the same folder with `os.open(..., O_WRONLY | O_CREAT | O_EXCL, 0o600)`.
3. Write, `flush`, `fsync` the file.
4. `os.replace(tmp, path)`.
5. Open the folder and `fsync` it.
6. On any failure remove the temporary file and re-raise.

Never replace the lock file. Two writes per tick that sends: (a) pending slot written with the baseline unchanged, before the first send; (b) baseline and `seq` moved after `ok: true`. Both happen under the same lock, so the pending slot never names a baseline the file does not hold (requirements D8).

### 5.5 Load, validate, recover

Load rejects: not JSON, duplicate keys (use an object-pairs hook), wrong types, `version != 1`, `binding.run` failing `RUN_ID_RE`, binding root different from the run's recorded root, size above the bound. Outcomes:

| Situation | `tick` | `status` | Fix |
|---|---|---|---|
| File missing | exit 5, `state_missing` | says "run set-run" | `set-run` |
| File invalid | exit 5, `state_invalid`; the bytes are untouched | says "run recover" | `recover --yes` |
| `recover` | n/a | n/a | copies the file to `coord-watch.json.bad-<UTC time>`, writes a fresh state with a new `epoch`, the old binding, an empty baseline and `seeded: false`; the next complete tick sends one `bootstrap` event holding the full current state, capped at 20 lines plus "and N more" |
| `set-run` first call | creates state with an empty baseline | | the first complete tick seeds the baseline silently, except every outstanding decision, which goes out once as `bootstrap` (FR-024) |

Because the watcher never sweeps, `set-run` does not seed from a sweep. It tries `latest.json` once under the section 6.1 rules; if usable it seeds the baseline right away, otherwise seeding waits for the first complete tick.

## 6. Observation model

### 6.1 Input and validation

Hosted: the payload dict `check()` holds. Cron: `latest.json` at `<binding.root>/.dev/sweeps/latest.json` (the file name `LATEST_NAME`). Validation, in this order; the first failure decides the outcome:

| # | Rule | Outcome |
|---|---|---|
| V1 | File read by the shared-lock protocol of section 10.5 (one function in `observe/sweepfile.py`, PROPOSED public name `read_latest_bytes`), size at most `SWEEP_FILE_MAX_BYTES` (2 MiB), JSON object; a lock still busy after 0.5 s, or a parse failure on the retry made 250 ms later | `unreadable` |
| V2 | `schema_version` known (the set the module lists; today the value `to_json` writes) | `input_unusable` |
| V3 | `observed_at` parses, is not in the future (clock skew allowance 60 s), and `now - observed_at <= 600 s` (the `STALE_AFTER_S` value of `asks/net.py`) | `input_unusable` |
| V4 | `rows` is a list; every `row_id` is a string; all `row_id` values are unique | `input_unusable` |
| V5 | `scope.root` equals `binding.root` | `input_unusable` |
| V6 | `window` equals the recorded window (set by `set-run` from the first usable input) | `input_unusable` |
| V7 | `scope.runs == [binding.run]` | `run_mismatch` when it names one other Run or several; `input_unusable` when empty |
| V8 | `sources` is a list and `summary` an object | `input_unusable` |

When hosted, V3 is skipped (the payload is fresh by construction) and V1 only checks type. `net_lapsed` is never an outcome of validation: it is an age-only event raised when V3 fails by age on the cron host for three ticks in a row (requirements D6).

### 6.2 Row model

For each element of `rows` the observation holds a `Row` with exactly these fields, all read from the JSON produced by `to_json` in `sweep/report.py` (CODE-VERIFIED field names):

| Field | JSON source | In fingerprint |
|---|---|---|
| `row_id` | `rows[].row_id` (forms `orca:<dispatch>` and `transcript:<session id>`, from `classify.py`) | identity |
| `class` | `rows[].class` | yes |
| `waiting_kind` | `rows[].waiting_kind` | yes |
| `rule` | `rows[].rule` | yes |
| `policy` | `rows[].policy` | yes |
| `person_started` | `rows[].person_started` | yes |
| `result` | `rows[].detail.dimensions.result` | yes (finding F1) |
| `notes` | `rows[].notes` | no, but used for the read flag |
| `terminal_ask` | `rule == "terminal_ask"` | drives the frozen-identity rule |

Excluded as in the requirements: `evidence`, `detail` except `dimensions.result`, `safe_to_close.*`, `summary.*`, `sources[].age_seconds`, per-dispatch source names, `safety_net`, `report_path`, `asks`, `observed_at`, `collected`. Worktrees: identity is `worktrees[].path`; a worktree row is `{path, removable, branch}` only after LC3 shows `removable` and `branch` quiet, otherwise `{path}` alone.

Row record in the baseline: `{class, waiting_kind, rule, policy, person_started, result, first_seen_at, frozen}`; `frozen` is true while the row is in `terminal_ask`.

### 6.3 The read flag (finding F2)

The requirements asked for a test that pins source-name formats (`orca worker-show {dispatch}`, `contract {dispatch}`, `git status {path}` and so on). The code already links sources to rows: `classify._source_flags` turns an unscanned `contract <dispatch>` or `transcript <path>` source into a note on the row (`NOTE_CONTRACT_UNREADABLE`, `NOTE_TRANSCRIPT_UNREADABLE`, `NOTE_INCONSISTENT`) and the origin notes (`NOTE_ORIGIN_*`) cover a cut or failed worker list; these notes are in `rows[].notes` in the JSON. So the watcher reads the link from the row itself, with no source-name parsing and no per-dispatch name format to pin.

A row is unread in an observation when any of these holds:

1. `notes` contains a string equal to or starting with one of: `NOTE_CONTRACT_UNREADABLE`, `NOTE_TRANSCRIPT_UNREADABLE`, `NOTE_INCONSISTENT`, `NOTE_EXITED_UNREADABLE`, `NOTE_ORCA_NOT_OBSERVED`, or any `NOTE_ORIGIN_*` value (imported from `sweep.classify`, so a renamed constant breaks an import in the unit test, not silently);
2. `sources` has an entry named `orca worker-show <dispatch>` (the dispatch id taken from `row_id` for `orca:` rows) whose `unscanned` text contains `SHOW_CAP_REASON` or `TIME_BUDGET_REASON`;
3. the row is a transcript-only row (`transcript:` id) and `sources` has an unscanned `transcript <path>` entry whose path is the row's (the path is not in the row JSON, so the rule is: any unscanned source whose name starts `transcript ` makes every `transcript:` row unread; this errs towards unread).

A row that is unread neither advances nor resets its candidate (section 7). Because rule 3 is coarse by design, the unit test pins three behaviours: one unscanned transcript source marks all transcript rows unread; an unscanned `contract <dispatch>` marks only that dispatch's row; a cut `worker-show` marks only that row. The residual risk (an unscanned source of a kind that none of the three rules sees) is carried as an open item (section 14, Q3) and LC3 measures how often a row is read-flagged.

Positive proof for a disappearance (requirements section 5): a row counts as gone only when it is absent from an observation in which no `NOTE_ORIGIN_*` note exists on any row and `sources` has no unscanned `orca worker-list` entry (the Run-level list was read completely) and, for a `transcript:` row, no unscanned `transcript ` source exists.

### 6.4 Terminal-ask rows

`terminal_ask` rows are in `waiting.a` and are relayed as `[ASK-RELAY]` (CODE-VERIFIED in `classify.py` and `report.py`, found in debate). Rules: a row keeps presence in state; while its `rule` is `terminal_ask` its baseline record is frozen (the fields of the last non-ask observation stay) and its ask-derived decision and class moves are suppressed; on leaving, the new fields are compared with the frozen ones, so running, ask, running produces nothing. A row first seen in `terminal_ask` is stored with `frozen: true` and `first_seen_at` and produces a deferred `new_row` change when it leaves; if it disappears first, no `row_gone`.

### 6.5 Decision identity

The JSON identifies a waiting decision only by row id (`waiting.a` and `waiting.b` are lists of row ids; `models.py` calls them row ids). A decision set is therefore `{row_id of every row with waiting_kind not null and rule != terminal_ask}`. Accepted limit (requirements section 1 (f)): a second question on a row that stays waiting is invisible to the watcher. Asks keep their own identity: `asks[].ask_id`, handled by the ask net. A stable token (a hash of the contract's question) is not in the JSON and adding one means a change to `sweep/report.py` and its consumers (the observer reads `latest.json`): out of scope for Phase A, listed in section 14, Q2.

Finding F1: `rows[].detail.dimensions.result` carries the contract `worker_status` per row (`classify._result`: `unknown` when there is no contract, `null` for blocked, else the status text). A change of `result` is a worker result signal that the sweep does produce, from the dispatch contract, not from `result.md`. The design includes it as the change kind `result_changed` (a new kind beside those reserved in the requirements) so that part of "new worker result" is covered in Phase A. What it does not cover: a finished agent that writes only `.dev/issues/<N>/result.md` (the issue-claim agents of `/sc:issue`), because the sweep does not read that file. OD-4 therefore narrows to: accept `result_changed` plus `worker_done` as the coverage, or add `result.md` reading to the sweep (a different issue).

## 7. Change detection

### 7.1 Inputs and outputs

`changes.detect(obs, baseline, candidates, unread_ticks, now) -> (changes, candidates', unread_ticks', complete)`. `complete` is true when no row is unread and the Run-level list was read (section 6.3 positive proof). Change kinds: `new_row`, `new_decision`, `class_changed`, `result_changed`, `row_gone`, `watch_degraded`, `watch_recovered`, `net_lapsed`, `bootstrap` (Phase A); `merged_pr`, `claim_without_worktree` (reserved, Phase B).

### 7.2 Candidate state machine (per row, per kind)

A candidate record: `{kind, from, to, first_obs_at, agree_count, last_obs_id}`.

| Event | Current candidate | Action |
|---|---|---|
| Row new, not in baseline | none | emit `new_row` at once (no hysteresis); add row to the next baseline on accepted send |
| Row enters the decision set | none | emit `new_decision` at once |
| Row `class`, `result`, `rule`, `waiting_kind`, `policy` or `person_started` differs from baseline, row read | none | create candidate with `agree_count = 1`, `first_obs_at = obs.observed_at` |
| Same difference, row read, `obs.observed_at - first_obs_at >= 240 s`, `obs.observed_at != last_obs_id` | exists | `agree_count = 2`: emit `class_changed` or `result_changed`, clear candidate |
| Same difference, observation under 240 s after the first, or the same observation as `last_obs_id` | exists | no change to the count (the 4-minute floor and the distinct-observation rule) |
| Row back at the baseline value | exists | clear candidate (a revert before confirmation sends nothing) |
| Different new value | exists | replace candidate (count 1) |
| Row not read this tick | any | candidate and `unread_ticks[row]` untouched except `unread_ticks[row] += 1`; at 6 the row is `stuck_partial` |
| Row absent from the observation, positive proof of completeness | none | create `row_gone` candidate (count 1) |
| Same absence on a later distinct observation at least 240 s later | exists | emit `row_gone`, worded "gone from the sweep" |
| Row reappears | `row_gone` candidate | clear it |
| Row absent, no positive proof | any | nothing changes (a partial scan removes nothing) |

`observed_at` is the observation identity (`last_input_observed_at` and `last_obs_id`); two ticks that read one file count once. A row seen again in an ordinary tick with no difference resets its unread counter. `new_row` and `new_decision` are the primary signals; `class_changed`, `result_changed` and `row_gone` are secondary (requirements A-002).

### 7.3 Per-tick assembly

1. Build the change list from the machine above; sort by (kind order, `row_id`).
2. Health events: if `consecutive_unreadable` reaches the health limit and `degraded` is false, add `watch_degraded` and set `degraded`; if `degraded` and the tick is complete, add `watch_recovered` and clear it. `net_lapsed` only on the cron host, once per lapse.
3. If the list is empty and no pending slot exists: quiet tick. Update `last_tick_at`; when complete also `last_complete_tick_at` and `delivered.rows` is not touched (the baseline only moves on accepted sends, section 8).

Hysteresis never delays `new_row`, `new_decision` or the health events.

## 8. Pending event and delivery

### 8.1 The slot

`pending = {event_id, seq_at_create, payload (the exact serialized wake), changes (the list), supersedes (event id or null), duplicate_possible (bool), first_tried_at, attempts}`. Only one slot exists. The payload is immutable once written.

### 8.2 State machine

| State | Trigger | Next state | Action |
|---|---|---|---|
| no pending | changes non-empty | pending (attempts 0) | build event, write state (a) |
| pending | tick starts | sending | resend the same payload first, before any new work |
| sending | `ok: true` | no pending | write state (b): baseline from the event's snapshot, `seq += 1`, clear candidates for the changes in the event, `send_refusals = 0` |
| sending | refused (`ok` false or exit non-zero) | pending | `attempts += 1`, `send_refusals += 1`; two in a row set outcome `send_refused` |
| sending | no answer, timeout, unparseable | pending, `duplicate_possible` true | outcome `send_uncertain`; the event may already be stored |
| pending | new changes appear before a successful send | pending (replaced) | one combined event: new id, `supersedes` = old id, `duplicate_possible` carried or set, recomputed against the delivered baseline, plus obligations (section 8.3); write state (a) again |
| pending | recomputed list empty and no obligation | no pending | drop the slot; write state; the uncertain old event, if stored, is corrected by the receiver re-reading state |

A wake never sends before state (a) is on disk; a failed state write prevents the send.

### 8.3 Retained obligations

When a slot is replaced, every `new_row`, `new_decision`, `result_changed` and `row_gone` change of the old event whose subject is not yet in the delivered baseline is kept in `obligations` even if the row has since reverted, so an observed positive fact is reported once. Class changes that reverted are dropped (a revert before confirmation sends nothing). Obligations leave the list only when a send carrying them is accepted. At 50 obligations the watcher sets `degraded` (reason `bound`) and sends `watch_degraded` rather than dropping any.

### 8.4 Event id and body

`event_id` = first 16 hex characters of SHA-256 over the canonical JSON of `{root, run, epoch, seq, changes}` (sorted keys, compact separators, UTF-8). Body: first line `[SWEEP-CHANGE] <event_id>`, then one line per change `<kind> <row_id> <from> -> <to>` (at most 20 lines plus "and N more"), no report path, no "complete" wording, no line that can read as an ack. Payload: `source` `coord-watch`, `version` 1, `run`, `epoch`, `seq`, `event_id`, `kinds`, `changes`, `coverage`, `snapshot_observed_at`, and on a replacement `supersedes`, `duplicate_possible`.

### 8.5 The send

`notify.send(binding, subject, body, payload)` builds the argv for `orchestration send --to run:<run> --type status --from <handle> --subject <subject> --body <body> --payload <json> --json`, checks it against `NOTIFY_ALLOWED`, a tuple of one template, and refuses anything else with `ValueError`; it runs it through `orca_runner` and returns `(ok, receipt)` where `ok` is true only when the answer parses as a dict with `ok: true`, as `asks.relay.orca_send` does. No other Orca verb is reachable from `coord_watch` (test in section 12.2). A silent accept of a wrong handle cannot be told from a good send by the watcher; LC1 measures it, and until then `send_refused` may never fire (requirements D3).

## 9. Receiver protocol (the coordinator side)

### 9.1 What the contract text must say

The contract edits are those of requirements section 8 (Edits 1 to 9). This design adds nothing to their wording except the two items below and checks their placement against the current file (section 9.4).

### 9.2 Run-notes lines (PROPOSED format)

Two line shapes in the coordinator's run notes, one per event id and state:

```
SWEEP-CHANGE <event_id> received <UTC time>
SWEEP-CHANGE <event_id> handled <UTC time>
```

The contract names "run notes" in several places but no file path (a grep of `WORKER-CONTRACT.md` finds the phrase and no location), so where the lines live is whatever the existing run-notes mechanism uses (UNVERIFIED). The start-up rule is a scan of those lines: any event id with `received` and no `handled` is re-run. The parse rule is a line prefix match, so notes written by a model with extra words after the time still count.

### 9.3 Timing

Wait timeout T = min(2700000 ms, or 180000 ms while a worker runs; the time to the nearest deadline among the S14 and S4 re-reports, the ack clock and the S9 deadline in the run notes; the time left in the 5-minute window after a skipped heartbeat pass). This is the requirements' Edit 5, made only after LC7 and OD-2. Worst-case lapse report time for a dead watcher: the health limit plus one wait: 55 plus 5 minutes under today's wait of 300000 ms; 55 plus 45 after Edit 5; 15 plus 45 if OD-2 confirms 15 minutes. The coordinator reads `coord-watch status` beside `asks net-status` on every start, wake and timeout, so no wake is needed to discover a lapse at the next timeout. The 15-minute pending-ask reminder is owned by the coordinator from its run notes, keyed by ask id plus due occurrence (the shipped `asks.store.needs_relay` never makes a delivered ask due again).

### 9.4 Placement of Edits 1 to 9 and the pins

| Edit | File and place | Check done |
|---|---|---|
| 1, 2 | `WORKER-CONTRACT.md` `### WC-16. Coordinator loop` (the trigger sentence; the sentences from "The coordinator keeps that pass scheduled while work remains." to "...staying open."); `docs/designs/orchestrator-mode.md` `## 8. WC-16 and the never-as-worker list` `### WC-16. Coordinator loop` | The current sentences were read in the requirements stage and match the quoted text; the design document lacks the exception sentence |
| 3, 4, 5, 6, 7, 8, 9 | `### Liveness supervision` (`The wait.`, `Per type`, `The sweep.`, new block after "Ask safety net (issue 980, decision 4)"), `### Run rule` | Headings and quoted phrases exist in the contract |
| tests | `tests/skills/test_worker_contract.py` | The old pin on 'The one exception is the ask safety net under "Terminal asks (S14)" in "The sweep"' must be replaced; new pins derived from the file after the edit; the sentence parity test of section 12.3 |

`make sync-dev` and `make verify-sync` apply to the contract (a synced core file); `.claude/` is never staged.

## 10. Hosting the step in the ask relay

### 10.1 The hook

`asks.relay.check` is the precheck function: it calls `_scan`, records the scan time, reads `pending_relays` and returns 0 or 1; its only production caller is `relay_command` in `asks/commands.py`, and four tests in `tests/asks/test_asks.py` call it (CODE-VERIFIED by `codegraph_callers`, `codegraph_impact`: 6 symbols affected, all in those two files). The hook adds one optional parameter:

```
def check(now, ledger_file, run_ledger_file, sweep=run_sweep, step=None) -> int
```

and, right after `payload, complete, _ = _scan(...)` returns a payload, calls `step(payload, now)` inside its own `try/except BaseException` that never changes the return value. When `step is None` (the default) behaviour is byte for byte today's, so the four existing tests need no change. `relay_command` passes `step=coord_watch.hosted.step` only when `--hosted` is given to the precheck command (PROPOSED flag on `asks relay --check`), which is how the owner's go turns the hosting on: the Orca automation's precheck string `superclaude asks relay --check` is changed to add `--hosted` by re-running `asks install-net` with a changed `PRECHECK` constant in `asks/net.py` (the constant is exported and the argv builder `create_args` uses it), so the switch is one reviewed constant and one owner-approved reinstall, not a hidden default.

### 10.2 Time accounting

The precheck outer limit is `PRECHECK_TIMEOUT_S = 120`; the sweep's own cap `SWEEP_TIMEOUT_S = 110` (both CODE-VERIFIED). `relay_command` records `start = time.monotonic()` first and passes `deadline = start + 120` to the step; `hosted.step` returns `skipped_time` (stamping it) when `deadline - now < 45 s`, and wraps the whole step so that it can never run past `deadline - 5 s`. The asks-only exit code is computed before the step is called and returned unchanged after it (the step cannot assign to it).

### 10.3 Cron host

One crontab line (PROPOSED shape; the install is owner-gated and needs a crontab copy before and after):

```
*/5 * * * * <abs>/flock -n -E 6 <state folder>/coord-watch.cron.lock <abs>/timeout -k 5s 120s <abs>/superclaude coord-watch tick --state <abs state file> --root <abs root> >> <state folder>/coord-watch.log 2>&1
```

Absolute paths because cron has no PATH (the pattern of the module docstring and `LOOP_CAP_S` in `issue_watch/dispatch.py`); the log is size-bounded by a rotate-on-open rule in `commands.py` (keep 1 MiB, one previous file); `flock -n -E 6` makes an overlapping start exit 6, the same code as the in-process lock. Survival of a hand-installed crontab line across a workspace restart is LC9, not assumed.

### 10.4 Decision procedure for the host

| LC1 sender | LC2 timing | LC10 one Run | Host |
|---|---|---|---|
| passes | passes (99th percentile under 60 s, maximum reported, 20 or more runs) | passes | hosted in the precheck (`--hosted`) |
| fails or not run | any | passes | cron |
| any | fails | passes | cron |
| any | any | fails | none: Phase A is blocked until an owner-approved one-sweep repair of the net's sweep arguments passes (requirements D2a) |

### 10.5 `latest.json` published in place (owner decision A; requirements D11)

Where: `_publish_latest(text, output_dir) -> str | None` in `sweep/commands.py`. The signature and the return convention stay (None on success, else one reason; it never raises). New constants (PROPOSED): `LATEST_BACKUP_NAME = "latest.json.bak"`, `LATEST_LOCK_WAIT_S = 2.0`. `fcntl` is imported inside the function, as `ledger.locked` does, because `main.py` imports this module on every platform (the `shortcut` comment in `ledger.locked` says fcntl is Linux and macOS only).

Writer steps, with the call each one uses:

| # | Step | Call | On failure |
|---|---|---|---|
| 1 | Encode the text | `text.encode("utf-8")` | return the reason (as today) |
| 2 | Open without truncating | `os.open(path, O_RDWR \| O_CREAT \| O_NOFOLLOW \| O_CLOEXEC, 0o666)`, then `fstat` must say regular file | return the reason; a symlink fails with ELOOP |
| 3 | Writer lock | `fcntl.flock(fd, LOCK_EX \| LOCK_NB)`, polled every 50 ms up to `LATEST_LOCK_WAIT_S` (the loop shape of `ledger.locked`) | return "latest.json is locked"; nothing written, no backup made |
| 4 | Back up the old content when its size is above 0 | stream the old bytes with `os.pread` in 64 KiB chunks into `.latest.json.bak.<pid>.<ns>.tmp` (`O_EXCL`), `fsync`, then `os.replace(tmp, bak)` | drop the temp, return the reason, stop before touching `latest.json` |
| 5 | Pad when the new content is shorter than the old | `data + b" " * (old_size - len(data))` | none |
| 6 | Write in full from offset 0 | `os.pwrite` in a loop, then `os.fsync(fd)` | try once to write the old bytes back from the backup and return the reason, noting whether the restore worked |
| 7 | Cut to the exact length when padded | `os.ftruncate(fd, len(data))`, then `os.fsync(fd)` | return the reason; the file is valid JSON plus spaces |
| 8 | Release | close the descriptor | none |

The backup streams from the descriptor, so a very large old file needs no size cap and cannot block updates. The backup is a copy and never a hard link: a hard link shares the inode, so step 6 would change the backup as well. The backup name is fixed and replaced by rename, so no new visible file appears per run, and the file the person has open is never the one replaced.

Cases: first run (no old file: steps 4, 5, 7 skipped); empty old file (size 0: no backup); same length; shorter (padded, then cut); longer (the file grows); a symlink or non-regular file (refused); lock busy; backup failure; write error (ENOSPC: restore attempted, the reason says whether it worked).

Instants a reader can see: the old file; during the single `pwrite` call a mix of old and new bytes (the only invalid moment); the new document plus trailing spaces (valid JSON); the exact new file. Every step after the lock holds it, so a cooperating reader never sees the mix.

Reader protocol (one function, PROPOSED public name `read_latest_bytes(path) -> (bytes | None, reason | None)`, the existing `_read_bytes` of `observe/sweepfile.py` extended): keep its `O_NOFOLLOW`, `O_NONBLOCK`, regular-file and size checks; then `fcntl.flock(fd, LOCK_SH | LOCK_NB)` polled every 50 ms up to 0.5 s, reason `busy` after that; read; the caller retries the whole read once after 250 ms when the JSON does not parse. A shared lock on a read-only descriptor changes no file. UNVERIFIED: whether an observer test pins "no lock call"; the design stage checks `tests/observe/test_sweepfile.py` and `test_collector.py`. The watcher's `observation.py` calls this function instead of opening the file (section 6.1, V1).

Observer cache: the key is (folder, name, inode, `st_mtime_ns`, size). The inode now stays; mtime and size change on a rewrite, so the key still invalidates. The one gap is a rewrite of equal size inside one timestamp tick of the previous one, which cannot happen at a spacing of minutes. A padded rewrite touches the file twice (write, then truncate), so a viewer may reload twice.

Cleanup: `_STALE_LATEST_TEMP` widens to `^\.latest\.json(\.bak)?\.\d+\.\d+\.tmp$`; `_trim_history` never deletes `latest.json` or `latest.json.bak` (their names match neither the history pattern nor the temp pattern).

Tests: replace the tests that pin the rename swap (requirements section 8 lists them) with T-O and T-P of the requirements. The snapshot test in `tests/sweep/test_readonly.py` that says a run "adds exactly one report and changes nothing else" gains `latest.json.bak` and the in-place change in its allowed set.

### 10.6 Ask coverage in the sweep JSON (owner decision B; requirements D12)

Producer: `report.to_json` gains a top-level key `ask_coverage` after `asks`, built by a small pure function `_ask_coverage(result)` in `sweep/report.py`:

```
{"complete": <bool>, "unknown_rows": [<row_id>...], "unscanned_sources": [<name>...]}
```

- `unknown_rows`: the sorted `row_id` of every row whose `ask_coverage_unknown` is true (the same set the Markdown line "Ask coverage unknown (tail cut, no assistant record in it): ..." prints, CODE-VERIFIED in `report.py`).
- `unscanned_sources`: the sorted names of sources whose `unscanned` is not None and whose name starts with a prefix of `ASK_SOURCE_PREFIXES`, a new constant `("claude project ", "transcript ")`. `probes.py` creates those names (`claude project {key}`, `transcript {path}`, CODE-VERIFIED). The relay holds the same prefixes inline today; both now use the constant, which lives in `sweep/report.py`, so the rule exists once.
- `complete` is true only when both lists are empty. Every string goes through `sanitize`, like the other keys.

The key is additive and `schema_version` stays 1 (the convention in the `report.py` header, requirements E34). Observer parser: it checks `schema_version` and reads known keys; the design stage confirms that it ignores an unknown top-level key (UNVERIFIED, one test).

Consumer: `asks.relay.coverage_unknown(payload)` becomes: if `payload["ask_coverage"]` is a dict whose `complete` is a bool, return `not complete`; if the key is present but malformed, return True (unknown, fail open); if the key is absent, run today's logic unchanged (report text for `COVERAGE_MARK`, then the sources test, failing open). `_scan` and `check` are not edited. `COVERAGE_MARK` and the report read stay only as that fallback.

Phase A2 (no new timestamped report pair on a quiet tick) is not designed here: it waits on OD-7. The sketch for the design stage, PROPOSED: a flag on `sweep run`, `--history always|changed` (default `always`), where `changed` skips `_publish` when the fingerprint of section 6.2 equals the one in the previous `latest.json`; `report_path` then names the newest report that still exists; `_trim_history` keeps the newest report whatever its age. If the Sweep Engine is filed, the same rule becomes its publication policy.

Tests: key pin and parity (the new field against the report-text verdict over the existing fixtures), the four relay fixtures (true, false, absent, malformed), observer parse with the new key.

## 11. Existing files touched (the full list)

| File | Change | Phase | Gate |
|---|---|---|---|
| `src/superclaude/cli/main.py` | one deferred import and `add_command` for `coord_watch_group` | A | none |
| `src/superclaude/cli/asks/relay.py` | optional `step` parameter and the guarded call in `check` | A | LC1, LC2, LC10 before it is enabled |
| `src/superclaude/cli/asks/commands.py` | the `--hosted` flag and the deadline pass-through | A | same |
| `src/superclaude/cli/asks/net.py` | `PRECHECK` constant gains `--hosted` (applied only on the owner's go) | A | OD-3 |
| `src/superclaude/core/WORKER-CONTRACT.md` | Edits 1 to 9 (Edit 5 only after LC7 and OD-2) | A | OD-2 for Edit 5 |
| `docs/designs/orchestrator-mode.md` | the WC-16 sentences of Edits 1 and 2 | A | none |
| `tests/skills/test_worker_contract.py` | re-derived pins and the parity test | A | none |
| `tests/asks/test_asks.py` | hosted-step tests; existing tests unchanged; coverage tests for 10.6 | A | none |
| `src/superclaude/cli/sweep/commands.py` | `_publish_latest` in place with backup (10.5); module docstring; `_STALE_LATEST_TEMP` and `_trim_history` | A | LC11 (does a tab follow), no other gate |
| `src/superclaude/cli/sweep/report.py` | `ask_coverage` key in `to_json`, the shared `ASK_SOURCE_PREFIXES` constant (10.6) | A | none |
| `src/superclaude/cli/asks/relay.py` | `coverage_unknown` prefers the JSON key (10.6); the inline prefix tuple is replaced by the shared constant | A | none |
| `src/superclaude/cli/observe/sweepfile.py`, `observe/collector.py` | shared-lock read with one retry; comments and docstrings that say "by rename" | A | none |
| Documents and pins named in requirements section 8 ("Doc and code edits for D11 and D12") | wording and tests | A | HOW-WE-WORK.md needs its two mandatory copies |

Not touched: `sweep/probes.py` (`ALLOWED_ORCA` stays 12), `sweep/classify.py`, `asks/store.py`, `sweep/ledger.py` (`write_atomic` and `locked` stay as they are). `sweep/commands.py` and `sweep/report.py` are touched only in the places listed above; the sweep package still has exactly three writing functions (`_publish`, `_publish_latest`, `_trim_history`), because the backup, lock, restore and first-run create are private helpers (`_latest_backup`, `_latest_lock`, `_latest_restore`, `_latest_create`) called only from `_publish_latest`.

## 12. Test design

### 12.1 Layout and fixtures

`tests/coord_watch/conftest.py` holds: a builder for sweep JSON objects (rows, sources, scope, window, notes), a fake runner that records argv and returns scripted answers, a clock fixture, and a temporary state folder. Fixtures use only synthetic data.

### 12.2 Tests by requirement

| Requirement | Test file and cases |
|---|---|
| FR-001, FR-002 | `test_hosted.py`: the fake sweep is called once per `check()`; the step runs on the held payload; return value equal to today's for every (asks, step outcome) pair; a raising step leaves the code unchanged and stamps `error`; a deadline under 45 s skips and stamps `skipped_time` |
| FR-003 | `test_core.py`: two identical complete observations: zero sends, empty stdout, only the stamps and `recent_ticks` change in the state diff; no file appears under `.dev/sweeps/` |
| FR-004 | `test_pending.py`, `test_notify.py`: 100 changed rows give one send with 20 body lines plus "and N more" |
| FR-005 | `test_pending.py`: crash injected before and after state (a), after the send, after state (b); a refused send keeps the baseline and the next tick resends the same id and payload; replacement keeps `supersedes` |
| FR-006, FR-007, FR-015 | `test_observation.py`: one fixture per rule V1 to V8; each gives its outcome, no wake, no baseline move |
| FR-008 | `test_core.py`: four unreadable ticks then a complete one give `watch_degraded` then `watch_recovered` |
| FR-009 | `test_boundaries.py`: `NOTIFY_ALLOWED` has one template; a scan of `coord_watch` finds no call that can build an argv with `check`, `terminal`, `automations`; `tests/sweep/test_probes_allowlist.py` still pins 12 |
| FR-010 | `test_boundaries.py`: patched `open`, `os.replace`, `os.rename`, `os.unlink` record paths; only the state file, lock, temporary file, quarantine copy and log appear; no write under the report folder |
| FR-011 | `test_cli.py`: `status` reads under a held lock, prints the path, flags a stale stamp at the limit in force (55 minutes until OD-2) |
| FR-012, FR-013 | contract pin tests (section 12.3) and a formatter test: no path, no "complete", no ack-looking line in any body |
| FR-016, FR-017 | `test_cli.py`: `set-run` twice keeps epoch, baseline, pending; a Run change without `--migrate` exits 2; two refused sends set `send_refused`; an input Run mismatch sets `run_mismatch` |
| FR-018 | `test_changes.py`: the table of section 7.2 row by row, including a chronically unscanned source (never confirms, `stuck_partial` after 6 ticks), a second observation under 240 s, two ticks on one observation |
| FR-019 | `test_changes.py`: running, ask, running (nothing); first seen in ask then leaves (one deferred `new_row`); first seen in ask then disappears (no `row_gone`) |
| FR-020 | `test_state.py`: missing, corrupt, wrong version, duplicate key, oversize, binding mismatch; `recover` copies, new epoch, one `bootstrap` |
| FR-021 | a rollout checklist test reading a fixture of LC results (no live action) |
| FR-022 | `test_core.py`: hold the lock, run tick, exit 6, nothing written |
| FR-023 | `test_core.py`: a pending general event plus a new ask: the ask relay path is not blocked (the watcher never calls the ask send) |
| FR-024 | `test_core.py`: `set-run` on a 100-row input seeds silently; the first tick sends one `bootstrap` of outstanding decisions |
| FR-025 | `test_core.py`: a profile bump gives zero sends and a new baseline |
| T-J (replaced) | `test_observation.py`: the read flag rules of section 6.3 (three behaviours) and an import test that every `NOTE_*` name used exists in `sweep.classify` |
| T-H receiver crashes | not a code test: a contract pin plus a runbook case in LC4 (the receiver is model text) |
| FR-026, FR-027, FR-031 | `tests/sweep/test_cli_contract.py` (replaces the rename-swap tests): inode kept across runs; shorter, longer, equal and first-run payloads; backup equals old bytes; lock held; backup failure; ENOSPC with restore; crash injected after the backup, after the write, before the truncate; trim keeps both files and removes old temps |
| FR-028 | `tests/observe/test_sweepfile.py`: 1,000 rewrites against concurrent shared-lock readers, zero accepted torn parses; busy lock gives `unreadable`; one retry on a parse failure |
| FR-029, FR-030 | `tests/sweep/test_report.py` (key pin, parity with the report-text verdict) and `tests/asks/test_asks.py` (four relay fixtures) |

Boundary: the 12-template pin in `tests/sweep/test_probes_allowlist.py` and the read-only pins in `tests/sweep/test_readonly.py` are kept green and are not edited.

### 12.3 Contract pins and parity

Replace the pin on the ask-net exception sentence with phrases of the new texts, derived from the file after the edit (the old pins moved; accuracy check row 11). Add a test that each sentence Edits 1 and 2 put into `### WC-16. Coordinator loop` appears verbatim in both `src/superclaude/core/WORKER-CONTRACT.md` and `docs/designs/orchestrator-mode.md`, and that "keeps that pass scheduled" and "Phase 1 adds this duty, not a scheduler." appear in neither. Whole paragraphs are not compared.

## 13. Work order and rollout

### 13.1 Phase A work packages (for `/sc:workflow`)

| # | Package | Depends on | Output |
|---|---|---|---|
| WP1 | `models.py`, `state.py` (schema, load, validate, write, lock, recover) and `test_state.py` | none | state layer |
| WP2 | `observation.py` (V1 to V8, rows, read flag) and `test_observation.py` | WP1 models | observation layer |
| WP3 | `changes.py` (section 7) and `test_changes.py` | WP2 | detection |
| WP4 | `pending.py`, `notify.py` and their tests | WP1 | delivery |
| WP5 | `core.py`, `commands.py`, `__init__.py`, registration in `main.py`, `test_core.py`, `test_cli.py`, `test_boundaries.py` | WP1 to WP4 | the command |
| WP6 | `hosted.py`, the `step` parameter in `asks/relay.py`, the `--hosted` flag, `test_hosted.py` and the `tests/asks` additions | WP5 | the hook, disabled by default |
| WP7 | Contract and design-doc edits 1 to 9 (Edit 5 held), the re-derived pins, the parity test, `make sync-dev` and `make verify-sync` | none (text), WP5 for the command names | contract text |
| WP8 | Runbook for LC1 to LC11 and the owner-decision brief | WP5, WP6 | documents |
| WP9 | `_publish_latest` in place with backup, the shared-lock reader, `_trim_history` changes, docstrings, documents and the re-derived tests (section 10.5). Includes the HOW-WE-WORK.md copies | none | decision A |
| WP10 | `ask_coverage` in `to_json`, `ASK_SOURCE_PREFIXES`, `coverage_unknown` preferring the key, tests (section 10.6) | none | decision B |

WP1 comes first (it holds the shared models); after it WP2, WP4 and WP7 can run in parallel, WP3 follows WP2, WP5 needs WP1 to WP4, and WP6 follows WP5 and WP10 (both edit `asks/relay.py`). WP9 and WP10 do not depend on the watcher or on the Sweep Engine and can start now. Nothing in Phase A needs a live Orca action. Phase A ends with a pull request opened through `/sc:pr-submit --monitor 3` (not in this stage).

### 13.2 Order of live steps (owner-gated, none run)

As the requirements' rollout list: install the ask net if absent; LC10, LC1, LC2; `set-run`; hook the step or install the crontab line; LC3, LC4; LC5 and LC7, then Edit 5 with OD-2; retire the in-session prompt (LC8) and, after OD-4, the implement-finished watcher; a week later compare turns with M1 and run LC6; LC9 at the next workspace restart.

### 13.3 Runbook shape (WP8)

Each LC gets: the owner's go line, the scratch Run to use (never the coordinator's real Run for a send), the exact command taken from the verbs above, the pass rule, the fail action and what it unblocks. LC1 includes one send with a wrong handle; LC2 reports the maximum of at least 20 runs and the count of skips; LC10 reads the sweep history the net already writes (`.dev/sweeps/`, kept one hour: 12 ticks fit).

### 13.4 Independent stale alarm

Not designed here: no channel exists that does not depend on Orca (requirements D10). The design records the interface it would need: a second command `coord-watch alarm-check` that reads `status` without Orca and writes to a destination the owner names. Until then only next-wake discovery exists.

## 14. Open design questions

| # | Question | Needs | Default if unanswered |
|---|---|---|---|
| Q1 | Where do the coordinator's run notes live, and is the line prefix of section 9.2 acceptable to the model-written notes? | A read of the coordinator's notes practice (UNVERIFIED) | LC4 tests it; fall back to a small notes file the contract names |
| Q2 | Add a stable decision token to the sweep JSON? | A change to `sweep/report.py` and the observer's reader, a separate issue | Accept the limit of section 6.5 |
| Q3 | Is rule 3 of the read flag (any unscanned `transcript ` source marks all transcript rows unread) too coarse in a real Run? | LC3 counts | Keep it; it errs towards unread |
| Q4 | Should `lifecycle` or `health` of `detail.dimensions` join the fingerprint? | LC3 (are they quiet?) | Excluded |
| Q5 | Is `set-run` allowed to default `--run` from the ledger, or must the coordinator pass it? | The Run rule says the coordinator already knows its Run | Required flag unless exactly one Run is known |
| Q6 | OD-2 to OD-7 of the requirements (OD-1 answered 2026-12-04) | The owner, in chat | Unchanged |
| Q7 | Does the observer's parser ignore an unknown top-level key, and does any observer test forbid a lock call on `latest.json`? | A read of `observe/sweepfile.py` `parse_sweep` and the observer tests | Test both in WP9 and WP10 |
| Q8 | Does an Orca tab follow an in-place change (LC11), and does it reload twice on a padded write? | A live check | If it does not follow, decision A does not reach its goal and the owner decides again |
| Q9 | Does the Sweep Engine sub-issue change section 3.1 and WP5, WP6? | The owner's decision to file it | Build as designed; WP9 and WP10 are unaffected |

Design findings that correct the requirements (to be merged back when the owner reviews):

| Finding | Correction |
|---|---|
| F1 | `detail.dimensions.result` is a worker-result signal from the dispatch contract: OD-4 narrows to `result_changed` plus `worker_done` versus adding `result.md` reading to the sweep |
| F2 | The row-to-source link already exists as `rows[].notes` and the `NOTE_*` constants: replace the source-name pin (requirements T-J) by the read flag of section 6.3 |
| F3 | `locked` waits up to a timeout; overlap exit 6 needs `timeout=0` |
| F4 | `write_atomic` does not fsync the folder or set permissions and has many callers: `coord_watch` writes its own state writer and leaves the helper alone |
| F5 | The hook point has one production caller and four tests: the blast radius of the `step` parameter is small, and the default keeps the tests unchanged |
| F6 | One verb `set-run` replaces the pair `bind` and `set-run` |
| F7 | The relay's coverage rule is split over three places today: the model flag, the Markdown line, and a second test on source-name prefixes inside `asks/relay.py`. Decision B puts it in one function in `sweep/report.py` and one shared prefix constant |
| F8 | A hard-link backup would be silently wrong under decision A: the link shares the inode, so the in-place write changes the backup too. The backup must be a copy (10.5 step 4) |
| F9 | Decision A narrows but does not remove the half-file window that the rename swap closed. The sentence in `docs/user-guide/observer.md` ("so the observer never reads a half file") must change, not just the word "rename" |

## 15. Traceability

| Requirements item | Design section |
|---|---|
| D1 host gate | 10.4 |
| D2, D2a state and N1 gate | 5, 10.4 |
| D3 sender | 4.1, 8.5 |
| D4 phases | 13.1, 11 |
| D5 cadence, waits | 9.3 |
| D6 one producer, input rules | 6.1 |
| D7 partial outcomes | 6.3, 7.2 |
| D8 pending and receiver | 8, 9 |
| D9 quiet tick report | 4.3 (the watcher writes no report; state writes stay) |
| D10 health | 4.2, 9.3, 13.4 |
| D11 `latest.json` in place | 10.5 |
| D12 ask coverage in the JSON | 10.6 |
| FR-001 to FR-031 | 12.2 |
| Edits 1 to 9 | 9.4, 11, 12.3 |
| LC1 to LC11 | 10.4, 13 |
| OD-1 (answered: option (b)) | 10.6 and D9 staging in the requirements |
| OD-2 to OD-7 | 14 (unchanged), F1 refines OD-4; OD-7 is where Phase A2 is built |
| Owner decision C | `sweep-modularity-evaluation.md`; effect in its section 8 and in Q9 |

## 16. Validation of this design against the code

| Name or claim | Check | Result |
|---|---|---|
| `asks.relay.check` signature and body; one production caller `relay_command`; four tests | `codegraph_node`, `codegraph_callers`, `codegraph_impact` | confirmed |
| `relay_command` flow (`--check` exits with `check`'s code) | `codegraph_node` source | confirmed |
| `ledger.locked` waits with a timeout; `lock_name` picks another sidecar | `codegraph_node` source | confirmed (hence F3) |
| `ledger.write_atomic(path, data: dict)`: temp file, `fsync`, `os.replace`, no folder sync | `codegraph_node` source | confirmed (hence F4) |
| `asks_group` registration pattern in `main.py` | Grep and `codegraph_search` | confirmed |
| `tests/asks/` and `tests/sweep/` layout | Glob | confirmed |
| Row id forms `orca:<dispatch>` and `transcript:<sid>`; the `NOTE_*` constants; `_source_flags`; `_show_cut` | Read and Grep of `classify.py` | confirmed |
| `_row_detail` fields (`dimensions.result`, `lifecycle`, `health`, `freshness`) | `codegraph_node` source | confirmed |
| Row `result` is `_result(contract)` for `orca:` rows (`unknown` without a contract, `null` for blocked, else `worker_status`); for `transcript:` rows the value was not traced | Read and Grep of `classify.py` | confirmed for `orca:` rows; `transcript:` rows UNVERIFIED |
| `models.py` declares `waiting_a` and `waiting_b` as row ids | Grep | confirmed |
| `to_json` field names, `scope`, `window`, `schema_version`, `sources[].unscanned`, `rows[].notes` | Read of `report.py` | confirmed |
| `PRECHECK_TIMEOUT_S`, `PRECHECK`, `STALE_AFTER_S`, `create_args` | Read of `net.py` | confirmed |
| `SWEEP_TIMEOUT_S`, `orca_send`, `COVERAGE_MARK`, `single_run` | Read of `relay.py` | confirmed |
| Run notes location | Grep of the contract | not found (UNVERIFIED, Q1) |
| Orca behavior: `--from` from a precheck, wrong-handle acceptance, precheck timing, 45-minute wait | none (guarded) | UNVERIFIED, gated by LC1, LC2, LC7 |
| Whether the ask net is installed; scheduler persistence across restart | none | UNVERIFIED, gated by OD-3, LC9 |
| `_publish_latest` today: temp file, `fsync`, `os.replace`; `_STALE_LATEST_TEMP`; three writers | Read of `sweep/commands.py` | confirmed |
| Observer cache key (folder, name, inode, `st_mtime_ns`, size) and its "new inode" docstring | Read of `observe/collector.py` | confirmed |
| `_read_bytes` in `observe/sweepfile.py`: `O_NOFOLLOW`, `O_NONBLOCK`, regular-file and size checks, no lock | Read | confirmed |
| `ask_coverage_unknown` on the row model; the Markdown line printed from it; relay's `COVERAGE_MARK` and inline prefix tuple; source names `claude project {key}` and `transcript {path}` | Read of `report.py`, `relay.py`, `probes.py` | confirmed |
| `JSON_SCHEMA_VERSION = 1` and the "additive, schema_version stays 1" convention | Grep of `models.py`, `report.py` | confirmed |
| Orca tab behavior on an in-place change; observer tolerance of a new key and of a lock call | none | UNVERIFIED (LC11, Q7, Q8) |
| Any name marked PROPOSED | by definition new | not checked against code |

Codegraph note: graph rows located code; each quoted fact above was read as source. The index covers code, not the markdown contract, so contract facts were read with Grep and Read.
