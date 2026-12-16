---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-revision5EngineM-20261216-020553
version: "1"
priority: Medium
created_date: "2026-12-16"
---

# Issue 1399, revision 5: run the ask relay as a Sweep Engine tick module and remove the ask-net Orca automation path

Source: ./source.md
Goal: The ask relay runs from the engine tick as the `asks` module (no Claude session, no model, due every 5 minutes with the sweep), nothing in the repository creates the `ironclaude-ask-net` automation any more, an old job that still exists is removed by one idempotent command, and the worker contract, interface document, guides, release-testing documents and tests all say the same.

## Constraints

- This is a delta plan on top of the finished package `TASK-WF-planSource-20261215-190732`: only the ask-net parts change. The `coordinator-standing` verb group, the `/sc:handoff` command and the restart and closure rules stay as they are. The `## Revision 2` section of `./source.md` lists the corrections that win over the earlier text of the source.
- A first draft of most source and test changes is already in the working tree (a direct edit made before the order to plan). Each task starts from the files it names, reads them in full, corrects them to its acceptance criteria and adds what is missing; no task throws the draft away wholesale. Because the draft is part of each task's start snapshot, a reviewer reads the named files in full, not only the increment.
- Edit `src/superclaude/`, `tests/` and the documents named in the tasks only. The `.claude/` copies come from `make sync-dev` and are never staged. Use `uv run` for every Python command. Nothing in this plan stages, commits or pushes.
- No task runs a live Orca call, and no task edits the Coder repository or its script `coordinator-ensure`. The removal command is tested with fakes only. No secret is printed or written.
- Text written into an installed primitive (`src/superclaude/core/WORKER-CONTRACT.md`, commands, skills) names installed paths only, never a `src/superclaude/...` path.
- The paid-run case C5 keeps its own copy of the old create argv (`LEGACY_NET_CREATE` in `tests/paid/harness.py`); a new paid case that drives a live engine tick needs a paid run and the owner's go, and is not built here.
- Two failures in `tests/cli/eval/test_claude_process_adapter.py` ("No module named ruff") fail without this branch and are not caused by it; every other failure is a defect.
- The net-status statement, written once and copied word for word by Task 8, Task 10, Task 11 and Task 12: `superclaude asks net-status` prints one JSON object with the keys `engine_module` ("asks"), `legacy_job` ("present", "absent", or null when the Orca list cannot be read), `enabled` (true when any listed job of the name is enabled, false when every listed job is disabled, null when none is listed or the state is unknown), `last_scan_at`, `lapsed`, and `problem` only when the Orca list cannot be read. It exits 0 only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded that is 600 seconds old or less. It exits 1 for an enabled or unknown-state old job, for a scan older than 10 minutes, for no scan recorded, and for an unreadable list.
- Order of removal, copied by Task 8 and Task 10: the old job is removed with `retire-net` only after the engine build that holds this branch is installed on the host and `superclaude engine status` shows `asks` with trigger `engine-tick` and a recent complete scan; before that, the old job is the only relay.

## Phase 1: The relay source and the removal command

## Task 1: Replace the ask-net job code with the idempotent removal and the status line

Files: `src/superclaude/cli/asks/net.py`, `src/superclaude/cli/asks/policy.py` (the `ASK_CONTROL` part), `src/superclaude/cli/asks/commands.py` (the `retire-net` and `net-status` commands and the comment above `CHECK_BUDGET_S`).

