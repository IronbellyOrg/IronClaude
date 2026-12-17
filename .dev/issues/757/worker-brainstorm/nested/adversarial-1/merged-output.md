---
title: "coord-watch: a model-free change detector that wakes the coordinator (issue #757)"
issue: 757
base_variant: opus:architect
convergence_score: 1.0
adversarial_status: partial
unaddressed_invariants: [INV-008, INV-027, INV-028, INV-029]
created: 2026-11-24
---

# coord-watch: a model-free change detector beside the sweep

Merged design brief for `/sc:design` or `/sc:workflow`. Base: Variant 1 (opus:architect). Changes 1 to 18 of `adversarial/refactor-plan.md` are applied. Every `file:line` citation below was re-read on 2026-11-24 in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/` at HEAD 0dd726d18. Paths are relative to that checkout unless they start with `~` or `/`.

## Summary

<!-- Source: Base (original), Section 1-2 intro - rewritten to carry Changes #2, #8, #9, #12, #17 -->

1. A cron entry runs `superclaude coord-watch tick` every 5 minutes with no model. It reuses the sweep's collectors and classifier in-process and publishes no report.
2. Each tick builds a fingerprint of the facts that matter, compares it with the last saved state under `<root>/.dev/sweeps/watch/`, and stays silent when nothing that matters changed.
3. On a real change, or a first-time outstanding decision, it sends one Orca `status` message to `run:<id>` whose subject starts `[coord-watch]`. That wakes the coordinator's existing wait. Delivery is at least once.
4. WC-16 changes: `/sc:sweep` runs only on a wake that carries news or while the watcher is unhealthy. A healthy empty wait timeout prints nothing.
5. It does not make an idle coordinator free. Wait timeouts, heartbeat turns and the owner's in-session prompt still cost model turns (see "What this does not remove" and "Owner decisions").

## Where the cost comes from

<!-- Source: Variant 2, Section 1 - merged per Change #1 -->

| Source of a model turn | Cadence | Evidence | Can an outside task remove it? |
|---|---|---|---|
| In-session CronCreate prompt (the "Nothing has changed" tick) | about every 10 minutes | Not in the repo. The owner's memory `~/.claude/projects/-home-coder-workspaces-IronClaude/memory/coordinator-never-stop-polling.md:15` orders a "recurring CronCreate sweep (every ~10 minutes, off-minute)" that re-checks the Orca Run, `ListAgents` and open PRs, and renews `notify_when_idle`. In the source, `CronCreate` is only an allowlist string (`src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:890`). | Only its Orca observation part. `ListAgents` and `notify_when_idle` are model tools, and the PR check is a network read outside the sweep read model. Retiring the prompt is an owner decision (INV-027). |
| Wait timeout, followed by the WC-16 pass | every 5 minutes (12 per hour) | `src/superclaude/core/WORKER-CONTRACT.md:102` (`--timeout-ms 300000`), `:111`, `:290` | Not in this change. The `/sc:sweep` part and its output go away on a healthy empty timeout. The turn, the re-arm and "The sweep." stay. |
| `heartbeat` wakes | once per worker heartbeat | `heartbeat` is in `--types` (`WORKER-CONTRACT.md:102`) and updates the record (`:109`) | No. |
| Real messages (`worker_done`, `question`, and so on) | per event | `WORKER-CONTRACT.md:109` | No, and it should not. |

The owner's memory and the contract disagree. The memory waits with `--types worker_done,escalation,question --timeout-ms 3600000`. The contract waits on all nine types with 300000 (`WORKER-CONTRACT.md:102`). This brief follows the contract. Changing the memory command is an owner decision (INV-008).

**Conclusion.** The noise has one root cause: a prompt that reports on every tick. The token cost has two: cron-prompt ticks (6 per hour) and timeout turns (12 per hour). An outside task can take over the Orca observation part of the prompt's tick. It cannot take over the model-tool duties, and in this change it does not remove timeout turns.

## What runs outside the session

<!-- Source: Base (original), Section 1 - modified per Change #6 (locks, timeout) and Change #18 (install path); binary per consensus A-003 -->

### Scheduler

- One user crontab line. It is not `CronCreate`. The brief says `CronCreate` is session-only and model-run; that is UNVERIFIED, because `orca_worktree.py:890` holds only the name in an allowlist.
- `/usr/bin/crontab`, `/usr/bin/flock` and `/usr/bin/timeout` exist on this host.

### Interval

- `*/5 * * * *`. Five minutes matches WC-16's "at most once every 5 minutes" (`WORKER-CONTRACT.md:290`) and the coordinator's 300000 ms wait (`WORKER-CONTRACT.md:102`).
- One collection is capped at 90 s by `Budget(total_s=90.0)` (`src/superclaude/cli/sweep/probes.py:130`). That cap bounds the probes, not the whole process.

### Locks and timeout

- Two lock files, not one. Using one file for both layers would make every tick exit as locked.
  - **Cron lock:** `flock -n` on `<root>/.dev/sweeps/watch/cron.lock` on the cron line. This follows the issue watcher's pattern (the note at `src/superclaude/cli/issue_watch/dispatch.py:449-451`).
  - **State lock:** an in-process `fcntl.flock(LOCK_EX|LOCK_NB)` on a different file, `<root>/.dev/sweeps/watch/state.lock`, opened with `O_NOFOLLOW`. This is copied from `loop_lock` (`dispatch.py:152-171`). It is held across read, collect, send and save, including for direct runs.
  - The issue watcher also uses two files: its cron line locks `/home/coder/.aidev/issue-watch.lock` (read with `crontab -l`), and `loop_lock` locks `<state dir>/issue-watch/run-all.lock` (`dispatch.py:154,161`).
- When the cron lock is held, `flock -n` skips the tick and the command never starts. When the state lock is held, the tick exits 0 and writes nothing.
- **Outer timeout:** `timeout -k 5s 120s` wraps the command. The 90 s probe budget plus a 10 s send fits inside 120 s.

### Install path and the boot-rewrite finding

- The existing crontab blocks are marked "managed: rewritten on every boot" (`crontab -l`, read 2026-11-24). A line added by hand is lost at the next boot.
- The line therefore goes in through the managed path, the same way as `aidev02-issue-watch` (the Coder template), or as a gated step inside the issue-watch dispatcher.
- The dispatcher runs every minute under `/usr/bin/flock -n /home/coder/.aidev/issue-watch.lock` (`crontab -l`). A gated step must not hold that lock for up to 120 s, or the issue watcher skips its own ticks. It must also be gated so it runs every 5 minutes, not every minute.
- `superclaude coord-watch print-cron --root <abs>` prints the line. It never edits the crontab.
- Which path is used is an owner decision (D-1, see "Owner decisions").

### Binary and environment

- Cron has no PATH. `probes._orca` runs `orca_binary()`, which is `$ORCA_CLI_COMMAND` or a bare `orca-ide` (`probes.py:214-216`). The line must set `ORCA_CLI_COMMAND` to an absolute path, in the same way `run-all` takes `--orca` because "cron has no PATH" (`src/superclaude/cli/issue_watch/cli.py:462`; also `dispatch.py:367`).
- Use the shim the working issue watcher uses under cron, `/home/coder/.config/orca/linux-orca-cli-shim/orca` (its managed line passes `--orca` with this path, `crontab -l`), unless a cron-environment test shows `/home/coder/.local/bin/orca-ide` works.
- `probes._git` runs a bare `git` (`probes.py:331-332`). `git` must be on PATH (see UNVERIFIED).
- All paths on the line are absolute.

```cron
*/5 * * * * ORCA_CLI_COMMAND=/home/coder/.config/orca/linux-orca-cli-shim/orca /usr/bin/flock -n /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/sweeps/watch/cron.lock /usr/bin/timeout -k 5s 120s /usr/local/bin/superclaude coord-watch tick --root /home/coder/workspaces/worktrees/IronClaude/Coordinator
```

The tick takes no `--run`. It reads the Run id from `current-run` on every tick (see "Run id"). The `watch/` folder is created by `coord-watch set-run`; until it exists, `flock` cannot open the cron lock and no tick runs, which the health check reports.

## Code layout

<!-- Source: Base (original), Section 2 - modified per Change #8 (set-run verb) and Change #12 (status --run) -->

The watcher gets a new sibling package, `src/superclaude/cli/coord_watch/`. It is not a `sweep watch` subcommand. The sweep's docstring says `_publish` is "the only function in the package that writes" (`src/superclaude/cli/sweep/commands.py:3-8`). Its Orca allowlist holds 10 read templates (`probes.py:49-60`), and `tests/sweep/test_readonly.py:448-466` checks every Orca call against that allowlist. A wake is an Orca write, so it cannot live inside that package.

| Module | Role | Writes / processes |
|---|---|---|
| `__init__.py` | lazy `coord_watch_group`, copied from `sweep/__init__.py` | none |
| `commands.py` | click group `coord-watch`: `tick`, `set-run <id>`, `status --run <id>` (read-only, exit 0 or 1), `print-cron` | none itself |
| `facts.py` | pure: sweep result to facts, `fingerprint()`, `diff()`, the `WAKE_RULES` table | none |
| `state.py` | `load_state`, `save_state`, `write_current_run`, and the rename of a bad state | **the only writing module in the package** |
| `wake.py` | `ALLOWED_WAKE` (one argv template), `check_wake_argv`, `send_wake` | **the only process start in the package** |

- **One writer.** Only `state.py` writes: the state file, `current-run`, and the `state.bad-<ts>` rename.
- **One process start.** Only `wake.send_wake` starts a process.
- **Registration:** `main.add_command(coord_watch_group, name="coord-watch")`, placed after the sweep registration (`src/superclaude/cli/main.py:585-587`).
- **Import direction is one way.** `coord_watch` imports these public sweep names: `probes.collect`, `probes.Budget`, `probes.RUN_ID_RE`, `classify.classify_all`, `report.to_json`, `models.SweepContext` and `models.JSON_SCHEMA_VERSION`. The sweep never imports `coord_watch`.
- **No Run binding.** The tick passes the Run id from `current-run` to `collect`. It never calls `bind_run`, which raises `BindingError` when no terminal is bound (`probes.py:397-407`), as under cron.
- **The tick never calls `_publish`.** It calls `to_json(result, ctx, "")`. The `report_path` argument is a plain string (`src/superclaude/cli/sweep/report.py:613-615`) and is left out of the fingerprint. `sweep run` calls `_publish` on every run (`commands.py:275`), so the tick does not shell out to it.
- **The sweep package does not change.** It keeps exactly one writer and its 10 allowlist templates.
- **Why the boundary is JSON v1:** most facts are read from the versioned JSON v1 shape, not the internal dataclasses. An internal refactor of `classify` therefore cannot silently change what counts as a change. If `schema_version` (`report.py:620`) is not the version `facts.py` was written for, the tick exits 1 with `[coord-watch facts] unsupported sweep schema <n>`.

## Facts and fingerprint

<!-- Source: Base (original), Section 3 "What goes into the facts" and Section 4 "When it is sent" - modified per Changes #3, #4, #5 -->

The fingerprint is sha256 of the facts written as sorted-key JSON.

### Included

From the JSON v1 object (keys listed in `report.py:619-695`), behind the schema gate:

- `orca_available`.
- From `sources`: `(name, health)`. The coverage text is normalized to a health value, because for `ccsession orca-tabs` it embeds a count (`f"{len(tab_map)} entries"`, `probes.py:1373-1378`). `unscanned` and `unknown` are kept as they are; any other coverage text counts as `read`.
- Per `row_id`: `class`, `waiting_kind`, `rule`, `policy`, `person_started`, `safe_to_close.terminal` and `.worktree`.
- Per worktree: `path`, `status_read`, `frozen`, `removable`, and `packages[(id, location, state)]`.
- From `summary`: `bound_reached` and `total_is_lower_bound`.

Contract facts, read from the in-process `SweepResult` beside the JSON part:

- Per `orca:` row that has a contract: `path`, `worker_status`, and the `blocked_question`, `reason`, `report_path` and `command` values of its `ContractRecord` (`src/superclaude/cli/sweep/models.py:115-125`). The record is reached through `SessionRow.contract` (`models.py:156`); the collector holds them as `SweepInput.contracts` (`models.py:239`).
- These fields are not in JSON v1: `to_json` has no contract key (`report.py:613-695`). The schema gate stays on the JSON part only.

### Excluded

Each of these changes on every tick, is free text, or flips with normal worker edits:

- `observed_at`, `collected.*` and `window`.
- `sources[].age_seconds`, the raw `sources[].coverage` text, and `sources[].unscanned`, which can hold timing text such as "timeout after…" (`probes.py:282`).
- `rows[].evidence` and `rows[].notes`. Idle rows append "last_activity from …" to their evidence (`src/superclaude/cli/sweep/classify.py:958-959`).
- `safe_to_close.reason`, `removable_reason`, `report_path` and `summary.visible/historical/total`.
- Worktree dirtiness: `uncommitted`, `unpushed` and `dev_tasks_unsaved`. `uncommitted` is `bool(changed)` and `dev_tasks_unsaved` follows the changed paths (`probes.py:937-951`; the fields are `bool | None` at `models.py:199-201`). They flip at each worker's first edit and commit.

**Row ids are stable.** They are `orca:<dispatch>` or `transcript:<session id>` (`classify.py:903, 933`).

### Decision key

- The key is `"<row_id>|<waiting_kind>|<rule>"`, taken from rows whose `class` is `"waiting on a person"` (`models.py:50-51`).
- A key absent from `decisions_seen` is new and causes a wake.
- A key is dropped once its row has left the waiting class for 2 ticks in a row. A worker blocked again after an answer is then a new decision, but a one-tick read failure is not.

### Quiet and wake kinds

`diff(baseline, current)` names the kind of each change. `WAKE_RULES` marks each kind `wake` or `quiet`. Adding a new kind later is one row in `WAKE_RULES`.

Wake kinds:

- `new_decision`;
- `class_changed` on an `orca:` row;
- `row_added` / `row_removed` on an `orca:` row;
- `contract_changed` on an `orca:` row (a contract change is a semantic change, `WORKER-CONTRACT.md:114`);
- `source_health` changed (the observer degraded or recovered);
- `worktree_frozen` flipped.

Quiet kinds (recorded, never a wake):

- transcript-row churn (person sessions, which are never messaged, `WORKER-CONTRACT.md:290`);
- `status_read`, `removable` and `packages` changes on a worktree, unless `frozen` flips;
- `summary` field changes.

An Orca outage is not a change kind. It is handled as the `orca_down` outcome (see "Delivery and health").

Whether a quiet-only change moves the baseline is not settled by the debate (INV-003, MEDIUM, open).

### Debounce

Moves into or out of `could not determine` are debounced. They wake only after the new class has held for 2 ticks (the `debounce` field). Budget cuts can force rows to `could not determine` (`classify.py:358-366`), and one cut tick should not wake anyone.

## State

<!-- Source: Variant 2, Section 4 (path) - merged per Change #2; Variant 3 "State schema and integrity" - merged per Change #7; Base (original), Section 3 (shape, atomic write) -->

### Path

- Folder: `<root>/.dev/sweeps/watch/`, mode 0700.
- Files, each mode 0600: `state.json`, `state.lock`, `cron.lock`, `current-run`, and any `state.bad-<ts>`.
- `.dev/sweeps/` is gitignored (`.gitignore:256`; `git check-ignore` matched it). Writing a file under `.dev/sweeps/` leaves `git status --porcelain` unchanged (`tests/sweep/test_readonly.py:503-512`). So the state does not show up as a change in the sweep's own worktree read, and it sits under `.dev/` as the issue's test plan assumes (`.dev/issues/757/issue-body.md:73`).

### JSON shape

```json
{
  "schema": "coord-watch/1",
  "root": "/abs/checkout", "run": "run_0123456789ab", "generation": 3,
  "sweep_schema_version": 1, "sequence": 7,
  "baseline": {"fingerprint": "sha256:…", "observed_at": "…Z", "facts": {}},
  "decisions_seen": {"orca:ctx_0123456789ab|a|blocked_contract": "2026-11-24T12:00:00Z"},
  "debounce": {"orca:ctx_…": {"class": "could not determine", "ticks": 1}},
  "pending_event": null,
  "last_wake": {"event_id": "…", "sent_at": "…Z"},
  "last_tick": {"at": "…Z", "outcome": "unchanged|woke|rebased|send_failed|collect_failed|no_run|orca_down|reset"}
}
```

When an event is waiting to be sent, `pending_event` is `{"event_id": "…", "fingerprint": "sha256:…", "facts": {}, "changes": [], "observed_at": "…Z", "created_at": "…Z", "attempts": 1}`.

### Atomic write

`save_state` writes the new state to a temp file in the same folder (`O_CREAT|O_EXCL`, mode 0o600), runs fsync, calls `os.replace` onto `state.json`, then runs fsync on the folder. Unlike `_publish` (`commands.py:182-208`), replacing the old file is intended here. The lock is never taken on the replaceable JSON file.

### Fail-closed validation

The tick refuses a state file that:

- has an unknown field or a missing field;
- has the wrong `schema` version;
- names a different `root`;
- is a symlink, or sits in a folder that is one;
- is over 4 MiB.

Permission errors also fail closed. A refused state is never overwritten in place and never used to send.

### Reset

- A refused state is renamed to `state.bad-<ts>` (its own file, kept for inspection).
- The tick then re-baselines and records `outcome=reset`. `reset` is unhealthy for that tick. Nothing manual is needed.
- A reset is never recorded as a delivery. Any pending event in the bad file is not sent.

### First tick

With no state file, the tick sets the baseline silently. It wakes only if decisions are already outstanding. This is the same rule as a Run re-baseline, and it records `outcome=rebased`.

## Run id

<!-- Source: Base (original), Section 6 risk row "Run id goes stale" - replaced per Change #8 (Variants 1, 2, 3, Rounds 2 and 3) -->

### set-run

- `superclaude coord-watch set-run <id> --root <abs>` is the only writer of `<root>/.dev/sweeps/watch/current-run`.
- It validates the id with `RUN_ID_RE` (`run_[0-9a-f]{12}`, `probes.py:46`; the sweep checks `--run` the same way at `commands.py:87-92`).
- It creates the `watch/` folder with mode 0700 when missing.
- Under the state lock, it writes `{run, binding_generation}` with temp file then rename. Each call writes a new, higher generation.
- The coordinator calls it right after every Run bind or rebind, before its first wait. This is a new coordinator duty, named in WC-16.

### Generation

- The tick reads `current-run` on every tick.
- A missing or invalid id sends nothing and records `outcome=no_run`. Collection cannot run without a Run id under cron (`bind_run`, `probes.py:397-407`).
- A Run in `current-run` that differs from the state's `run`, with no new generation, is unhealthy. It is not re-baselined. This catches a stale `current-run`.

### Rebase

- A new generation re-baselines (INV-001). The tick records a silent baseline with `outcome=rebased`, clears the old decision keys, and wakes only if decisions are already waiting.
- An old pending event is dropped and logged. It is never retargeted to the new Run.
- Residual: a non-decision change made during the rebind gap is folded into the new baseline. The coordinator's own pass at bind covers it.
- Residual: `current-run` holds one id. Workers left in an older Run after a rebind are not watched (INV-021, open).

## The wake

<!-- Source: Base (original), Section 4 - modified per Change #11 (body rules, from Variant 2 Section 5 and R3 INV-023) and the payload fields of the Round 2 consensus -->

### Channel

The Orca Run mailbox only.

- `orca terminal send` is rejected. A3 allows typing only after a probe positively shows an idle, empty prompt (`WORKER-CONTRACT.md:136`), and its input veto forbids typing into a busy session (`:138`). That needs judgment, which cron does not have.
- `SendMessage` is rejected. It is a model tool and cannot run from cron.
- A mailbox message wakes the armed `--wait`. If the coordinator is busy, the message stays in the FIFO batch until it is acked ("A returned Delivery is the whole FIFO batch, replayed until `--ack`", `WORKER-CONTRACT.md:104`).

### Exact argv template

This is the only template in `ALLOWED_WAKE`. It runs with a 10 s timeout and `stdin=DEVNULL`, never through a shell.

```text
<orca> orchestration send --to run:<run> --type status --subject "[coord-watch] <n> change(s): <first change line, cut to 100 chars>" --body "<one line per change, at most 20, sanitized>" --payload '{"source":"coord-watch","version":1,"run":"run_…","event_id":"…","fingerprint":"sha256:…","observed_at":"…Z","changes":[{"kind":"…","row_id":"…"}]}' --json
```

- All of these flags appear in `orca orchestration send --help` (Orca 1.4.245-aidev02, read by the variants).
- The help says "a sender in no Run must use run:<id>".
- `check_wake_argv` rejects any other `--type`, any `@group` or `dispatch:` target, and any `worker_done` or `heartbeat`. The coordinator never synthesizes `worker_done` (`WORKER-CONTRACT.md:109`), and neither does the watcher.

### Subject

Always starts with the fixed prefix `[coord-watch]`. The line-109 rule matches on that prefix.

### Payload

- `source` is `coord-watch`; `version` is 1; `run` is the Run from `current-run`.
- `event_id` is stable for one event. It is built from the Run, the state's `sequence` and the fingerprint, so a change that goes A to B to A is not wrongly suppressed.
- `changes` lists `{kind, row_id}`; `row_id` is null for a change with no row.

### Body rules

- Each line names only the row id, the class change (`old -> new`) and the waiting kind.
- It never quotes contract `blocked_question`, `reason`, `report_path` or `command` values. Those are text the worker writes.
- It never contains a file path or the word "complete". A `status` "naming a report path or saying the work is complete" can set S9 (`WORKER-CONTRACT.md:109`).
- A change with no row (source health, frozen worktree) is named by its kind only.
- At most 20 lines, sanitized.

### One wake per tick

A tick sends at most one wake. It sends one when the diff yields at least one `wake` kind, or when a pending event is retried.

## Delivery and health

<!-- Source: Base (original), Section 4 "Lost-wake recovery" - replaced per Change #9 (Variant 3 event id and pending event, R3 advocate 3 freeze rule); Change #10 inserted (R3 INV-010); Change #12 inserted (Variant 2 Section 6, R3 INV-011) -->

### At least once

- Delivery is at least once, with idempotent handling. It is not exactly once. Local state and Orca cannot commit together.
- The baseline moves forward only after the send exits 0.
- A crash after the send but before the save gives a duplicate, never a loss. The coordinator logs each message ID before it acks (`WORKER-CONTRACT.md:105`) and skips an `event_id` it already recorded as swept.
- The watcher never acks or reads the mailbox. New mail belongs to the coordinator's wait.
- Sampling can miss a change that reverses between two ticks. This is accepted.
- No report is published and no report file is used as confirmation. There is no timed resend.

### Pending event

1. On a difference with no pending event, the tick increments `sequence`, builds the event, and saves it as `pending_event` (atomic write) before it sends.
2. On exit 0, the tick promotes the pending facts to the baseline, clears `pending_event`, and records `outcome=woke`.
3. On a non-zero exit, a timeout, a missing binary or an invalid receipt, the pending event stays and `outcome=send_failed`. The next tick retries it first, with the same `event_id`.
4. A tick with a pending event still collects (INV-004), so its outcome stays current.
5. **Frozen once attempted.** After its first send attempt, a pending event's payload never changes. A new difference seen meanwhile is not merged into it. It becomes the next event, found by the diff after the pending one is delivered and promoted.

### orca_down

- When `orca_available` is false, the tick does not diff. Without this rule, every `orca:` row would vanish rather than move to `could not determine` (`probes.py:1355-1358,1390`), and decisions would wake again as new once Orca returned.
- The tick keeps the baseline and the decision keys, and records `outcome=orca_down`, which is unhealthy.
- No wake can be sent then, since the send also needs Orca. A pending event stays for a later tick.

### Health predicate

The watcher is healthy only when all of these hold:

- the state's `run` and `generation` match `current-run`;
- `last_tick.at` is at most 15 minutes old;
- `last_tick.outcome` is in {`unchanged`, `woke`, `rebased`};
- no pending event is older than about 300 s (one tick).

Every other outcome is unhealthy, including `send_failed`, `collect_failed`, `no_run`, `orca_down`, `reset`, and any outcome added later.

### status exit code

- `superclaude coord-watch status --run <id>` reads the state and `current-run` only. It exits 0 when healthy and 1 otherwise, so the coordinator reads one exit code.
- The coordinator checks it at its 300000 ms timeouts, so the real detection bound for a stopped watcher is 15 to 20 minutes.

## Contract wording

<!-- Source: Base (original), Section 5 - WC-16 replaced per Change #13; line-109 rule replaced per Change #14; "The sweep." append kept from Base -->

All edits are in `src/superclaude/core/WORKER-CONTRACT.md`, a synced core file.

### WC-16 (line 290)

Replace the span from "On every coordinator wake or wait timeout, …" through "…Phase 1 adds this duty, not a scheduler." with:

> On every coordinator wake or wait timeout, at most once every 5 minutes, the coordinator runs "The sweep." under `### Liveness supervision` unchanged. In the same pass it runs `/sc:sweep` and reads its report before it acts, but only on a `[coord-watch]` wake, on a wake that delivered any message other than `heartbeat`, or on a wait timeout while the coord-watch scheduler is unhealthy. A healthy wait timeout that delivered nothing, and a wake that delivered only `heartbeat` messages, run no `/sc:sweep` and print nothing. `/sc:sweep` is an added read: it does not replace that sweep, it is not a second pass, and it does not update heartbeat records or run the `worktree ps --agent-wait` listing. Its own reads are not L1 probes and do not count against the L1 cap; the coordinator's own L1 probes stay limited to workers a trigger fired for. Change detection between passes belongs to the coord-watch scheduler, not the session: one cron entry runs `superclaude coord-watch tick` every 5 minutes with no model, and sends one `status` message to `run:<id>` whose subject starts `[coord-watch]` only when the observation changed or a decision is outstanding for the first time. The coordinator's wait is the one under **The wait.**, with `status` in `--types` and a timeout of no more than 300000 ms. Right after it binds or rebinds a Run, before its first wait, the coordinator runs `superclaude coord-watch set-run <id>`; a new binding re-baselines the scheduler. A `[coord-watch]` wake that arrives inside the 5-minute cap is deferred, not dropped: its run-notes line records `deferred <event_id>` before the batch is acked, the first pass the cap allows runs `/sc:sweep` first and then records `swept <event_id>`, and a wait timeout with a `deferred` line that has no matching `swept` line is not empty. On each wait timeout the coordinator runs `superclaude coord-watch status --run <id>`; when it exits 1 the scheduler is unhealthy, the coordinator tells the person once, and it runs `/sc:sweep` on each timeout until `status` exits 0 again.

