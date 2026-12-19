# Variant 1 (architect): `coord-watch`, a model-free change detector beside the sweep

Persona: architect. Priority: clear module boundaries, one writer per package, and seams that a later change can extend without touching the sweep. All citations were re-read for this variant at HEAD 0dd726d18.

## 1. What runs outside the session

- **Scheduler:** one user crontab line (`/usr/bin/crontab` and `/usr/bin/flock` exist on this host). It is not `CronCreate`. The brief says `CronCreate` is session-only and run by a model. I did not re-read `orca_worktree.py:890`, so that claim comes from the brief.
- **Interval:** `*/5 * * * *`. Five minutes matches WC-16's "at most once every 5 minutes" (WORKER-CONTRACT.md:290) and the coordinator's 300000 ms wait (WORKER-CONTRACT.md:102). One collection is capped at 90 s by `Budget(total_s=90.0)` (probes.py:130), well inside one tick.
- **Overlap skip:** the same two layers the issue watcher uses. `flock -n` on the cron line (the pattern is noted at dispatch.py:449-451), plus an in-process `fcntl.flock(LOCK_EX|LOCK_NB)` taken on the same lock file and copied from `loop_lock` (dispatch.py:152-171). A tick that finds the lock held exits 0 and does nothing.
- **Cron has no PATH.** `probes._orca` runs `orca_binary()`, which is `$ORCA_CLI_COMMAND` or a bare `orca-ide` (probes.py:214-216). The cron line must therefore set `ORCA_CLI_COMMAND` to an absolute path, in the same way `run-all` takes `--orca` because "cron has no PATH" (issue_watch/cli.py:462).

```cron
*/5 * * * * ORCA_CLI_COMMAND=/home/coder/.local/bin/orca-ide /usr/bin/flock -n /home/coder/.local/state/superclaude/coord-watch/<key>.lock /usr/local/bin/superclaude coord-watch tick --root /home/coder/workspaces/worktrees/IronClaude/Coordinator --run-file /home/coder/.local/state/superclaude/coord-watch/<key>.run
```

`superclaude coord-watch print-cron --root <abs>` prints this line with `<key>` filled in. It never edits the crontab.

## 2. Module and command layout

The watcher gets a new sibling package, `src/superclaude/cli/coord_watch/`. It is not a `sweep watch` subcommand. The sweep's docstring says `_publish` is "the only function in the package that writes" (commands.py:3-8). Its Orca allowlist holds 10 read templates (probes.py:49-60), and test_readonly.py:448-466 checks every Orca call against that allowlist. A wake is an Orca write, so it cannot live inside that package.

| Module | Role | Writes / processes |
|---|---|---|
| `__init__.py` | lazy `coord_watch_group`, copied from `sweep/__init__.py` | none |
| `commands.py` | click group `coord-watch`: `tick`, `status` (read-only print of the state file), `print-cron` | none itself |
| `facts.py` | pure: JSON v1 dict to facts, `fingerprint()`, `diff()`, the `WAKE_RULES` table | none |
| `state.py` | `load_state`, `save_state` | **the only writing function in the package** |
| `wake.py` | `ALLOWED_WAKE` (one argv template), `check_wake_argv`, `send_wake` | **the only process start in the package** |

- **Registration:** `main.add_command(coord_watch_group, name="coord-watch")`, placed after the sweep registration (main.py:585-587).
- **Import direction is one way.** `coord_watch` imports these public sweep names: `probes.collect`, `probes.Budget`, `probes.RUN_ID_RE`, `classify.classify_all`, `report.to_json`, `models.SweepContext` and `models.JSON_SCHEMA_VERSION`. The sweep never imports `coord_watch`.
- **The tick never calls `_publish`.** It calls `to_json(result, ctx, "")`. The `report_path` argument is a plain string (report.py:613-615) and is left out of the fingerprint.
- **The sweep package does not change.** It keeps exactly one writer and its 10 allowlist templates.
- **Why the boundary is JSON v1:** the diff reads the versioned JSON v1 shape, not the internal dataclasses. An internal refactor of `classify` therefore cannot silently change what counts as a change. If `schema_version` (report.py:620) is not the version `facts.py` was written for, the tick exits 1 with `[coord-watch facts] unsupported sweep schema <n>`.

## 3. The state file