`net.py` keeps `NET_NAME`, `PRECHECK_TIMEOUT_S` (the time budget of the manual `asks relay --check`, read by `commands.CHECK_BUDGET_S`), `STALE_AFTER_S` (600 s), `Runner`, `list_automations`, `find_net`, and holds `retire_net(runner, dry_run)` and `net_status(runner, last_scan, now)`. `create_args`, `install_net`, `migrate_net`, `reuse_state`, `TRIGGER`, `PRECHECK`, `PROMPT`, `MODEL_NOTE`, `MODEL_NOTE_STATUSES` and `NOT_REPORTED_NOTE` do not exist. `retire_net` removes every job named `NET_NAME` with `automations remove <id>`, one call per id; it answers `absent` when none is listed, `would-remove` with the ids on a dry run, `removed` with the ids after a second list shows none left, and `failed` (with a `reason`) for an unreadable list, a row without a usable id, a failed second list, or a job still listed. A job is removed, never switched off. `net_status` and the `net-status` command follow the net-status statement of the Constraints: `net_status` looks at every listed job of the name (not only the first, so a disabled job listed before an enabled one cannot hide it), sets `enabled` and `legacy_job` as the statement says, and sets `problem` when the list cannot be read; the command exits 0 only under the statement's rule, so an unreadable list exits 1. In `policy.py`, `ASK_CONTROL` holds exactly `automations list --json` and `automations remove <id>` with the id pattern `[A-Za-z0-9][A-Za-z0-9_-]{0,127}`, and `policy.py` no longer imports `net`. In `commands.py`, `install-net` is replaced by `retire-net [--dry-run]` (exit 1 only when the result is `failed`), and `relay --check` and `--send` stay as commands a person can run.

Acceptance criteria:
- `net` has none of the removed names (`create_args`, `install_net`, `migrate_net`, `reuse_state`, `TRIGGER`, `PRECHECK`, `PROMPT`, `MODEL_NOTE`) and `commands.asks_group.commands` holds exactly `relay`, `retire-net` and `net-status` (pinned by the tests of Task 6; `uv run pytest tests/asks -q` passes once Task 6 has updated them).
- `retire_net` run twice on a fake Orca with one job removes it on the first run and reports `absent` with no removal call on the second; a fake whose removal fails reports `failed` naming the job ids still listed.
- `net_status` on a fake list of two jobs of the name, a disabled one listed first and an enabled one second, reports `enabled` true, and the `net-status` command exits 1 for it; on an unreadable list it reports `legacy_job` null with `problem` and exits 1 (both rows are added to the exit-code tests by Task 6).
- `ASK_CONTROL.templates` is exactly the list and the removal, and an `automations create` argv, `automations edit` and `automations remove <id> --json` are refused by `check`.
- The dependents `asks/commands.py` (`control_runner`, `retire_net_command`, `net_status_command`), `engine/registry.py` and the callers of `net.STALE_AFTER_S` and `net.NET_NAME` still import and run. The one contract test that reads `net.TRIGGER` and `net.PRECHECK` (`test_contract_names_the_safety_net_job_as_the_installer_defines_it` in `tests/skills/test_worker_contract.py`) is expected to fail from this task until Task 8 rewrites it; it is the only test of its folder allowed to do so.

## Task 2: Give the ask send a sender name, a Run override and a time check

Files: `src/superclaude/cli/asks/policy.py` (`ASK_FROM`, `ASK_SEND`, `ASK_ROOT_GIT`), `src/superclaude/cli/asks/relay.py` (`orca_send`, `_scan`, `send`), `tests/asks/test_asks.py` (the two new relay tests).

A process with no terminal, such as the engine tick, needs `--from` on `orchestration send` (Orca refuses it otherwise: `no_active_sender_terminal`). `policy.ASK_FROM` is the literal `ask-relay`; the `ASK_SEND` template ends `... --body <body> --from ask-relay --json`; `relay.orca_send` builds the same argv with the literal `ask-relay` spelled in its own source (the call-site tests read literals, not imported names). `policy.ASK_ROOT_GIT` is the read `git -C <root> remote get-url origin` with `<root>` an absolute path (`/[^\x00]*`), equal to the template of `coord_watch/policy.py` `WATCH_READ_GIT` (spelled in `asks/policy.py` because `coord_watch/policy.py` imports that file). `relay._scan(sweep, ledger_file, now, run_id=None)` stamps observed asks with `run_id or single_run(payload)`; `relay.send(now, ledger_file, run_ledger_file, sweep, sender, run_id=None, ready=None)` uses `run_id or single_run(payload)` for the pending list and the send target, and when `ready` is given and returns false before a send, that ask is added to `skipped` and left pending (no `begin_relay`, so its delivery state is unchanged). With neither keyword given, `send` behaves as before; `relay_command` in `asks/commands.py` and the existing relay tests keep working. The two new tests are added to `tests/asks/test_asks.py`, one for `run_id` against a scan whose `scope.runs` holds two Runs and one for `ready=lambda: False`; their names contain `send`, so the filter `-k "send or relay"` below selects them.