The rest of WC-16 stays as it is. The phrases pinned by `tests/skills/test_worker_contract.py:171-173` survive: "On every coordinator wake" (in the new text), "it is never posted" and "It never stops watching on its own" (in the untouched sentences).

### The wait sentence

The sentence inside the WC-16 text above is the wait rule: "The coordinator's wait is the one under **The wait.**, with `status` in `--types` and a timeout of no more than 300000 ms." The wait command at line 102 itself does not change. The owner's own wait command, which differs, is an owner decision (INV-008).

### Liveness supervision, per-type rule (line 109)

In "Per type: `heartbeat` updates …; a `status` carrying an ack line goes to the ack rules below, one naming a report path …", insert this before "a `status` carrying an ack line":

> a `status` whose subject starts `[coord-watch]` is a scheduler wake and is handled before the ack and S9 clauses that follow: the coordinator checks that its payload names `source` `coord-watch`, a known `version`, the current Run and an `event_id`; one that fails a check, including one naming another Run, is logged and shown to the person, never applied; a valid one is logged and starts the WC-16 pass with `/sc:sweep`, or is recorded `deferred <event_id>` when the 5-minute cap applies; it is never an ack, a completion, a stall proof or proof of any worker's state;

### "The sweep." (line 111)

Append:

> This sweep stays in the session: it keeps the coordinator's own heartbeat records, which the coord-watch scheduler never reads or writes.