- **Path:** `${XDG_STATE_HOME:-~/.local/state}/superclaude/coord-watch/<key>.json`, where `<key>` is the first 12 hex characters of sha256 of the resolved `--root`. The lock is `<key>.lock`, and the optional Run file is `<key>.run`.
- **This deviates from the issue.** The issue's test plan assumes the state lives under `.dev/` (issue-body.md:73). This variant keeps it outside the checkout, for two reasons:
  - The sweep reads each checkout's git status into `worktrees[].uncommitted` (report.py:662-668). A state file inside the checkout that git does not ignore would create its own "change" on every tick. Only `.dev/sweeps/` is shown to be ignored (test_readonly.py:503-506).
  - The location matches the issue watcher's state directory, `~/.local/state/superclaude` (issue_watch/generate.py:42).

```json
{
  "schema": "coord-watch/1",
  "root": "/abs/checkout", "run": "run_0123456789ab", "sweep_schema_version": 1,
  "baseline": {"fingerprint": "sha256:…", "observed_at": "…Z", "facts": {}},
  "decisions_seen": {"orca:ctx_0123456789ab|a|blocked_contract": "2026-11-24T12:00:00Z"},
  "pending": {"orca:ctx_…": {"class": "could not determine", "ticks": 1}},
  "last_wake": {"fingerprint": "sha256:…", "sent_at": "…Z", "attempts": 1, "confirmed_at": null, "unconfirmed": false},
  "last_tick": {"at": "…Z", "outcome": "unchanged|woke|send_failed|collect_failed|locked"}
}
```

**What goes into the facts.** The fingerprint is sha256 of these facts written as sorted-key JSON.

- `orca_available`.
- From `sources`: `(name, coverage)`.
- Per `row_id`: `class`, `waiting_kind`, `rule`, `policy`, `person_started`, `safe_to_close.terminal` and `.worktree`.
- Per worktree: `path`, `status_read`, `uncommitted`, `unpushed`, `dev_tasks_unsaved`, `frozen`, `removable`, and `packages[(id, location, state)]`.
- From `summary`: `bound_reached` and `total_is_lower_bound`.

All of these keys are listed in report.py:619-695.

**What is left out**, because each one changes on every tick or is free text:

- `observed_at`, `collected.*` and `window`;
- `sources[].age_seconds` and `sources[].unscanned`, which can hold timing text such as "timeout after…" (probes.py:282);
- `rows[].evidence` and `rows[].notes`. Idle rows append "last_activity from …" to their evidence (classify.py:958-959);
- `safe_to_close.reason`, `removable_reason`, `report_path` and `summary.visible/historical/total`.

**Row ids are stable.** They are `orca:<dispatch>` or `transcript:<session id>` (classify.py:903, 933).

**First-time outstanding decisions.**

- The key is `"<row_id>|<waiting_kind>|<rule>"`, taken from rows whose `class` is `"waiting on a person"` (models.py:50-51).
- A key absent from `decisions_seen` is new and causes a wake.
- A key is dropped once its row has left the waiting class for 2 ticks in a row. A worker blocked again after an answer is then a new decision, but a one-tick read failure is not.

**Atomic write.** `save_state` writes the new state to a temp file in the same folder (`O_CREAT|O_EXCL`, mode 0o600), runs fsync, calls `os.replace` onto `<key>.json`, then runs fsync on the folder. Unlike `_publish` (commands.py:182-196), replacing the old file is intended here.

## 4. The wake

**Channel: the Orca mailbox only.** `orca terminal send` is rejected for the watcher. A3 allows typing only after a probe positively shows an idle, empty prompt (WORKER-CONTRACT.md:136), and A3 is a coordinator action that needs judgment. `SendMessage` cannot run from cron. A mailbox message wakes the armed `--wait`. If the coordinator is busy, the message stays in the FIFO batch until it is acked (`check --help`: "replays the same Delivery until --ack").

**Exact argv.** This is the only template in `ALLOWED_WAKE`. It runs with a 10 s timeout and `stdin=DEVNULL`.

```text
<orca> orchestration send --to run:<run> --type status --subject "[coord-watch] <n> change(s): <first change, cut to 100 chars>" --body "<one line per change, at most 20, sanitized>" --payload '{"source":"coord-watch","fingerprint":"sha256:…","changes":[{"kind":"…","row_id":"…"}]}' --json
```