Acceptance criteria:
- `uv run pytest tests/asks/test_asks.py -q -k "send or relay"` passes: the existing relay tests are unchanged in outcome, `orca_send` puts `--from ask-relay` in the argv it runs, the `run_id` test shows asks are stamped with and sent to the given Run when the scan holds two, and the `ready` test shows the ask is in `skipped`, no send ran and its ledger row is still `open`.
- `check(ASK_SEND, <argv built by orca_send>)` accepts it, and the same argv without `--from`, with another sender name, or with `--from` placed elsewhere is refused.
- `ASK_ROOT_GIT.templates` and `.placeholders` equal those of `coord_watch.policy.WATCH_READ_GIT`.
- The dependents of `relay.send` and `orca_send` (`asks/commands.py` `relay_command`, `tests/lifecycle` through its fake Orca) still work after Task 4 updates the fake.

## Task 3: Make the asks module a Sweep Engine tick module

Depends on: Task 2

Files: `src/superclaude/cli/asks/module.py`; check (and edit only if a check fails) `src/superclaude/cli/engine/registry.py`.

`AsksRelayModule` (the object `MODULE`) runs the work of `asks relay --send` on the tick's own scan. `gather` returns `ctx.upstream["sweep"].payload["sweep"]` (None when absent); `ingest` keeps it only when it is a dict with an `asks` list; `process` returns None for no scan, else finds the coordinator Run with `coord_watch.target.find_coordinator_run(ctx)` (imported inside `process`, because `coord_watch.target` imports `asks.relay`) and returns `Prepared(payload, run_id or None)`; `output` calls `relay.send(ctx.now without microseconds, ledger_file, run_ledger_file, lambda: (payload, ""), run_id=..., ready=...)` where `ready` is true while `call_timeout(ctx, orca.ORCA_TIMEOUT_SECONDS)` is at least `orca.ORCA_TIMEOUT_SECONDS`, and the ledger files come from `ctx.params["ledger_file"]` and `ctx.params["run_ledger_file"]` when given, else `store.store_path(None)` and `run_ledger.ledger_path(None)`. Results: no scan gives `ok=False` with reason `scan_failed`; a `LockTimeout` gives `ok=False` with `lock_timeout`; otherwise `ok=True` with payload counts (`scan`, `relayed`, `failed`, `skipped`) and the reason `run_mismatch` when no Run was found and the scan has no single Run, else `send_failed` when a send failed, else `coverage_unknown` when the scan is not complete, else none. `AsksModule` and `run_check` stay for the manual `--check`. `SPEC` is `name="asks"`, `trigger="engine-tick"`, `cadence_s=300.0`, `timeout_s=45.0`, `needs=("sweep",)`, with `allowlist` built from `ASK_ORCA` (the read of `orchestration run-list --json` plus the send) and `ASK_GIT` (the `remote get-url origin` read plus `ASK_ROOT_GIT`). `engine/registry.py` keeps the order sweep, asks, coord_watch and its `validate` accepts it (`timeout_s < cadence_s`; 100 + 45 + 60 + 30 = 235 s of the 240 s tick budget; the need `sweep` is an earlier engine-tick module).

Acceptance criteria:
- A test calls `registry.validate(registry.modules())`, which raises nothing, and `registry.modules()` returns the names `sweep`, `asks`, `coord_watch` in that order.
- `superclaude engine status --json --root <checkout>` (run by a test through `CliRunner`) lists `asks` with trigger `engine-tick`, a `state` and a `health` entry like the other tick modules.
- A test runs `engine tick --module asks` through `CliRunner` with `worker.run_tick` stubbed (as `tests/engine/test_cli.py` does for its failure case, so no worker, sweep or Orca call starts), shows the command is no longer a usage error, and shows that the sweep also runs by asserting the need closure of the asks module (`_with_needs` in `engine/worker.py` returns `sweep` before `asks`) or the arguments the stub receives.
- The module imports no name outside the list `tests/engine/test_import_boundaries.py` allows once Task 7 adds `superclaude.cli.coord_watch.target` to it, and `superclaude.cli.asks` and `superclaude.cli.coord_watch` still import in either order (no import cycle).
- Dependents that must keep working: `asks/commands.py` imports `module` for `run_check`; `engine/worker.py` loads `MODULE` through `SPEC.module`; `coord_watch/module.py` is unchanged and still runs after `asks`.

