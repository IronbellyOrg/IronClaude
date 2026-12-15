# Sweep Engine (issue 1210, Stage 1)

Checked against tag `v6.4.0` (commit `f06c16c61`). `superclaude engine` is one of the 20 top-level command groups at that tag, and the engine has three modules: `sweep`, `asks` and `coord_watch`.

This guide is for maintainers of the sweep (`superclaude sweep`) and the ask net (`superclaude asks`). It records what Stage 1 of the sweep engine built, the four design answers, the module contract, the files the engine writes, the read-only policy of each caller, the order the work was moved in, the documented cron line, the two later cutover steps and the nine follow-ups. The design it follows is the architecture spec of issue 1210; where this guide says "not decided", the owner has not decided it.

Stage 1 changes no behaviour. It adds one package, `src/superclaude/cli/engine/`, moves the shared helpers into it, and puts the sweep and the ask net behind one module contract. Stage 1 itself started nothing. Since 2026-12-14 one host crontab line started `superclaude engine tick --module sweep` (cutover step 1 below, results in the runbook); since 2026-12-15 it is the same line without `--module sweep` (stage two), so the change watcher runs, but it has not seeded and has sent no wake. No coordinator call and no automation change was made.

Stage 2 (issue 1347, which replaces the closed issue 757) is built and, since 2026-12-15, runs on the host tick; the watcher has not seeded yet (its first scan is never complete on this host), so it has sent no wake. It adds the change watcher as the third module, `coord_watch` (`src/superclaude/cli/coord_watch/`), the hand-off of the sweep's scan to it in process (`needs` and `upstream`), the quiet-tick rule of the sweep module and the one wake send. The steps that touch the host are written in the runbook, `docs/developer-guide/sweep-engine-runbook.md`: the X-006 live send check (failed on 2026-12-14 without `--from`; met on its re-run the same day with the send template's fixed `--from coord-watch`), the cron line (stage one installed on 2026-12-14, stage two on 2026-12-15) and the cutover order. Each of them needs its own owner go.

## Contents