- All of these flags appear in `orca orchestration send --help` (Orca 1.4.245-aidev02).
- The help says "a sender in no Run must use run:<id>".
- `check_wake_argv` rejects any other `--type`, any `@group` or `dispatch:` target, and any `worker_done` or `heartbeat` (see the Liveness rule that the coordinator never synthesizes `worker_done`, WORKER-CONTRACT.md:109).

**When it is sent.** A tick sends at most one wake. It sends one when `diff(baseline, current)` yields at least one change of a kind that `WAKE_RULES` marks `wake`:

- `new_decision`;
- `class_changed` on an `orca:` row;
- `row_added` / `row_removed` on an `orca:` row;
- `orca_available` flipped;
- a `source_coverage` change (the observer degraded or recovered);
- `worktree_frozen` flipped.

Some changes are recorded but marked `quiet`. Transcript-row churn (person sessions, which are never messaged, WORKER-CONTRACT.md:290) is quiet. Moves into or out of `could not determine` are debounced: they wake only after the new class has held for 2 ticks (`pending`). Adding a new kind later is one row in `WAKE_RULES`.

**The first tick.** With no state file, the tick sets the baseline silently. It wakes only if decisions are already outstanding.

**Lost-wake recovery (at least once):**

1. The baseline moves forward only after the send exits 0. On a failed send, `last_tick.outcome=send_failed`, the old baseline stays, and the next tick finds the same change again and resends.
2. Confirmation is read with one `os.scandir` of `<root>/.dev/sweeps/`, a read only. A report named `YYYYmmdd-HHMMSS-sweep[-n].md` (UTC stem, commands.py:155, 248) newer than `sent_at` confirms the wake, because the woken coordinator runs `/sc:sweep` (section 5).
3. If nothing confirms it within 15 minutes, the tick resends once with the subject `[coord-watch] repeat`. If that is also unconfirmed, it sets `unconfirmed: true` and stops repeating. The next distinct change still wakes.

## 5. WORKER-CONTRACT.md wording

**WC-16 (line 290).** Replace the span from "On every coordinator wake or wait timeout, …" through "…Phase 1 adds this duty, not a scheduler." with:

> On every coordinator wake or wait timeout, at most once every 5 minutes, the coordinator runs "The sweep." under `### Liveness supervision` unchanged. It runs `/sc:sweep` and reads its report before it acts only on a wake that delivered at least one message, including a coord-watch wake; a wait timeout that delivered nothing runs no `/sc:sweep` and writes nothing to the channel. `/sc:sweep` is an added read: it does not replace that sweep, it is not a second pass, and it does not update heartbeat records or run the `worktree ps --agent-wait` listing. Its own reads are not L1 probes and do not count against the L1 cap; the coordinator's own L1 probes stay limited to workers a trigger fired for. Change detection between passes belongs to the coord-watch scheduler, not the session: one cron entry runs `superclaude coord-watch tick` every 5 minutes with no model, and sends one `status` message to `run:<id>` whose subject starts `[coord-watch]` only when the observation changed or a decision is outstanding for the first time. The coordinator keeps no recurring in-session prompt for this pass. On each wait timeout it reads `last_tick.at` in its coord-watch state file (`~/.local/state/superclaude/coord-watch/`); when that is older than 15 minutes it tells the person once that the scheduler is not running, and runs `/sc:sweep` on each timeout until a newer tick appears.

The rest of WC-16 stays as it is. The sentences pinned by tests/skills/test_worker_contract.py:167-175 survive: "On every coordinator wake", "It never stops watching on its own" and "it is never posted".

**Liveness supervision, per-type rule (line 109).** In "a `status` carrying an ack line goes to the ack rules below, one naming a report path…", insert this before "a `status` carrying an ack line":

> a `status` whose subject starts `[coord-watch]` is a scheduler wake: it is logged and starts the WC-16 pass with `/sc:sweep`, and it is never an ack, a completion, a stall proof or proof of any worker's state;

**"The sweep." (line 111).** Append:

> This sweep stays in the session: it keeps the coordinator's own heartbeat records, which the coord-watch scheduler never reads or writes.

`docs/designs/orchestrator-mode.md:686` also carries the "Phase 1 adds this duty" sentence. Update it to match, or mark it historical.

## 6. Risks and mitigations