## Phase 2: Tests of the new behaviour

## Task 4: Update the lifecycle fake, the job reader and the paid-run harness

Depends on: Task 2

Files: `tests/lifecycle/fake_orca.py`, `tests/lifecycle/jobs.py`, `tests/lifecycle/test_jobs.py`, `tests/paid/harness.py`, `tests/paid/test_harness.py` (the docstring at the create-argv test), `tests/paid/test_terminal_asks_real.py` (the docstring that names `install-net`).

The fake Orca's send template ends `--body <text> --from ask-relay --json`. `jobs.job_from_net_source` returns the two manual relay commands (`superclaude asks relay --check` and `--send`) when `net.py` holds no `PRECHECK` constant, and still reads the constants of an older tree. `harness.py` defines `LEGACY_NET_CREATE` (the last shipped create argv with placeholders for name, workspace, precheck and prompt) and `Suite.install_real_net` builds its argv from it instead of from `net.create_args`; the docstrings that name `install-net` or `net.create_args` say the automation is retired and the case C5 keeps its own copy. This task comes before the asks and engine test tasks because `tests/asks/test_sentinel_pins.py` and `tests/engine/test_callsite_inventory.py` import from `tests/paid/harness.py`.

Acceptance criteria:
- `uv run pytest tests/lifecycle tests/paid -q` passes (paid tests run without spend: they use fakes).
- `tests/lifecycle/test_jobs.py` has a test that the current tree returns the two manual commands and a test that an older tree's `PRECHECK` and `PROMPT` constants are still read.
- `tests/paid/harness.py` defines `LEGACY_NET_CREATE` and does not import `net.create_args`; the starred argv of `install_real_net` is still the only spread `orca.call` of that file.

## Task 5: Add the tests of the engine module

Depends on: Task 3

Files: `tests/asks/test_module_relay.py` (new). It may import the helpers `an_ask`, `payload_of`, `NOW`, `RUN`, `ROOT` from `tests/asks/test_asks.py` and builds the context with `ModuleContext(now, deadline, root, state_dir, params, upstream)` from `superclaude.cli.engine.contract`, with `upstream={"sweep": ModuleOutput(ok=True, payload={"sweep": <scan>}, reason=None, exit_code=0)}`. Patch `superclaude.cli.coord_watch.target.find_coordinator_run` to return a `relay.Discovery` and `relay.orca_runner` to record argv.

Acceptance criteria:
- `uv run pytest tests/asks/test_module_relay.py -q` passes with a test for each of these: a pending ask is sent once to the coordinator Run, its argv carries `--from ask-relay`, and the next tick sends nothing again; a complete scan records `last_scan_at` in the Run ledger file; a lookup that finds no Run falls back to the one Run of the scan and sends; no Run at all sends nothing and ends `degraded` with `run_mismatch`; a refused send ends `degraded` with `send_failed` and the ask is sent on a later tick; an incomplete scan ends `degraded` with `coverage_unknown`; a missing sweep hand-off ends `failed` with `scan_failed`; too little time left (a deadline under 30 s away) skips the send, leaves the ask's ledger row `open` and ends `success` with a `skipped` count above 0 in the payload; a `LockTimeout` from `relay.send` ends `failed` with `lock_timeout`.
- One test runs `engine.worker.run_attempt` for `asks.module.SPEC` with an upstream sweep `ModuleOutput` and the ledger environment variables pointed at temporary files, and shows the state record ends `success` for a delivered ask and `degraded` with the reason code for a refused send.
- The test file starts no process and makes no live Orca call; it fails if `MODULE.output` is changed to skip `ready` or to ignore `run_id`.