### Other places

`docs/designs/orchestrator-mode.md:686` carries the same WC-16 paragraph, including "Phase 1 adds this duty, not a scheduler." Update it to match, or mark it historical. A grep found no other copy outside `.dev/`.

## Tests

<!-- Source: Base (original), Section 7 - modified per Change #9 (report confirmation tests removed) and extended per Change #16 -->

All in `tests/sweep/`, to reuse `conftest.py`'s autouse `no_subprocess`, `sweep_root`, `patch_orca` and `patch_git`.

- **`test_coord_watch_facts.py`**
  - Perturbing each excluded key leaves the fingerprint unchanged (parametrized), including worktree dirtiness and a coverage text of `<n> entries`.
  - Each included key changes it, including each contract field.
  - `diff` names the kind of change.
  - A quiet-only change (transcript churn, a package change) does not wake.
  - An unknown `schema_version` raises.
- **`test_coord_watch_tick.py`** (`wake.send_wake` patched with a recorder)
  - Two unchanged ticks give 0 wakes, empty stdout, no new report file in `.dev/sweeps/`, and `outcome=unchanged`.
  - A first-time decision gives exactly 1 wake, and the same decision on the next tick gives 0.
  - A decision that leaves for 2 ticks and comes back gives 1 new wake.
  - A failed send keeps the baseline, and the next tick resends the same `event_id`.
  - **Frozen pending payload:** a new difference while an event is pending does not change the retried payload; it goes out as the next event after the first is delivered.
  - `could not determine` wakes only on its second tick.
  - A held lock exits 0 with nothing written.
  - **Rebase on Run switch:** `set-run` with a new generation gives `rebased`, then `unchanged`; 0 sends when nothing waits, exactly 1 send when one decision waits. A Run mismatch with no new generation is unhealthy.
  - **Unhealthy outcomes:** three failing sends make `status` exit 1; a `woke` state with a pending event older than about 300 s makes `status` exit 1; `no_run`, `orca_down` and `reset` make it exit 1.
  - **State reset:** an unknown field, a wrong version, a symlink and an over-4-MiB file each lead to a `state.bad-<ts>` file, `outcome=reset`, and no send of the old pending event.
  - **`orca_down`:** with Orca unavailable, 0 sends, baseline and decision keys kept; when Orca returns, still-outstanding decisions do not wake again.