| Risk | Mitigation |
|---|---|
| The watcher dies silently and decisions are never surfaced | The `last_tick.at` age check on every wait timeout (WC-16 text above) |
| A one-tick source failure wakes the coordinator twice | The 2-tick debounce for `could not determine`; `source_coverage` wakes once per flip |
| Run id goes stale after a new Run (#755) | `--run-file` is read on every tick; the coordinator writes it when it binds a Run. `--run <id>` stays as the fixed option. A missing or invalid id exits 2, as `_check_run_ids` does (commands.py:87-92) |
| A change to the sweep JSON shape silently breaks the diff | The schema-version gate in `facts.py`, plus a test that pins the fact keys against `to_json` |
| A second writer creeps into the sweep package | The boundary tests in section 7 |
| Wait-timeout turns still cost a model turn | Accepted: the re-arm is out of scope (issue-body.md:34). Those turns now write nothing to the channel |

## 7. Tests (in `tests/sweep/`, to reuse `conftest.py`'s autouse `no_subprocess`, `sweep_root`, `patch_orca` and `patch_git`)

- **`test_coord_watch_facts.py`**
  - Perturbing each excluded key leaves the fingerprint unchanged (parametrized).
  - Each included key changes it.
  - `diff` names the kind of change.
  - Transcript churn is quiet.
  - An unknown `schema_version` raises.
- **`test_coord_watch_tick.py`** (`wake.send_wake` patched with a recorder)
  - Two unchanged ticks give 0 wakes, empty stdout, no new file in `.dev/sweeps/`, and `outcome=unchanged`.
  - A first-time decision gives exactly 1 wake, and the same decision on the next tick gives 0.
  - A decision that leaves for 2 ticks and comes back gives 1 new wake.
  - A failed send keeps the baseline, and the next tick resends once.
  - An unconfirmed wake is repeated once, then stops.
  - `could not determine` wakes only on its second tick.
  - A held lock exits 0 with nothing written.
- **`test_coord_watch_readonly.py`**
  - The `snapshot`/`diff` helpers (test_readonly.py:195-223; lift them into `conftest.py` if importing them across files fails) show that only `<key>.json` and `<key>.lock` changed.
  - Every Orca argv passes `probes.check_orca_argv`, except exactly one `ALLOWED_WAKE` argv on a wake tick.
  - `check_wake_argv` rejects `worker_done`, `@all` and `dispatch:` targets.
- **`test_coord_watch_boundaries.py`**
  - An AST scan finds no `coord_watch` import in `superclaude.cli.sweep`.
  - `probes.ALLOWED_ORCA` equals the pinned 10-tuple.
  - In `coord_watch`, only `state.save_state` writes and only `wake.send_wake` starts a process.
  - `superclaude coord-watch --help` exits 0, and the package import is lazy (pattern of test_cli_registration.py:48-69).
- **`tests/skills/test_worker_contract.py`:** add a WC-16 phrase "`[coord-watch]`".

Gates: `uv run pytest tests/sweep/`, `make test`, `make lint`, `make verify-sync`.

## 8. Could not verify

- UNVERIFIED: an `orchestration send --to run:<id>` from a cron process with no terminal and no Run binding is accepted, and it wakes the coordinator's `check --wait` on that Run's inbox (Q4).
- UNVERIFIED: `orca-ide` accepts `orchestration send` exactly as the `orca` shim does (both are on PATH; only `orca`'s help was read).
- UNVERIFIED: the `send --json` reply carries a message id worth storing in `last_wake`.
- UNVERIFIED: `git` is on cron's default PATH. `probes._git` runs a bare `git` (probes.py:331-332).
- UNVERIFIED: `rows[].notes` never holds text that changes on every tick (they are left out of the fingerprint anyway).
- UNVERIFIED: the brief's `CronCreate` facts (session-only, 30-day expiry); `orca_worktree.py:890` was not read.
- UNVERIFIED: the owner wants a second crontab line rather than a hook in the existing issue-watch dispatcher. The memory index records "cron + one dispatcher, nothing manual", which may favour the hook.
- UNVERIFIED: who writes `<key>.run`. This variant assigns it to the coordinator at Run binding, which adds one coordinator duty not yet in the contract.
- UNVERIFIED: a confirmation by report file can be a false positive when a person runs `/sc:sweep` by hand within the window. This is accepted as best effort.