## Task 6: Replace the installer tests of the asks package with removal and status tests

Depends on: Task 1, Task 2, Task 4

Files: `tests/asks/test_asks.py`, `tests/asks/test_sentinel_pins.py`, `tests/asks/test_run_discovery.py` (docstring wording only).

In `test_asks.py` the installer, migrate and model sections are replaced by tests of `retire_net`, `net_status`, the `retire-net` and `net-status` commands and the command set; the `orca_send` test also asserts `--from ask-relay`. In `test_sentinel_pins.py` the pins of `net.TRIGGER`, `net.PRECHECK` and the `net.PROMPT` hash are replaced by pins of what stays (`NET_NAME`, `PRECHECK_TIMEOUT_S == 120`, `STALE_AFTER_S == 600`), a test that `net` no longer holds the job definition, and a test that `asks.module.SPEC` is an engine-tick module due every 300 s with `needs` of `sweep`; `create_argv_shape()` reads `LEGACY_NET_CREATE` from `tests/paid/harness.py`. In `tests/asks/test_asks.py` add a static test that reads every `*.py` under `src/superclaude/` and finds no list literal that starts `"automations", "create"` (the product builds no create argv). The docstring of `test_run_discovery.py` is reworded to say the fresh unbound session is a manual `asks relay` run, not the retired automation.

Acceptance criteria:
- `uv run pytest tests/asks -q` passes and contains tests that: run `retire_net` twice (second run `absent`, no removal call), a dry run (`would-remove`, no write call), two jobs of the name (both removed, a job of another name untouched), an unreadable list and a row without an id (`failed`, no write call), a removal that leaves the job listed (`failed` naming the ids); run the `retire-net` command through `commands.orca_runner` so the control policy checks it (exit 0 for `removed`, `absent` and a dry run, exit 1 for `failed`); parametrize the `net-status` exit codes by the net-status statement of the Constraints, one row each for: no old job and a recent scan (0), an enabled old job (1), a disabled old job (0), a disabled job listed before an enabled one (1), a scan 20 minutes old (1), no scan ever recorded (1), and an unreadable Orca list with a recent scan (1, with `problem` in the output).
- The static test fails if a create argv is added under `src/superclaude/`, and the sentinel pins fail if `net.PROMPT`, `net.TRIGGER` or `net.create_args` come back.
- The dependents `tests/engine/test_callsite_inventory.py` and `tests/lifecycle` still collect (they import `tests.asks.test_sentinel_pins.harness_orca_argvs`).

## Task 7: Update the engine tests for the tick module, the policies and the inventory

Depends on: Task 1, Task 3, Task 4

Files: `tests/engine/test_allowlist_asks.py`, `tests/engine/test_allowlist_isolation.py`, `tests/engine/test_callsite_inventory.py`, `tests/engine/test_cli.py`, `tests/engine/test_import_boundaries.py`, `tests/engine/test_registry_modules.py`, `tests/engine/test_zero_invocation.py`.

Each file is changed to the new shapes: the send argv in `test_allowlist_asks.py`, `test_allowlist_isolation.py` and `test_zero_invocation.py` carries `--from ask-relay`; the control tests accept only the list and the removal and refuse an old create shape; `test_allowlist_asks.py` also pins the spec allowlists (`ASK_READ_ORCA` plus `ASK_SEND`; `ASK_READ_GIT` plus `ASK_ROOT_GIT`), that `ASK_ROOT_GIT` equals `WATCH_READ_GIT`, that the sender literal of `orca_send` equals `ASK_FROM`, and that a send with no `--from` or another sender name is refused; `test_callsite_inventory.py` lists `("asks/net.py", "retire_net", "runner", 1)` as the one control call site and `retire_net_command` as the runner reference, and its net-call test runs `retire_net` and `net_status` through the control policy; `test_cli.py` has `asks` as an engine-tick module with a state and health in `status` (JSON and text) and only `nope` as an unknown module for `tick --module`; `test_import_boundaries.py` lists `superclaude.cli.coord_watch.target` as an allowed import of the ask package with the reason; `test_registry_modules.py` pins the new spec (trigger `engine-tick`, cadence 300, timeout 45, needs `sweep`) and the tick budget of 235 s for the three modules.