- **`test_coord_watch_readonly.py`**
  - The `snapshot`/`diff` helpers (`test_readonly.py:195-223`; lift them into `conftest.py` if importing them across files fails) show that only files in `.dev/sweeps/watch/` changed.
  - Every Orca argv passes `probes.check_orca_argv`, except exactly one `ALLOWED_WAKE` argv on a wake tick.
  - `check_wake_argv` rejects `worker_done`, `@all` and `dispatch:` targets.
  - The wake body never contains a path, the word "complete", or a contract value.
- **`test_coord_watch_boundaries.py`**
  - An AST scan finds no `coord_watch` import in `superclaude.cli.sweep`.
  - `probes.ALLOWED_ORCA` equals the pinned 10-tuple.
  - In `coord_watch`, only `state.py` writes and only `wake.send_wake` starts a process.
  - `superclaude coord-watch --help` exits 0, and the package import is lazy (pattern of `tests/sweep/test_cli_registration.py:48-69`).
- **`tests/skills/test_worker_contract.py`:** add WC-16 phrases "`[coord-watch]`", "deferred, not dropped", "re-baselines", "unhealthy" and "`status` in `--types`", and assert that "Phase 1 adds this duty, not a scheduler" is gone. **Deferred then swept** is pinned here as text; the model's behaviour is checked only by the live gate.
- **Live gate (D-2, owner-gated, before any build).** One headless send from cron to a scratch Run must wake `check --wait`, run with the wait the coordinator really uses. A `[coord-watch]` wake sent less than 5 minutes after a pass must show `deferred <event_id>` then `swept <event_id>` in the notes within 10 minutes. No live send was made for this brief.