1. [The four answers](#the-four-answers)
2. [The module contract](#the-module-contract)
3. [The engine state files](#the-engine-state-files)
4. [Read-only policies, one per caller](#read-only-policies-one-per-caller)
5. [The Stage 1 move order](#the-stage-1-move-order)
6. [The cron line and the two cutover steps](#the-cron-line-and-the-two-cutover-steps)
7. [Schedule sources](#schedule-sources)
8. [Follow-ups FU-1 to FU-9](#follow-ups-fu-1-to-fu-9)
9. [Open items for the owner](#open-items-for-the-owner)

## The four answers

**How one module reads another module's output.** In Stage 1 the ask net keeps starting `superclaude sweep run` as a child process and parsing its JSON (`run_sweep` in `asks/relay.py`). The end state is an in-process hand-off of the sweep payload inside the engine's worker, through the existing `sweep` parameter of `relay.check` and `relay.send`. Reading `latest.json` is rejected for the relay: it does not promise the scope of the relay's own Run. The fields the relay reads are listed in `CONSUMED_FIELDS` in `sweep/contract.py` and pinned by `tests/sweep/test_relay_contract.py`.

**Process model.** One command, `superclaude engine tick --root <checkout>`, meant to run once a minute from cron; no resident process. `engine/schedule.py` holds the non-waiting tick lock and the due rule, and `engine/worker.py` runs the due modules in a child process group with its own deadline. The Orca automation and its precheck (`asks relay --check`) stay as they are in Stage 1.

**The worker's working folder (issue 1330).** The worker starts in `/`, never in the scanned checkout, so a relative program name, a relative `PATH` entry or an empty `PATH` element cannot resolve to a file the checkout planted. The checkout reaches a module only as the absolute `ctx.root`, taken from `--root`. `worker_cwd` in `engine/worker.py` refuses to start when the root is `/` itself, when `/` is not owned by root or the engine user, or when group or others can write it; `engine tick` then exits 1 with one fixed reason on stderr (`root_holds_cwd`, `cwd_not_owned` or `cwd_group_or_other_writable`) and writes nothing. The cleaning of the worker's environment in `_worker_env` stays, because a working folder does not stop an absolute path into the checkout; an absolute startup option into the checkout (`BASH_ENV=/<checkout>/x.sh`, an absolute `--require` in `NODE_OPTIONS`) is that separate concern. A module never passes `cwd=root` to a child, and a test in `tests/engine/test_callsite_inventory.py` fails on any new `cwd=` or `os.chdir` site. The state home is resolved once to an absolute path, and `XDG_STATE_HOME`, `SUPERCLAUDE_RUN_LEDGER` and `SUPERCLAUDE_ASK_LEDGER` are made absolute for the worker (a ledger value that starts with `~` is left for the worker to expand). `/` is an ancestor of every checkout and holds writable folders (`/tmp`, `/var/tmp`, `/dev/shm`), so no module may build a relative name that starts there or spells the checkout's own path. Not supported on the tick path: a state home inside the checkout, a relative `HOME` for anything but engine state, `TMPDIR`, `SSH_*`, `GIT_*`, a relative `XDG_STATE_HOME` for `engine status` run from another folder, and `ORCA_CLI_CWD`. A tick with no Orca identity takes the Run ledger instead of asking Orca which Run it belongs to, so it needs a present, fresh one (run `superclaude sweep ledger` first). That fallback leaves out Runs idle for more than 7 days unless they hold a live worktree or were just added by the hook (see `docs/user-guide/run-ledger.md`).

**Configuration, registration and state location.** Frequency is `ModuleSpec.cadence_s`. Each module declares one frozen `SPEC` in its own package (`sweep/module.py`, `asks/module.py`, `coord_watch/module.py`). `engine/registry.py` holds the tuple `MODULES` of `"module:attr"` strings, in that order, and imports them inside `modules()` only. There is no config file. Engine state lives under `$XDG_STATE_HOME/superclaude/engine/<root-key>/`; the files the modules already own (`asks.json`, `run-ledger.json`) stay where they are.

**Why `issue_watch` does not become a module.** It launches paid agents, which is a write path, while both Stage 1 modules are read-only, and folding it in removes no defect. The engine copies its lock pattern (a non-waiting `flock`) and does not import it.

## The module contract

`engine/contract.py` holds plain frozen dataclasses and a Protocol; there is no base class and no decorator registration.

| Type | What it holds |
|---|---|
| `ModuleSpec` | `name`, `module` (a `"package.module:attr"` string), `trigger` (`engine-tick` or `orca-automation`), `cadence_s`, `timeout_s`, `allowlist`, `needs` (issue 1347: names of earlier `engine-tick` modules whose output it reads in the same tick; empty by default) |
| `Allowlist` | `orca` and `git` templates, with an optional checker for each |
| `ModuleContext` | `now`, `deadline` (a `time.monotonic()` value), `root` (the resolved checkout), `state_dir`, `params`, `upstream` (issue 1347: the `ModuleOutput` of each module in `needs` that ended `success` or `degraded` in this tick; worker memory only, never written to `state.json`). A module never reads the working folder; the checkout is `root`, an absolute path from `--root`. |
| `ModuleOutput` | `ok`, `payload`, `reason`, `exit_code` |
| `Module` (Protocol) | `gather`, `ingest`, `process`, `output`. In Stage 1 `ingest` is the identity for both modules. |

| Module | `trigger` | `cadence_s` | `timeout_s` |
|---|---|---|---|
| `sweep` | `engine-tick` | 300 | 100 |
| `asks` | `orca-automation` | 300 | 120 (today's `net.PRECHECK_TIMEOUT_S`) |
| `coord_watch` | `engine-tick`, `needs` `sweep` | 300 (not used: it is due in each tick where the sweep ran) | 60 |

`engine/registry.py` `validate` rejects a set of tick modules unless each has `timeout_s < cadence_s` and the timeouts plus 30 s fit in 240 s (Stage 1: 100 + 30 = 130; with `coord_watch`: 100 + 60 + 30 = 190). It also rejects a `needs` entry that names the module itself, an unknown module, a module that is not `engine-tick`, or one that comes later in `MODULES`.

**The hand-off (issue 1347).** A module with `needs` is due exactly in a tick where every need was due, and `--module NAME` also runs the modules `NAME` needs. The worker keeps each module's `ModuleOutput` in memory for the rest of the tick and gives it to the dependent as `ctx.upstream`; a dependent whose need did not end `success` or `degraded` is skipped and its record stays as it was. The sweep module puts its parsed scan in `payload["sweep"]`; `coord_watch` reads that and writes nothing under the checkout. The watcher's own data is `watch.json` in its state folder. Its reason tokens, shown by `superclaude engine status`, are `state_invalid`, `send_refused`, `send_uncertain`, `not_seeded` (a first scan that was read but is not complete, so no `watch.json` exists yet), `run_mismatch`, `input_unusable`, `watch_degraded` and `stuck_partial` (a row left unread for 6 scans in a row, so the watcher's coverage has stalled). `run_mismatch` means the coordinator Run named `COORD-<RepoName>` was not found, was ambiguous (two or more), could not be read, or there was no time to look for it (under 30 s of the module's time left), so nothing is sent and no state changes; the payload `detail` says which. The watcher finds that Run itself, with `orchestration run-list --json` and `git -C <root> remote get-url origin` (`target.py`, once per tick that has a usable scan), so the number of Runs in the scan no longer matters; the lookup also finds a coordinator Run that has been idle for more than 7 days, which the sweep's own ledger fallback would leave out. An unusable scan still ends `input_unusable` before any lookup, and a pending wake is resent to the Run it was first addressed to. A damaged `watch.json` (an unreadable file, an unknown version, or an entry the detector could not read) is left untouched and ends as `state_invalid` until the owner runs the recovery entry of the runbook; a `watch.json.invalid-*` file is renamed to `watch.json.recovered-*` by the first tick that finds a valid state with no recovery bootstrap waiting, so a run that died after the bootstrap was accepted does not leave it behind.

**How an output becomes a status** (applied by `engine/worker.py`): `ok` false, an exception, or an exception past the module's deadline is `failed`; `ok` true with a `reason` is `degraded` and the reason is the `reason_code`; anything else is `success`. Only `success` moves `last_success_at` and `last_complete_scan_at`. A kill writes nothing: the record stays `running` and the next tick marks it `interrupted`. For the sweep module `degraded` means the published payload's `ask_coverage.complete` is not the boolean `true`, or `latest.json` was not written (the owner kept this rule on 2026-12-13, see the open items).

**How the two modules map onto the stages.** The sweep module (`sweep/module.py`) holds the collect, classify, render and publish block that `sweep run` used to hold; `run` calls it and keeps its argument checks, exit codes and the `[sweep <stage>] ...` stderr lines. The asks module (`asks/module.py`) is coarse on purpose: `process` calls `relay.check` whole, because `check` is the safety path and must keep failing open (exit 0 runs the relay agent, exit 1 only when a complete scan found nothing).

**What the sweep module reads and publishes (issues 1142, 1285 and 1347).** These limits matter when a tick says `degraded` or the watcher does not seed:

- **The 7-day cutoff.** With no `--run` and no bound Run (a tick has no Orca identity: `gather` builds its context with `guess_terminal=False`), the sweep takes its Runs from the Run ledger and leaves out a Run whose `last_active_at` is more than 7 days old (`STALE_TASK_DAYS`, `ledger.entry_recent`). A Run that holds a live worktree or was added by the hook stays; an entry with no usable `last_active_at` is dropped only when `stale_open_tasks_only` is true. The report header counts the Runs left out (`commands.py`, the ledger branch; `source_line` in `ledger.py`).
- **Transcript limits.** A transcript up to 4 MiB (`TRANSCRIPT_TAIL`) is read whole. A larger one is read backward in 1 MiB chunks (`TRANSCRIPT_CHUNK`) from its end, stopping at the first chunk that holds a person's reply, at byte 0, or after 32 MiB (`TRANSCRIPT_SCAN_CAP`); the last case records the source as unscanned with the reason `scan cap` (`SCAN_CAP_REASON`). All in `sweep/probes.py`. A transcript cut without a person's reply is `Ask coverage unknown`: its row id goes to `ask_coverage.unknown_rows` and `ask_coverage.complete` is false.
- **`excluded_rows`.** A cut transcript row that is older than the sweep window and that the join rules did not leave unjoined on purpose (`joins.left` in `sweep/classify.py`) is left out of ask coverage: its row id goes to `ask_coverage.excluded_rows`, and neither it nor the scan-cap source of its transcript counts against `complete` (`_ask_coverage` in `sweep/report.py`). It is not an answer and not a clean row: `asks relay` reads `excluded_rows` (`excluded_rows` in `asks/relay.py`) and an open ask of that session gets the resolution `coverage_excluded` and is no longer tracked (`asks/store.py`).
- **The quiet tick.** On the default report folder (`<root>/.dev/sweeps`) a tick whose scan has the same fingerprint (`sweep/contract.py`, `fingerprint`) as the last published pair, where that pair is less than 1800 s old (`QUIET_MAX_AGE_S`) and its report is still on disk, publishes no new pair: it rewrites `latest.json` to name the old report. The trim of old reports in a tick keeps the newest pair whatever its age (`keep_newest`, `_trim_history` in `sweep/commands.py`). The state of this rule is `publish.json` in the module's state folder.

**Commands.** `superclaude engine tick --root <checkout> [--module NAME]` prints one JSON object with `schema_version`, `status` (`skipped_overlap`, `nothing_due` or `ran`), `root` and per module `name`, `status`, `reason_code`, `duration_s`. It exits 0 for those three outcomes (a module's own `failed` is in its record), 2 for a usage error (an unknown module, or `asks`, which is not an `engine-tick` module) and 1 only when the controller itself fails. `superclaude engine status [--root <checkout>] [--json]` writes nothing and takes no lock; it prints per module the trigger, cadence, state record and health. The sweep is unhealthy when its state is absent or unusable, or its `last_complete_scan_at` is absent or older than 600 s; the asks module prints its trigger and no health, because until cutover step 2 the one ask-net health source is the Run-ledger `last_scan_at` (`asks net-status`); `coord_watch` is an `engine-tick` module and prints health like the sweep (`engine/cli.py`, `_status`). The exit codes and the JSON shape are design proposals the owner confirms.

## The engine state files

| File | Single writer | Lock | Notes |
|---|---|---|---|
| `$XDG_STATE_HOME/superclaude/engine/<root-key>/tick.lock` | `engine tick` | `flock`, exclusive and non-blocking, held for the whole tick including while the worker lives | folder 0700, file 0600 |
| `.../engine/<root-key>/<module>/state.json` | `engine tick`, while it holds `tick.lock` | the tick lock | written by `write_atomic` (temporary file, then rename) |
| `$XDG_STATE_HOME/superclaude/asks.json` and `asks.lock` | `asks/store.py` | `locked`, default wait 10 s | unchanged; keeps `SUPERCLAUDE_ASK_LEDGER` |
| the Run ledger (`run-ledger.json` and `run-ledger.lock`) | `sweep/ledger.py` | `locked`, default wait 10 s | unchanged; keeps `SUPERCLAUDE_RUN_LEDGER`; `last_scan_at` is written only by `asks relay` |
| `<root>/.dev/sweeps/latest.json`, `latest.json.bak`, timestamped reports | the sweep's publish code, moved and not changed | exclusive lock on the `latest.json` descriptor, 2 s writer wait; the observer reads under a shared lock | the engine's rename writer is never used for `latest.json`, because an open viewer must keep its inode |

`<root-key>` is the SHA-256 hex digest of the resolved checkout root, so two worktrees never share stamps or the lock. The `state.json` record has `schema_version` (integer 1), `module_id`, `root_key`, `attempt_id`, `started_at`, `finished_at`, `cycle_started_at`, `last_success_at`, `last_complete_scan_at`, `status` (`running`, `success`, `degraded`, `failed`, `interrupted`), `failure_count`, `reason_code` (a bounded token, never raw output) and `last_attempt_was_retry`. An unreadable, non-object or unknown-version file counts as absent.

**Due rule** (`schedule.is_due`): a module is due when its state is absent or unusable, when `cycle_started_at` is in the future, when `now - cycle_started_at >= cadence_s - 30`, or when the last attempt ended `failed`, `degraded` or `interrupted` and was not itself a retry. A failing module therefore gets at most two attempts per 300 s cycle.

## Read-only policies, one per caller

Each caller has its own policy, because a check inside the shared runner `orca_runner` cannot know its caller. The check function and `ArgvRejected` live in `engine/allowlist.py`; a rejection is an `OSError`, so a refused call on the ask path fails open.

| Caller | Policy | Enforced where |
|---|---|---|
| Sweep module | `probes.ALLOWED_ORCA` and `probes.ALLOWED_GIT`, the same objects (`SPEC.allowlist`) | `probes._orca` and `probes._git`, unchanged |
| Ask module, read | `orchestration run-list --json` and `git remote get-url origin` (`ASK_READ_ORCA`, `ASK_READ_GIT` in `asks/policy.py`). `orchestration run-current` is not here; it is reached through `probes.bind_run` and checked by `ALLOWED_ORCA` | `relay.read_runner` for Orca; the git read is checked by the static test only |
| Change watcher (`coord_watch`) | one send and two reads: the `orchestration send ... --from coord-watch --json` shape (`WATCH_SEND`), `orchestration run-list --json` (`WATCH_READ_ORCA`) and `git -C <root> remote get-url origin` (`WATCH_READ_GIT`, the arguments after `git`; the root is an absolute path), all in `coord_watch/policy.py`. `WATCH_ORCA` is the send plus the Orca read, the module's `SPEC.allowlist` | `send_runner` and `read_runner` in `coord_watch/policy.py` for Orca; the git read is checked in `target.py` before it starts and by the static test |
| Ask module, control plane | `automations list --json` and the `automations create` shape of `net.create_args` (`ASK_CONTROL`) | `commands.control_runner` |
| Ask module, send | the `orchestration send ... --type status ... --json` shape of `relay.orca_send` (`ASK_SEND`; subject and body are free text) | `relay.send_runner` |
| `sweep ledger` | `RUN_LEDGER_ORCA` in `sweep/module.py` (`run-list`, `worktree list`, `task-list`, `worker-list`); not part of the sweep read policy | the unchecked `ledger.orca_runner`; the static test only |
| Paid harness (`tests/paid/harness.py`) | none | the unchecked `ledger.orca_runner` |

The tests: `tests/engine/test_allowlist_sweep.py`, `test_allowlist_asks.py`, `test_allowlist_watch.py` and `test_allowlist_isolation.py` (identity, accepted and rejected vectors, isolation); `test_callsite_inventory.py` (every process start and every hand-out of the runner, tied to a policy; it fails on a path outside the table or a send outside the send policy); `test_callsite_static.py` (every literal argv in `asks/*.py` and `sweep/ledger.py`; the only check that sees the git call); `test_zero_invocation.py` (a refused argv starts no process). `sweep ledger --add` makes no Orca call: `add_run` has no runner.

## The Stage 1 move order

Each step was one reviewable change, gated by the whole-tree `uv run pytest` compared with the records of S0, `make lint` and `make verify-sync`. Moves are verbatim, and each re-export in `sweep/ledger.py` and `sweep/probes.py` carries a one-line comment naming FU-5 as its removal step. `ASK_SOURCE_PREFIXES` stays defined in `sweep/report.py` and `sweep/contract.py` re-exports it (the same object), because `tests/sweep/test_classify.py` lets `report.py` import only `models`; the owner accepted this for Task 2.

| Step | Change |
|---|---|
| S0 | No code. Record the collected and failing test ids and the commit sha. |
| S1 | `sweep/contract.py` and `tests/sweep/test_relay_contract.py` with the per-field mutation table (`scope.runs` must fail the test; a payload without `scope.root` is unknown coverage and fails open, issue 1324). |
| S2 | `tests/asks/test_failclosed_sentinels.py`, the constant pins, the `run-current` pin and the paid-harness argv test. |
| S3 | Move `parse_time`, then `iso_utc` and `utc_now`, to `engine/clock.py`. |
| S4 | Move `LockTimeout`, `LOCK_TIMEOUT_SECONDS`, `locked` and `write_atomic` to `engine/state.py`; `ledger.py` keeps a thin `locked` wrapper. |
| S5 | Move `orca_runner`, `orca_binary_path` and `ORCA_TIMEOUT_SECONDS` to `engine/orca.py`. |
| S6 | Point the imports of `asks/store.py`, `asks/relay.py` and `asks/commands.py` at the engine and `sweep.contract`. |
| S7 | Add `engine/contract.py`, `engine/registry.py`, `sweep/module.py` and `asks/module.py`; route `asks relay --check` through the asks module. |
| S8 | Add `engine/schedule.py`, the state record, `engine/worker.py` and `engine/cli.py`; register `engine` in `main.py`. |
| S9 | Add `engine/allowlist.py`, the checked runners and the policies; inventory and zero-invocation tests first with the checks off, then on. |
| S10 | Text only: `commands/sweep.md`, `core/HOW-WE-WORK.md` and its plugin copy, and this guide. |

The size of `engine/` in Stage 1 is recorded in the task results of the implementation package. The plan's limit of 600 counted lines was raised to 1200 by the owner's ruling of 2026-12-11 (`grep -hvE '^\s*(#|$)' src/superclaude/cli/engine/*.py | wc -l`).

**Sequencing with issue 1285 (the ask-coverage plan).** The owner recorded the order on 2026-12-11: the ask-net plan went first (merge commit 68b0ad5cf, pull request 1300) and this plan resumed from that commit.

## The cron line and the two cutover steps

**Installed on the host on 2026-12-15 (stage two; stage one added `--module sweep` from 2026-12-14).** This is the line the engine is built for. It is installed by a person, in the user's crontab, after the owner's go (the host crontab is rewritten at boot, so the line is put back by hand until Coder#634). Cron has no `PATH` and no login environment, so every path is absolute and the Orca command is named in the environment (`probes.orca_binary` reads `$ORCA_CLI_COMMAND`):

```text
* * * * * ORCA_CLI_COMMAND=<absolute path of the Orca CLI> <absolute path of superclaude> engine tick --root <absolute path of the checkout> >> <absolute path of a log file> 2>&1
```

The tick is safe to start every minute: a second tick that finds the lock held prints `skipped_overlap` and exits 0, and a tick with nothing due starts no worker and ends in under a second. `tick` exits 0 for a module that failed, so cron does not mail on every failed attempt.

**Cutover step 1 (FU-4).** Install the line above, so the tick runs the sweep module only. It starts when Stage 1 is merged and the owner says go. It was installed on 2026-12-14 (runbook results table). An identity-less tick uses the Run ledger, and that fallback leaves out Runs idle for more than 7 days unless they hold a live worktree or were just added by the hook (see `docs/user-guide/run-ledger.md`); run `superclaude sweep ledger` first. Now that `coord_watch` is registered, the line of this step carries `--module sweep`; without that option the tick would also run the watcher, which is the later stage two. The exact lines of both stages, the rollback and the install route are in `docs/developer-guide/sweep-engine-runbook.md`; the install is owner gate G2.

**Cutover step 2 (FU-7).** The engine's wake send, the ask net joining the tick, `net.TRIGGER` derived from the asks module, and the Orca automation switched off in the same owner step with its rollback written out. It starts when every step-2 precondition is met, including the live send check (X-006), and the owner says go. It is not installed. The kill-point tests for the ask send are a precondition of this step, not of Stage 1.

Neither step is decided or approved by this guide. Both are marked as later steps for the owner.

## Schedule sources

Three schedule sources existed before the engine, and a fourth rule sits beside them.

1. The sweep interval sentence in `commands/sweep.md` and the coordinator rule text in `core/HOW-WE-WORK.md` now say the interval is set by the engine (`cadence_s`, 300 s, the declared cadence of the tick that the host cron line starts every minute since 2026-12-14) and is shown by `superclaude engine status`.
2. **Exception that stays:** the `*/5 * * * *` trigger literal of the ask automation, `TRIGGER` in `asks/net.py`. It stays pinned by `tests/asks/test_sentinel_pins.py` and is derived from the asks module only at cutover step 2 (FU-7). This is the one remaining schedule source that does not yet read the engine; it is named here and not hidden.
3. **WC-16 is a fourth schedule source that is not repointed.** WC-16 (`~/.claude/WORKER-CONTRACT.md`, changed in issue 1347) says no session schedules the pass and names the ask safety net and the change watcher as the jobs that run outside every session. The watcher runs on the tick (stage two) but has not seeded, so it sends no wake and the coordinator's own rule stays the live one: it reads the sweep report on a wake, at most once every five minutes. A person may still type `/sc:sweep`.

## Follow-ups FU-1 to FU-9

Filing these as GitHub issues waits for the owner. Until then this table is where they are tracked.

| ID | Task | Starts when | Done when |
|---|---|---|---|
| FU-1 | The change watcher as module 3 (issue 757, replaced by issue 1347); the tick runs the sweep once and hands its payload to the watcher in process | Stage 1 is merged | **Built in issue 1347; on the host tick since 2026-12-15, not seeded.** The watcher is a registered module on the tick and reads the sweep payload in process, with its own allowlist and tests; the host cron line has run the tick since 2026-12-14 (with the watcher from 2026-12-15). |
| FU-2 | Publication policy for quiet ticks; check the consumers of `report_path` first (`relay.py` reads it) | FU-1 is merged | **Built in issue 1347; on the host tick since 2026-12-15.** A quiet tick's publication rule is written in the sweep module, and every consumer of `report_path` was checked against it. |
| FU-3 | Split `probes.py` by source when GitHub reads arrive; each new source gets its own allowlist tuple and test | the first GitHub read is approved | each source has its own file, allowlist tuple and test, and `ingest` is a real stage for the sweep |
| FU-4 | Cutover step 1: install the documented cron line; the tick runs the sweep module only | Stage 1 is merged and the owner says go | the line is installed, and `engine status` shows a recent complete scan for the sweep. **Done on 2026-12-14 (owner gate G2, route B): the line is installed by hand and `engine status` showed `sweep` healthy after two ticks. Results and findings are in the runbook.** |
| FU-5 | Remove the re-exports after moving the in-repo importers; narrow the `asks/` import rule | FU-1 is merged | no module imports a moved name from its old place, the re-export comments are gone, and the import-rule test is narrower |
| FU-6 | Helper defects: `locked` waits by default, and `write_atomic` does not sync the folder | Stage 1 is merged | both are fixed with a test each, as separate changes from any move |
| FU-7 | Cutover step 2: the engine wake send, the asks join the tick, `net.TRIGGER` derived, the automation switched off in the same owner step with its rollback written out | every step-2 precondition is met, including the X-006 live check, and the owner says go | the asks run from the tick, the automation is off, and the rollback is tested. The wake send itself is **built in issue 1347, on the host tick since 2026-12-15 but never sent (the watcher has not seeded)** (`coord_watch/send.py`, checked by `WATCH_SEND`); its live check (X-006) failed on 2026-12-14 because the send had no `--from`, which the template now carries; the check has to be re-run. |
| FU-8 | Make `check` and `_resolve_run` fail open on every `Exception` (some exits go from 1 to 0) | the owner says go | no unexpected exception can end `asks relay --check` with exit 1. Item (b) is done (issue 1324): `probes.bind_run` turns the `ValueError` of a refused Orca argv into a `BindingError`, so `check` fails open and `send` fails. The rest remains. |
| FU-9 | Engine-owned read budgets and terminal-read timeouts (issue 757 Phase C); the sweep's reads use `ctx.deadline` through `call_timeout`, and `RUN_LEDGER_ORCA` meets the cursor shape Orca returns | FU-3 is merged, or the coordinator's terminal reads need it | every external call of a module is capped by the time left in the module's deadline. The `RUN_LEDGER_ORCA` cursor clause is done (issue 1324): `ledger._fetch_workers` refuses a cursor outside the policy's shape before it sends it back. Real Orca cursors are not verified live. |

## Open items for the owner

Decisions the design leaves to the owner. Items 1 and 3 are still open; items 2, 4, 5 and 6 are answered or closed (items 5 and 6 with the date).

1. **Switch the ask-net automation back on now, or keep it off until cutover step 2?** It is installed and switched off. Switching on makes the paid agent relay asks every 5 minutes again while the engine is built, at today's cost per run. Keeping it off means no ask is relayed until step 2.
2. **The follow-up candidates (a) to (g): fixed in issue 1324, nothing to file.** Each has a test that failed before the fix. The ask-net automation stays switched off; `engine tick` has run from the host crontab since 2026-12-14 (the sweep alone until 2026-12-15, then the watcher too).
   - (a) A manual `asks relay` from another checkout cannot close a different root's transcript asks: ledger rows keep a `project_key`, and a scan closes only rows whose key it could see. Tests: `test_a_scan_closes_only_rows_whose_project_key_it_could_see` and `test_a_relay_from_another_checkout_cannot_close_this_roots_transcript_ask` in `tests/asks/test_asks.py`.
   - (b) A refused Orca argv no longer escapes `probes.bind_run` as a `ValueError`; it fails open in `check` and fails `send`. Tests: `test_bind_run_fails_open_when_the_orca_argv_is_refused` in `tests/sweep/test_probes_allowlist.py` and `test_a_refused_run_current_argv_fails_open_in_check_and_fails_the_send` in `tests/asks/test_run_discovery.py`.
   - (c) A payload without a usable `scope.root` is unknown coverage. Tests: `test_a_payload_without_a_usable_scope_root_is_unknown_coverage` in `tests/asks/test_asks.py`, and `scope.root` is now `fail-open` in the mutation table of `tests/sweep/test_relay_contract.py`.
   - (d) `check` records `last_scan_at` only when it finds nothing to relay; `send` records it after a complete scan. Test: `test_check_with_a_pending_ask_records_no_scan_time_and_send_then_records_it` in `tests/asks/test_asks.py`.
   - (e) The precheck's time budget now subtracts a start-up allowance (`STARTUP_ALLOWANCE_S`, 10 s) and two lock waits from the 120 s limit, so `CHECK_BUDGET_S` is 90 s. Tests in `tests/asks/test_module_check.py`: `test_the_check_budget_is_the_precheck_limit_less_startup_and_two_lock_waits` and `test_the_deadline_for_the_module_and_the_sweep_timeout_follow_the_startup_budget`.
   - (f) The paid-harness enumerator lists the one spread call `*argv` of `install_real_net` as the automation create argv and fails on any other spread call. Tests: `test_any_other_spread_orca_call_makes_the_enumeration_fail` in `tests/asks/test_sentinel_pins.py` and `test_the_create_argv_the_harness_sends_matches_the_enumerated_one` in `tests/paid/test_harness.py`.
   - (g) `ledger._fetch_workers` checks a `worker-list` cursor against the shape `RUN_LEDGER_ORCA` enforces. Tests in `tests/sweep/test_ledger_input.py` (`test_a_cursor_outside_the_policy_form_fails_before_the_next_call`, `test_the_ledgers_cursor_pattern_is_the_one_the_policy_uses`) and `test_the_ledger_accepts_a_cursor_exactly_when_the_policy_does` in `tests/engine/test_allowlist_sweep.py`. Real Orca cursors are not verified live (FU-9).
3. **Run the live send check (X-006)?** Run once on 2026-12-14 and failed (no `--from`: `no_active_sender_terminal`); the template now has `--from coord-watch`, so it has to be run again after the change is merged. One real status message sent with `orchestration send` from a cron process to a throwaway Run. A pass clears one precondition of cutover step 2. The steps, the exact argv and the pass rule are in `docs/developer-guide/sweep-engine-runbook.md`; running it needs the owner's go (gate G1).
4. **The order with issue 1285.** Recorded by the owner (see the move order above), and listed because the design left it open.
5. **D1, the retry rule: answered.** The owner answered keep on 2026-12-13 (relayed by the coordinator in chat): an engine module gets at most two attempts per cycle (`RETRY_AFTER` and the retry clause of `is_due` in `engine/schedule.py`). No code changed.
6. **D2, a `latest.json` that was not written: answered.** The owner answered keep on 2026-12-13 (relayed by the coordinator in chat): it still counts as `degraded` (`REASON_LATEST` in `sweep/module.py`, set in `SweepModule.output`). No code changed.

Design details still to confirm: the exit codes of `engine tick`, the names `TickBusy`, `is_due`, `ModuleState`, `read_module_state` and `write_module_state`, and the JSON shape of the `engine tick` result. The retry rule per cycle (at most two attempts) and the rule that a `latest.json` that was not written counts as `degraded` are implemented as written, and the owner kept both on 2026-12-13 (items 5 and 6 above).