Acceptance criteria:
- `uv run pytest tests/engine -q` passes.
- Removing `--from ask-relay` from `relay.orca_send`, adding an `automations create` call anywhere in `src/superclaude/cli/asks/`, or removing `needs` from the asks spec each makes at least one of these tests fail.
- The dependents that import these helpers (`tests/engine/callsites.py`, `tests/asks/test_sentinel_pins.py`) still collect.

## Phase 3: The worker contract and the interface document

## Task 8: Rewrite the ask safety net rule of the worker contract and its contract test

Depends on: Task 3

Files: `src/superclaude/core/WORKER-CONTRACT.md` (the paragraph "Ask safety net (issue 980, decision 4)" and its bullets, about lines 154 to 167, including the sentence at line 165 that tells the coordinator to report a lapse and run `install-net`, and any other sentence a search for `ask-net`, `install-net`, `reuse-session` or `session_model` finds there), `tests/skills/test_worker_contract.py` (the `RULE_PHRASES` entries `ask-net-reuse-session` and `ask-net-no-model-loud`, the tuple `_RESTART_RULES` (about lines 7153 to 7162) that indexes those two entries at collection, the three `ask-safety-net` phrases (about lines 372 to 387) that pin the old wording, the `net-status-reads` entry (about lines 389 to 398), and the test `test_contract_names_the_safety_net_job_as_the_installer_defines_it` (about lines 2080 to 2091)).

The contract says: polling of every open worker session for asks is the `asks` module of the Sweep Engine tick, with no Claude session and no model; it is due every 5 minutes with the sweep (cadence 300 s), reads the tick's own scan, finds the coordinator Run named `COORD-<RepoName>`, relays each unrelayed ask once with `orchestration send` named `--from ask-relay`, and records the time of a complete scan in the Run ledger; the delivery limit of 10 minutes stays. The old automation `ironclaude-ask-net` is no longer created by anything. The lapse rule is rewritten to the net-status statement of the Constraints: the coordinator reports a lapse when `superclaude asks net-status` exits 1, and answers each case: an old job that is enabled or of unknown state is listed, so the coordinator reports it to the person and `superclaude asks retire-net` removes it (safe to run again) after the engine build that holds this branch is installed and `superclaude engine status` shows `asks` with trigger `engine-tick` and a recent complete scan (the order-of-removal rule of the Constraints); a scan older than 10 minutes or no scan recorded means the coordinator checks `superclaude engine status` and the host tick, and `retire-net` is not the remedy; an unreadable Orca list is reported and nothing is removed. A missing old job is the normal state and is never a lapse. The tick itself is started by the host cron line, which this branch does not install; `asks relay --check` and `--send` remain commands a person can run. The wording of `--reuse-session`, `--migrate`, `session_model`, the model note and "recurring Orca automation named `ironclaude-ask-net`, run every 5 minutes" is gone. The test edits keep the ident `**Ask safety net (issue 980, decision 4).**` on the line that carries the first phrase of the rewritten entry, edit the `_RESTART_RULES` tuple together with the deleted entries (so collection does not raise `KeyError`), rewrite the `net-status-reads` phrase to the new lapse meaning instead of deleting its key, and pin the module's real values (`asks.module.SPEC.trigger`, `cadence_s`, `needs`, `net.NET_NAME`, `net.STALE_AFTER_S`) and that the contract names no `src/superclaude/` path.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, and the file holds a test that fails if the contract names `--reuse-session`, `--migrate` or `session_model` again, and a test that fails if the contract calls a missing old job a lapse (the rewritten `net-status-reads` phrase pins the new meaning).
- The contract text names `retire-net`, the engine tick, `--from ask-relay`, the 5-minute due interval, the 10-minute delivery limit and the order of removal, and its restart, closure and watcher paragraphs are unchanged (the test of those paragraphs still passes).
- A search of `src/superclaude/core/WORKER-CONTRACT.md` finds no `install-net`, and the sentence at the former line 165 no longer says the job is "missing, disabled".
- `uv run pytest tests/skills tests/recommend tests/engine/test_runbook.py -q` passes (the installed copy of the contract, the routing tests that read the core documents, and the runbook test, which imports from the contract test).