Gates: `uv run pytest tests/sweep/`, `make test`, `make lint`, `make verify-sync`.

## Risks and mitigations

<!-- Source: Base (original), Section 6 - modified per Changes #8, #10, #12, #13, #17, #18 -->

| Risk | Mitigation |
|---|---|
| The watcher dies silently, or looks fresh while failing, and decisions are never surfaced | The closed health predicate and `coord-watch status` exit code, checked on every wait timeout; unhealthy means `/sc:sweep` on each timeout |
| A one-tick source failure wakes the coordinator twice | The 2-tick debounce for `could not determine`; `source_health` wakes once per flip |
| Run id goes stale after a new Run (#755) | `set-run` writes a new generation; a new generation re-baselines; a mismatch with no new generation is unhealthy; a missing or invalid id records `no_run` |
| An Orca outage erases rows and later re-wakes old decisions | The `orca_down` outcome: no diff, baseline and keys kept |
| A corrupt state file blocks every tick | Rename to `state.bad-<ts>` and re-baseline with `outcome=reset` |
| A wake inside the 5-minute cap is dropped | "Deferred, not dropped", with `deferred` and `swept` notes lines |
| A duplicate wake repeats work | Stable `event_id`; the coordinator skips an id already recorded as swept |
| A change to the sweep JSON shape silently breaks the diff | The schema-version gate in `facts.py`, plus a test that pins the fact keys against `to_json` |
| A second writer creeps into the sweep package | The boundary tests |
| A hand-added crontab line is lost at boot | Install through the managed path or a gated dispatcher step (owner decision D-1) |
| A gated dispatcher step starves the issue watcher | The step must not hold `/home/coder/.aidev/issue-watch.lock` for up to 120 s, and must run every 5 minutes, not every minute |
| Orca rejects a send from a process with no terminal or Run | The D-2 live gate comes first. If it fails, stop and escalate; never fall back to typing into the terminal |
| Wait-timeout and heartbeat turns still cost model turns | Disclosed, not removed (see "What this does not remove") |

## What this does not remove

<!-- Source: R3 advocates 2 and 3 (INV-028, INV-029) - inserted per Change #17; Base (original), Section 6 last risk row moved here -->

The PR must say all of this. It must not claim the coordinator is free when idle.

- **Watcher ticks use no model. The retained coordinator timeout loop does.**
- **Idle timeout turns.** About 12 silent turns an hour at 300000 ms. Each one still runs "The sweep." (`WORKER-CONTRACT.md:111`: one `worker-list`, one `worktree ps --agent-wait`, one `stat` per contract) plus the health check and the re-arm. The re-arm is out of scope (`issue-body.md:34`, `WORKER-CONTRACT.md:290`).
- **Heartbeat turns.** `heartbeat` stays in the wait (`WORKER-CONTRACT.md:102`), because the liveness states depend on it. About one silent turn per heartbeat batch. After three empty waits, another `worker-list` runs (`WORKER-CONTRACT.md:108`).
- **The in-session prompt.** The owner's recurring CronCreate prompt lives outside the repo, so this change cannot stop it. Narrowed, it still costs about 6 turns an hour.
- **Reading of criterion 1.** "Tick" in criterion 1 (`issue-body.md:26`) means the scheduled check, the outside task. That tick spends no model tokens. Criterion 1 as the issue states it is met only if the owner retires the in-session prompt (INV-027).

## Owner decisions

<!-- Source: Debate transcript Round 3 table and Convergence Assessment; R3 advocates 1, 2, 3 - inserted per Change #15 -->

None of these is decided in this brief. Each stays open until the owner answers in chat.

1. **Install path (D-1).** The managed crontab template (like `aidev02-issue-watch`), or a gated step in the issue-watch dispatcher. Coder issues 515 and 516 in the owner's memory touch this.
2. **The owner's wait command (INV-008).** The memory command (`coordinator-never-stop-polling.md:15`) is `check --run <run> --wait --types worker_done,escalation,question --timeout-ms 3600000`. It leaves out `status`, so a `[coord-watch]` wake sits in the FIFO until another wake, up to an hour. Option: replace it with the line-102 wait word for word.
3. **The in-session recurring prompt (INV-027).** Option (a): retire it; its `ListAgents`, PR check and `notify_when_idle` duties then lapse or move to a later model-free check. Only (a) meets criterion 1 as stated. Option (b): narrow it to those three duties, printing nothing when nothing is new; about 6 turns an hour remain. If the owner chooses, WC-16 can add a sentence such as "An in-session recurring prompt never runs `/sc:sweep` or prints a report while the watcher is healthy." The base variant's "The coordinator keeps no recurring in-session prompt for this pass." is held back here for the same reason.
4. **Accepted idle cost (INV-028, INV-029).** Accept about 12 silent turns an hour plus heartbeat turns, or order the liveness follow-up below.
5. **Live send gate (D-2).** Authorize one live headless send from cron to a scratch Run, and the deferred-then-swept check, before any build.

## UNVERIFIED

<!-- Source: Base (original), Section 8 - modified per Changes #2, #8, #9 (resolved items removed) and merged with Variant 2 Section 10 and Variant 3 UNVERIFIED gates -->

- UNVERIFIED: an `orchestration send --to run:<id>` from a cron process with no terminal and no Run binding is accepted, and it wakes the coordinator's `check --wait` on that Run's inbox (D-2).
- UNVERIFIED: `check --wait` returns at once when an unacked Delivery is already waiting.
- UNVERIFIED: `orca-ide` accepts `orchestration send` exactly as the shim does, and reaches the Orca runtime from cron's environment.
- UNVERIFIED: the runtime socket or authentication environment that a headless send needs beyond `ORCA_CLI_COMMAND` and PATH.
- UNVERIFIED: the `send --json` reply carries a message id worth storing in `last_wake`.
- UNVERIFIED: `git` is on PATH for the installed line. The managed crontab sets `PATH=/home/coder/.local/bin:/usr/local/bin:/usr/bin:/bin` above its first block (`crontab -l`); whether the chosen install path keeps that line in effect is not checked.
- UNVERIFIED: `rows[].notes` never holds text that changes on every tick (they are left out of the fingerprint anyway).
- UNVERIFIED: the brief's `CronCreate` facts (session-only, 30-day expiry). `orca_worktree.py:890` holds only the name in an allowlist.
- UNVERIFIED: the exact text of the current 10-minute in-session prompt. It is not in the repo.
- UNVERIFIED: `--timeout-ms 3600000` is accepted by Orca. It appears only in the owner's memory.
- UNVERIFIED: the model follows the contract text (deferred, swept, health check). The live gate samples it once; nothing enforces it mechanically.
- UNVERIFIED: the 4 MiB state limit, the 300 s pending age and the 120 s outer timeout are starting values, not measured ones.
- UNVERIFIED: the names `coord-watch`, `set-run`, `watch/` and the event id form are proposals.

## Follow-ups

<!-- Source: Variant 2, Section 6 (C-010) and R3 advocate 2 (INV-029) - listed per Changes #15 and #17; Rejected alternative C-010 kept as follow-up per refactor-plan "Changes NOT Being Made" -->

1. **A 3600000 ms wait while idle.** The coordinator might wait with `--timeout-ms 3600000` while `worker-list` shows no unsettled Dispatch and the watcher is healthy, and return to 300000 at the first dispatch. The contract calls its times starting values a brief may override (`WORKER-CONTRACT.md:98`). The follow-up must state its failure-detection bound: today a stopped watcher is detected in 15 to 20 minutes, and under a 3600000 ms wait the unhealthy fallback and the deferral would run only once an hour.
2. **Moving liveness reads outside.** Have the watcher collect the reads of "The sweep." so that pass runs only on a wake, and only then lengthen the wait. This needs a separately approved change.