## Task 9: Rewrite the ask-net section of the interface document and its test

Depends on: Task 8

Files: `docs/developer-guide/coordinator-standing-interface.md` (the section "The ask-net job" and the sentence on the open model choice), `tests/cli/test_coordinator_standing_interface_doc.py` (its needles about `session_model` and `--reuse-session`).

The section says what the Coder script and a person need to know: the relay is the `asks` engine module on the tick, there is no ask-net session to find in the Coordinator worktree any more, a leftover tab titled `ironclaude-ask-net automation` is still listed in `extras` by `decide` and is closed by hand or by the restart rules, and `superclaude asks retire-net` removes a job that still exists (after the engine build that holds this branch is installed, as the order-of-removal rule of the Constraints says). The text about the model of a reused session is removed. The test needles are replaced by needles for the new wording; the fixtures in `tests/cli/test_coordinator_standing_decide_*.py` that use a terminal titled `ironclaude-ask-net automation` as an extra stay unchanged. The `--worktree-missing` row of the same document, which correctly says it "cannot be combined with `--worktree-id`", is not touched.

Acceptance criteria:
- `uv run pytest tests/cli/test_coordinator_standing_interface_doc.py tests/cli/test_coordinator_standing_decide_connected.py tests/cli/test_coordinator_standing_decide_match.py -q` passes.
- The document names `retire-net` and the tick, and no longer contains `session_model`, `--reuse-session` or the string "cannot be combined with --reuse-session"; the row for `--worktree-missing` with its "cannot be combined with `--worktree-id`" is still there.

## Phase 4: The guides and the release-testing documents

## Task 10: Update the developer guides for the engine module

Depends on: Task 3

Files: `docs/developer-guide/orchestration-cli-internals.md` (the section about `asks install-net` and `asks net-status`, about lines 63 to 68, and the stale lines 39, 41 and 49), `docs/developer-guide/sweep-engine.md` (the module table row for `asks`; the registry sentence on the tick budget, now 100 + 45 + 60 + 30 = 235 s; the policy table rows "Ask module, read", "Ask module, control plane" and "Ask module, send"; "Process model"; "How the two modules map onto the stages"; "Commands" (`engine tick --module asks` now runs the sweep and the relay); cutover step 2 and follow-up row FU-7; schedule source item 2; open items 1 and 2), `src/superclaude/cli/sweep/report.py` (the string `NO_SCAN_LINE`, lines 106 to 109), `tests/sweep/test_report.py` (read only: it compares against the constant).

`orchestration-cli-internals.md` describes `retire-net` and `net-status` by the net-status statement of the Constraints; line 39 ("installs a timer that keeps doing that"), line 41 (the send argv, now with `--from ask-relay`) and line 49 (`--check` called "the precheck of the timer") are rewritten. `sweep-engine.md` states that the asks module is an engine-tick module that needs the sweep, is due every 5 minutes, sends with `--from ask-relay`, reads the origin with `git -C <root>`, and that cutover step 2 (FU-7) is done by this branch for the ask side: the automation path is removed in code and `retire-net` removes a leftover job after the engine build that holds this branch is installed and `engine status` shows `asks` as `engine-tick` with a recent complete scan (the order-of-removal rule of the Constraints); the wake send of the watcher is unchanged; the live send check X-006 for the ask send is still a precondition the owner runs, and the doc says so. The `*/5 * * * *` literal item of "Schedule sources" is closed (no literal remains). The module table row for `asks` reads trigger `engine-tick`, cadence 300, timeout 45, needs `sweep`. `NO_SCAN_LINE` stops saying "it is not installed" and says the ask relay has not recorded a complete scan or no run ledger exists to hold the time.

Acceptance criteria:
- A search of both guides finds none of these phrases: `install-net`, `--reuse-session`, `session_model`, `net.create_args`, "installs a timer", "precheck of the timer", an "orca-automation" trigger for the asks module; the tables name the new values. Because no test reads these guides, the searches are the check and the task note records each search and its result.
- `uv run pytest tests/engine/test_runbook.py tests/docs tests/sweep/test_report.py -q` passes, and the statement of the 235 s budget equals `registry.TICK_OVERHEAD_S` plus the three `timeout_s` values.
- `src/superclaude/cli/sweep/report.py` no longer contains "it is not installed", and `tests/sweep/test_report.py` still passes.

## Task 11: Update the user guides

Depends on: Task 3

Files: `docs/user-guide/orchestrator-mode.md` (the table row for `superclaude asks`, about line 15, and the bullets "The safety net", "Installing it" and "Seeing a lapse", about lines 85 to 87; check `tests/skills/test_implement_unattended.py` line 831, which lists this file in a diff check, before removing lines), `docs/user-guide/cli-groups.md` (the rows for `install-net` and `net-status`, about lines 120 to 123, and the stale lines 22 and 115).

The bullets say: the safety net is the `asks` module of the engine tick, due every 5 minutes, with no paid session; no job needs installing; `superclaude asks retire-net` (with `--dry-run`) removes the old Orca job if one is still there and is safe to run again; and `superclaude asks net-status` is described by the net-status statement of the Constraints. The table rows list `relay`, `retire-net` (`--dry-run`) and `net-status`; line 22 ("keep the ask safety net installed") and line 115 ("keeps the recurring job that does the relaying in place") are rewritten.

Acceptance criteria:
- A search of both files finds none of these phrases: `install-net`, `--workspace` for the asks group, `--reuse-session`, "creates the recurring Orca automation", "keep the ask safety net installed", "keeps the recurring job"; the task note records each search and its result (no test reads these guides).
- `uv run pytest tests/skills/test_implement_unattended.py tests/docs tests/cli -q -k "cli_groups or orchestrator or registration or unattended"` passes, and `uv run superclaude asks --help` (run by a test through `CliRunner`) lists exactly the three commands the table names.

## Task 12: Update the release-testing documents and sync the installed copies

Depends on: Task 8, Task 9, Task 10, Task 11

Files: `docs/testing/release/G08-coordination.md` (the `cli: asks` step at about lines 45 to 51: its command names, its expected result at line 49 and the exit parenthetical; and, as a one-line fold-in, the `cli: engine` expected result at about line 90, which names two modules where three print), `docs/testing/release/G11-code-quality-audit.md` and `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` (read only: G11 holds no text for `asks`, and the catalogue holds only the coverage key `cli:asks` and a path glob, so no edit is expected there unless a search finds the old command names), and `src/superclaude/core/HOW-WE-WORK.md` with its plugin copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` only if a search finds the old wording there (then the copy rules of `CLAUDE.md` apply: copy byte for byte and re-run the level-table copy). Historical reports under `docs/testing/master-51f0c9a1/` are records and are not edited.

The `cli: asks` step lists the leaves `relay`, `retire-net` and `net-status` and keeps the leaf count the document states (three); its expected result for `net-status` is the net-status statement of the Constraints (the keys `engine_module`, `legacy_job`, `enabled`, `last_scan_at`, `lapsed` and `problem` when the list cannot be read; exit 1 for an enabled or unknown-state old job, a scan older than 10 minutes, no scan recorded or an unreadable list, which is the likely result under the step's empty `HOME`). The `cli: engine` expected result names `sweep`, `asks` and `coord_watch`. After the edits run `make sync-dev` so the `.claude/` copies match.

Acceptance criteria:
- A search of `docs/testing/release/` finds no `install-net`, `--reuse-session`, `session_model` or the key `installed` in the `net-status` step, and finds `engine_module` and `legacy_job` in it.
- `make verify-sync` passes, and `uv run pytest tests/skills tests/recommend tests/docs tests/commands tests/cli -q` passes except the two known `ruff` module failures of `tests/cli/eval/test_claude_process_adapter.py`.
- `uv run ruff check src tests`, `uv run ruff format --check src tests` and `make lint-architecture` pass, and `uv run pytest tests/asks tests/engine tests/lifecycle tests/sweep tests/paid -q` passes.
