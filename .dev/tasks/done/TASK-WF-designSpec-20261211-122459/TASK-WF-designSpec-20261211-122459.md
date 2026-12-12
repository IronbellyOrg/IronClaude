---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261211-122459
version: "1"
priority: Medium
created_date: "2026-12-11"
---

# Build Stage 1 of the Sweep Engine: shared helpers, module contract, tick runtime and per-module read-only policies

Source: ./source.md
Goal: A new package `src/superclaude/cli/engine/` exists; the shared lock, atomic-write, time and Orca-runner helpers have moved into it with the old import paths still working; the sweep and the ask net each run through one module contract; `superclaude engine tick` and `superclaude engine status` exist and are tested (and are not started by anything); each module has its own read-only policy with its own test; and every test that passed before the change still passes, with only new test files added under `tests/`.

## Constraints

- Scope is Stage 1 of `./source.md`. Out of scope: installing a crontab line, switching the Orca automation `ironclaude-ask-net` on or off, the engine wake send, running the asks module from a tick, the change watcher, the quiet-tick publication policy, the split of `src/superclaude/cli/sweep/probes.py`, the lock and atomic-write defect fixes, and the fail-open widening of `check`. These are recorded as follow-ups in Task 19 and are not built here.
- Stage 1 changes no behaviour. The gate G after every task is: whole-tree `uv run pytest` compared with the baseline records of Task 1 (no test that passed at base may fail, and no collected test id may disappear unless the task names it), `make lint`, and `make verify-sync`, plus the task's own checks. Each id in `./artifacts/baseline-failing.txt` is rerun once at every gate and stays excluded only when it fails the same way as recorded; a different failure counts as a new failure (F3). A failing gate means that task's change is reverted; a gated test is never edited.
- No existing file under `tests/` changes: only new test files are added (the diff under `tests/` shows additions only). Python is run through UV only.
- Moved code is moved verbatim: no function body changes inside Tasks 4, 5 and 6. Old import paths keep working as re-exports of the same object, each with a one-line comment saying that follow-up FU-5 (section 11 of `./source.md`) removes it.
- The ask relay precheck `superclaude asks relay --check` must keep failing open exactly as it does now: exit 0 means run the relay agent and exit 1 only means a complete scan found nothing. `net.TRIGGER`, `net.PRECHECK`, `net.PROMPT` and `net.STALE_AFTER_S` in `src/superclaude/cli/asks/net.py` are not changed.
- Order with the paused ask-coverage plan of issue 1285 (section 8 of `./source.md`): only Tasks 1 and 3 may be done before the owner has recorded which goes first, because every later task edits files that plan also edits; the two plans never run in parallel worktrees on the same files, and the second starts from the first's merge commit on `integration`. The owner's answers to the three open questions of section 12.1 of `./source.md` are not needed for Stage 1 and are not decided by any task.
- Edit installed primitives under `src/superclaude/` and then run `make sync-dev`; never stage anything under `.claude/`. No installed primitive may name a `src/superclaude/...` path.
- The 600-line limit of `./source.md` (line 106, NFR-007) counts the lines of `src/superclaude/cli/engine/*.py` that are not blank and do not start with `#` (docstring lines count), moved helpers included, by `grep -hvE '^\s*(#|$)' src/superclaude/cli/engine/*.py | wc -l`. Every count is recorded in the task result.
- Landing units follow first callers (line 106 and the first-caller rule of `./source.md`): Tasks 1 to 7 as they stand; Tasks 8 to 14 in one pull request; Tasks 15 to 17 in one pull request. Each pull request names the new services and their first callers. The gate G still runs and reverts per task.
- Three rules of the design are pending the owner's confirmation and are implemented as written below until the owner answers: an attempt made due by absence, a clock jump or the cadence starts a fresh cycle and a module is attempted at most twice per cycle (lines 211 and 333 of `./source.md` change; Task 12); the stop at Task 8 when the engine package would pass 600 lines (Tasks 8, 14 and 15); and a complete scan whose `latest.json` was not written counts as `degraded` (line 213 of `./source.md` changes; Tasks 9 and 13).

## Phase 1: Baseline and safety nets before any move

## Task 1: Record the baseline test results on the unmoved code

Covers: REQ-1210001

Design step S0 (section 8 of `./source.md`). Before changing any source file, on the current base commit run `uv run pytest --collect-only -q` once for each of `tests/sweep`, `tests/asks`, `tests/run_ledger`, `tests/observe` and the whole `tests` tree, and run a full `uv run pytest`. Store the results in this package: the collected test ids in `./artifacts/baseline-collected.txt`, the ids that fail at base in `./artifacts/baseline-failing.txt`, and the base commit sha (from `git rev-parse HEAD`) in `./artifacts/baseline-sha.txt`. Every failing id is rerun once and the file records whether it failed the same way again. Every later gate in this plan reads these three files.

Acceptance criteria:
- `./artifacts/baseline-collected.txt` lists the collected test ids of the whole `tests` tree, and per-folder counts for the five collections above appear at the top of the file.
- `./artifacts/baseline-failing.txt` lists each failing id with the result of its one rerun, or states that none failed.
- `./artifacts/baseline-sha.txt` holds the sha of the commit the records were taken on.
- Tests marked `paid_real` are skipped in the run (neither opt-in switch is set) and the file says so.
- No file outside `./artifacts/` is changed by this task.

## Task 2: Add the sweep contract module and the relay contract test

Depends on: Task 1

Covers: REQ-1210001

Design step S1 (sections 3.1, 3.2 and 5.3 of `./source.md`). Do not start before the owner has recorded the order with issue 1285. Create `src/superclaude/cli/sweep/contract.py` holding `ASK_SOURCE_PREFIXES` (moved from `src/superclaude/cli/sweep/report.py:84`, where `report.py` then imports it back so `report.ASK_SOURCE_PREFIXES` is the same object, with the FU-5 comment) and `CONSUMED_FIELDS`, the sweep JSON paths that `src/superclaude/cli/asks/relay.py` reads: `asks[]` (`ask_id`, `kind`, `row_id`, `question`, `options`, `project_key`), `ask_coverage.complete`, `ask_coverage.unknown_rows`, `report_path`, `sources[].name`, `sources[].unscanned`, `scope.root`, `scope.runs`. Add the new file `tests/sweep/test_relay_contract.py`, using the fakes `patch_orca` and `patch_git` from `tests/sweep/conftest.py`. It runs `sweep run` through `CliRunner` on a fixture that yields one transcript ask (reuse the inputs of `tests/sweep/test_asks.py`; if none yields one, build the smallest fixture inside the new test file and say so in the task result), asserts every `CONSUMED_FIELDS` path exists with the type the relay reads, feeds the same payload to `relay.check` and asserts exit 0 with one pending ask, and asserts `report.ASK_SOURCE_PREFIXES is contract.ASK_SOURCE_PREFIXES` and that every transcript-type source name the sweep emits starts with one of the prefixes. Add the automated per-field mutation: for each path in `CONSUMED_FIELDS`, delete or rename it in the payload and assert the outcome class of the table in section 5.3 (fail open, expected failure, or must fail the test). `scope.root` and `scope.runs` are in the must-fail class: the test asserts its own presence check fails and never records `check` returning 1 as an expected result.

Acceptance criteria:
- `src/superclaude/cli/sweep/contract.py` exists with `ASK_SOURCE_PREFIXES` equal to `("claude project ", "transcript ")` and a `CONSUMED_FIELDS` that lists the eight path groups above.
- `tests/sweep/test_relay_contract.py` passes on this change alone, before any other task in this plan has moved code, which shows it describes today's behaviour.
- The mutation table covers every `CONSUMED_FIELDS` path and puts `scope.root` and `scope.runs` in the must-fail class.
- Dependent `src/superclaude/cli/asks/relay.py` still imports `ASK_SOURCE_PREFIXES` through `superclaude.cli.sweep.report` unchanged at this point, and the gate G passes.

## Task 3: Add the fail-closed sentinel tests, constant pins and harness argv test

Depends on: Task 1

Covers: REQ-1210001

Design step S2 (sections 9 and 6.2 of `./source.md`). Add new test files under `tests/asks/` (the main one named `tests/asks/test_failclosed_sentinels.py`, the pins may sit in a sibling new file). They must pass on the unmoved code. Contents: an identity test that `relay.LockTimeout`, `asks.commands.LockTimeout` and `ledger.LockTimeout` are one class (the list gains `engine.state.LockTimeout` in Task 5); a behaviour test that with `store.locked` patched to raise `LockTimeout`, `relay.check(...)` returns 0, and that with `run_ledger.record_scan` raising it on a complete empty scan `check` also returns 0; a test that runs fresh interpreters through `subprocess.run([sys.executable, "-c", ...])` importing `superclaude.cli.main`, then `superclaude.cli.asks.commands` before `superclaude.cli.sweep`, then the reverse order, all exiting 0; an AST pin that the handler of `relay.check` (`src/superclaude/cli/asks/relay.py:341`) names exactly `LockTimeout, OSError, ValueError, KeyError, TypeError`; `CliRunner` runs of `asks relay --check --run run_000000000001` with `relay.run_sweep` patched, a complete empty payload giving exit 1 and `(None, "x")` giving exit 0; pins that `net.TRIGGER == "*/5 * * * *"`, `net.PRECHECK == "superclaude asks relay --check"`, `net.PROMPT` is byte-identical to the base commit and `net.STALE_AFTER_S == 600`; a pin that `("orchestration", "run-current")` stays in `probes.ALLOWED_ORCA` (`src/superclaude/cli/sweep/probes.py:61`) with a comment naming `_resolve_run` in `src/superclaude/cli/asks/commands.py`; and a test that drives each argv used in `tests/paid/harness.py` through `ledger.orca_runner` over a fake `subprocess.run` and records that none is rejected (it becomes a real guard in Task 16). Each `CliRunner` test sets `SUPERCLAUDE_RUN_LEDGER`, `XDG_STATE_HOME` and `--ledger` under `tmp_path` and asserts the real paths are untouched (F5).

Acceptance criteria:
- All new tests pass on the unmoved code with the gate G green.
- The AST pin fails if a class is added to or removed from the handler of `check`.
- The fresh-interpreter test fails on a deliberately created import cycle (shown once, then removed).
- Dependents `tests/skills/test_worker_contract.py` (lines 1865-1876, which pin the `net` values against the worker-contract text) and `tests/paid/harness.py` (line 41, imports `orca_runner`) are not edited and still pass.

## Phase 2: Move the shared helpers behind re-exports

## Task 4: Create the engine package and move the time helpers

Depends on: Task 2, Task 3

Covers: REQ-1210001

Design step S3 (sections 3.1 and 3.2 of `./source.md`). Create `src/superclaude/cli/engine/__init__.py` (docstring only) and `src/superclaude/cli/engine/clock.py`. Move `parse_time` from `src/superclaude/cli/sweep/probes.py:490`, `iso_utc` from `src/superclaude/cli/sweep/ledger.py:50` and `utc_now` from `src/superclaude/cli/sweep/ledger.py:306` into `clock.py` with their bodies unchanged. Move `_TIME_RE` (`src/superclaude/cli/sweep/probes.py:143-145`, used only by `parse_time`) with `parse_time`, because the moved body reads it and `engine/` may not import the sweep package; `clock.py` carries the imports the moved code uses (`re`, `datetime`, `timezone`). `probes.py` imports `parse_time` back by bare name (its own callers `parse_worker_show`, `_tail_from_bytes`, `_kept_receipt` and `_read_kept` keep calling it unchanged); `ledger.py` re-exports `iso_utc` and `utc_now` as the same objects and keeps its line `from .probes import RUN_ID_RE, parse_time` (line 25) untouched, because `tests/run_ledger/test_imports.py` pins which names `ledger.py` may take from `probes`. Add `tests/engine/test_clock_identity.py` (follow the layout of the neighbouring test folders for any `__init__.py`).

Acceptance criteria:
- `git diff` shows `_TIME_RE` and the three function bodies moved without change; `_TIME_RE` has no re-export because nothing else uses it; one re-export comment per name that keeps an old-path name, each naming FU-5.
- `tests/engine/test_clock_identity.py` asserts `ledger.iso_utc is clock.iso_utc`, `ledger.utc_now is clock.utc_now` and `probes.parse_time is clock.parse_time`, and calls `clock.parse_time` on one valid and one invalid timestamp string.
- Dependents still work unchanged: `src/superclaude/cli/asks/store.py` (line 27 takes `iso_utc` and `parse_time` through `sweep.ledger`), `tests/paid/timing.py` (uses `probes.parse_time`), `tests/run_ledger/test_imports.py`; gate G passes.

## Task 5: Move the lock and atomic-write helpers into engine state

Depends on: Task 4

Covers: REQ-1210001

Design step S4 (sections 3.2 and 5.1 of `./source.md`). Create `src/superclaude/cli/engine/state.py` and move `LockTimeout` (`ledger.py:394`), `LOCK_TIMEOUT_SECONDS = 10` (`ledger.py:391`), `locked` (`ledger.py:437`) and `write_atomic` (`ledger.py:469`) into it, bodies unchanged except that `engine.state.locked` takes a required `lock_name` and a `timeout` that defaults to `LOCK_TIMEOUT_SECONDS`; keep `import fcntl` inside the function as it is now. In `src/superclaude/cli/sweep/ledger.py` re-export `LockTimeout`, `LOCK_TIMEOUT_SECONDS` and `write_atomic` as the same objects and keep a thin `locked(path, timeout=LOCK_TIMEOUT_SECONDS, lock_name=LOCK_NAME)` wrapper so `ledger.locked(path)` still takes `run-ledger.lock` and `tests/run_ledger/test_cli.py` (which patches `ledger.locked` and uses `LockTimeout` at line 139) still works. Add `tests/engine/test_state_identity.py`: exactly one `LockTimeout` class (`relay.LockTimeout is asks.commands.LockTimeout is ledger.LockTimeout is engine.state.LockTimeout`), and an `inspect.signature` test that the default timeout of both `engine.state.locked` and the ledger wrapper equals `LOCK_TIMEOUT_SECONDS`. Add `engine.state.LockTimeout` to the identity test of Task 3.

Acceptance criteria:
- One `LockTimeout` class exists in the code base and the identity test proves it.
- The signature test shows the default wait is 10 seconds for both `locked` functions, so the budget `CHECK_BUDGET_S` in `src/superclaude/cli/asks/commands.py` (line 29) is unchanged in value.
- Dependents `src/superclaude/cli/asks/store.py` (`observe`, `begin_relay`, `finish_relay`), `src/superclaude/cli/sweep/ledger.py` (`add_run`, `record_scan`, `ledger_command`), `tests/run_ledger/test_store.py` (line 83 `test_lock_timeout`) and `tests/run_ledger/test_cli.py` pass unchanged; gate G passes.
- Each re-export carries the FU-5 comment.

## Task 6: Move the Orca runner into the engine

Depends on: Task 5

Covers: REQ-1210001

Design step S5 (section 3.2 of `./source.md`). Create `src/superclaude/cli/engine/orca.py` and move `ORCA_TIMEOUT_SECONDS = 30` (`ledger.py:176`), `orca_binary_path` (`ledger.py:193`) and `orca_runner` (`ledger.py:208`) into it, bodies unchanged. `src/superclaude/cli/sweep/ledger.py` re-exports the three names as the same objects (with the FU-5 comment) and keeps calling `orca_runner` by bare name, so the existing patches `ledger.orca_runner` in `tests/run_ledger/test_cli.py` (line 42) and the call at `ledger_command` keep landing. Add `tests/engine/test_orca_identity.py` asserting the identity of the three names.

Acceptance criteria:
- `ledger.orca_runner is engine.orca.orca_runner` and likewise for the other two names, proven by the new test.
- Dependents pass unchanged: `src/superclaude/cli/asks/relay.py` (`orca_send`, `discover_project_run`), `src/superclaude/cli/asks/commands.py` (`install_net_command`, `net_status_command`), `tests/paid/harness.py` (import at line 41 and `remove_net`), `tests/run_ledger/test_build.py` (lines 150 and 267) and `tests/run_ledger/test_cli.py` (line 42); gate G passes.

## Task 7: Point the ask package at the engine and the sweep contract

Depends on: Task 4, Task 5, Task 6

Covers: REQ-1210001

Design step S6 (sections 3.2 and 3.3 of `./source.md`). Change the import lines so the ask package takes moved names from their new homes: `src/superclaude/cli/asks/store.py:27` takes `iso_utc` and `parse_time` from `superclaude.cli.engine.clock` and `locked` and `write_atomic` from `superclaude.cli.engine.state`; `src/superclaude/cli/asks/relay.py:25-26` takes `LockTimeout` from `engine.state`, `orca_runner` from `engine.orca` and `ASK_SOURCE_PREFIXES` from `superclaude.cli.sweep.contract`; `src/superclaude/cli/asks/commands.py:15` takes `LockTimeout` from `engine.state` and `orca_runner` from `engine.orca`. Use `from <module> import <name>` and call by bare name, never `<module>.<name>`, so the patches `relay.orca_runner` (`tests/asks/test_asks.py` line 413) and `relay.run_sweep` and `probes.bind_run` (`tests/asks/test_run_discovery.py` lines 90-92) still land. Leave the imports `run_ledger` (for `record_scan`, `last_scan`, `ledger_path`, `LOCK_TIMEOUT_SECONDS`), `probes` (`bind_run`, `Budget`, `BindingError`) and `issue_watch.launch.parse_origin` as they are.

Acceptance criteria:
- No file in `src/superclaude/cli/asks/` imports `iso_utc`, `parse_time`, `locked`, `write_atomic`, `LockTimeout` or `orca_runner` from `superclaude.cli.sweep.ledger` any more.
- The sentinel tests of Task 3 pass, and the fresh-interpreter import-order test passes in both orders.
- Dependents `tests/asks/test_asks.py`, `tests/asks/test_run_discovery.py` and `tests/run_ledger/` pass unchanged; gate G passes.

## Phase 3: Module contract and registry

## Task 8: Add the module contract, the registry and the import-boundary tests

Depends on: Task 7

Covers: REQ-1210001, REQ-1210004

Design step S7, first part (sections 4.1, 4.2 and 3.3 of `./source.md`). Before writing `contract.py`, count the lines of `src/superclaude/cli/engine/*.py` by the command of the Constraints and record the count after Task 7 together with an estimate for the rest of the package, including the status work of Task 9; if the count plus the estimate exceeds 600, stop and ask the owner to raise the limit or to defer a service. Create `src/superclaude/cli/engine/contract.py` with frozen dataclasses `Allowlist`, `ModuleSpec` (`name`, `module`, `trigger` of `"engine-tick"` or `"orca-automation"`, `cadence_s`, `timeout_s`, `allowlist`), `ModuleContext` (`now`, `deadline`, `root`, `state_dir`, `params`), `ModuleOutput` (`ok`, `payload`, `reason`, `exit_code`) and the `Module` Protocol (`gather`, `ingest`, `process`, `output`), with no base class and no decorator registration. The contract also states how an output becomes a status: `ok` false, an exception or a module that raises past its deadline is `failed`; a worker or group kill writes nothing, `running` stays and the next tick records `interrupted` (F2); `ok` true with `reason` not None is `degraded` and `reason` is the `reason_code`; otherwise `success`; only `success` writes `last_success_at` and `last_complete_scan_at`. `engine/` holds no sweep field name. Create `src/superclaude/cli/engine/registry.py` with `MODULES = ("superclaude.cli.sweep.module:SPEC", "superclaude.cli.asks.module:SPEC")`, `modules()` (imports each string with `importlib` inside its body only) and `validate(specs)` which rejects a spec set unless every tick module has `timeout_s < cadence_s` and the sum of `timeout_s` over modules whose trigger is `engine-tick` plus 30 is at most 240. Add `tests/engine/test_registry.py` for `validate` using fake specs (accepts 100 plus 30; rejects a sum above 210; rejects `timeout_s >= cadence_s`) and `tests/engine/test_import_boundaries.py`: an AST test that no module of `src/superclaude/cli/engine/` imports `superclaude.cli.sweep`, `.asks`, `.observe` or `.issue_watch` at module level, plus a test that lists the imports `src/superclaude/cli/asks/*.py` make from outside `asks/` (the engine modules, `sweep.contract`, `sweep.ledger`, `sweep.probes`, `issue_watch.launch`) and fails on a new one.

Acceptance criteria:
- The line count after Task 7 and the estimate are recorded in the task result; when the count plus the estimate exceeds 600, the task stops and the owner's decision is recorded before `contract.py` is written.
- `engine/contract.py` and `engine/registry.py` exist with the names above, and importing `superclaude.cli.engine.registry` does not import the sweep or ask packages.
- The status rule above is written in `engine/contract.py` as one documented function or table, and no sweep field name appears in `engine/`.
- `validate` raises on each of the three rejected cases and accepts the Stage 1 numbers.
- The boundary tests pass; the dependent `src/superclaude/cli/main.py` (registrations at lines 587 and 595) is not changed by this task; gate G passes.

## Phase 4: The sweep and the ask net as modules

## Task 9: Move the sweep pipeline block into a sweep module

Depends on: Task 8

Covers: REQ-1210001

Design step S7, second part (sections 4.1 and 6.3 of `./source.md`). Create `src/superclaude/cli/sweep/module.py` with the sweep `SPEC` (`name="sweep"`, `trigger="engine-tick"`, `cadence_s=300`, `timeout_s=100.0`, `allowlist` holding the objects `probes.ALLOWED_ORCA` and `probes.ALLOWED_GIT` themselves, not copies) and a `Module` implementation whose `ingest` is the identity. Move the block of `run` in `src/superclaude/cli/sweep/commands.py` from `stage = "collect"` to `click.echo(payload)` (lines 581-612) into it: `collect`, the `dataclasses.replace` of `ctx` for trusted Runs, `classify_all`, `render`, `_publish`, `to_json`, the JSON-pair `_publish` with its own `_PublishError` catch and stderr line, and the default-folder-only `_publish_latest` and `_trim_history`. The moved block takes `ctx` and the other values the builder below makes, `output_dir`, `checkout` and a stderr writer, and raises one wrapper error that carries the `stage` (F1). The block returns the payload text and whether the latest file was written (false only when `_publish_latest` returned a problem); `run` prints the payload with `click.echo` inside the same try, as now, so the final print leaves the block. The block writes stderr lines only through its writer argument: `run` passes click's stderr writer and `Module.output` passes a writer that counts lines and forwards none. `Module.output` sets `reason` to `coverage_incomplete` when `ask_coverage.complete` is not the boolean true, else to `latest_not_written` when the latest file was not written, and the stderr line of `run` for a failed latest write stays byte-identical. The argument checks (lines 527-542) and the error mapping (lines 613-622) stay in `run`, which now calls the module. The Run binding with its Run-ledger fallback and the `SweepContext` setup (lines 543-580) move into one builder kept in `sweep/commands.py`, looked up through the `commands` module at call time and taking the checked values from `run`; `run` calls it and `Module.gather` builds `SweepContext`, runs and `Budget` through it too and then runs `collect`; `Module.process` runs `classify_all` and `Module.output` runs the stages from `render` on and takes `(result, ctx, output_dir, checkout)`; the wrapper error carries the stage of the step that raised (F1). Look up `probes.collect`, `probes.bind_run` and `probes._orca` through the `probes` module at call time. `_publish`, `_publish_latest`, `_trim_history`, `HISTORY_RETENTION_SECONDS`, `LATEST_LOCK_WAIT_S` and `_PublishError` stay defined in `commands.py` and the module reads them through the `commands` module at call time (F4). `src/superclaude/cli/sweep/__init__.py` must not import `module` eagerly. Add the new test `tests/sweep/test_module_stages.py`: force an internal error in each of collect, classify, render, publish and output and assert the stderr line `[sweep <stage>] ...` and exit 1; write and run it against the unmoved code first so it records today's bytes, then keep it passing after the move. Add to the same file one test per `reason` case, a test that runs the sweep `SPEC` module from gather to output with `probes.collect` patched (F1), and a `capsys` test with `probes.collect` patched in process (as `tests/sweep/test_readonly.py` line 151 does) that `Module.output` writes nothing to stdout or stderr. Add to the boundary test of Task 8 that neither `engine/` nor `sweep/module.py` imports or calls `record_scan`.

Acceptance criteria:
- The per-stage stderr test passes before and after the move with identical expected strings, publish-side lines included.
- `tests/sweep/test_cli_registration.py` (lazy-import pin, lines 48-69), `tests/sweep/test_cli_contract.py`, `tests/sweep/test_readonly.py` and `tests/sweep/test_probes_allowlist.py` pass unchanged.
- The patches of `probes.collect` (`tests/sweep/test_readonly.py` line 151, `tests/sweep/test_probes_allowlist.py` lines 316 and 1396), `probes.bind_run`, `probes._orca`, `commands._publish`, `commands.HISTORY_RETENTION_SECONDS` and `commands.LATEST_LOCK_WAIT_S` still land (F4).
- A complete scan whose latest file was not written gives `reason` `latest_not_written`, an incomplete coverage gives `coverage_incomplete`, and a clean scan gives no reason; one test per case passes.
- Dependent `src/superclaude/cli/contract.py` and `tests/cli/test_contract_keep.py` still import what they imported; gate G passes.
- Notes for the reviewer: the design text of section 4.1 lists Run binding under the sweep gather stage while section 6.3 moves only lines 581-612; this task moves the block of lines 581-612 and puts the binding and context setup of lines 543-580 in a builder that `run` and `gather` both call, and records that choice in its result (F1). Moving the final print out of the block departs from lines 157 and 182 of `./source.md`, which list the print inside `sweep/module.py`; record that too. In Stage 1 the sweep's deadline is the probes `Budget` (90 s) under `timeout_s` 100; the moved block does not read `ModuleContext.deadline` (follow-up FU-9).

## Task 10: Add the ask module and route the precheck through it

Depends on: Task 9

Covers: REQ-1210001

Design step S7, third part (sections 4.1 and 6.2 of `./source.md`). Create `src/superclaude/cli/asks/module.py` with the asks `SPEC` (`name="asks"`, `trigger="orca-automation"`, `cadence_s=300`, `timeout_s=120.0`, empty `Allowlist` for now) and a `Module` implementation: `gather` builds the `sweep` callable exactly as `relay_command` does today (`functools.partial(relay.run_sweep, run_id, timeout_s=min(relay.SWEEP_TIMEOUT_S, max(left, MIN_SWEEP_S)))`, with the timeout computed by `relay_command` from `left` and passed in `ModuleContext.params`; `relay_command` keeps both `_monotonic()` calls and the module makes no clock call) and does not call it; `ingest` is the identity; `process` calls `relay.check(now, ledger_file, run_ledger_file, sweep)` whole, so the sweep still starts inside the exception handler of `check`; `output` returns a `ModuleOutput` whose `exit_code` is the 0 or 1 from `check`. In `src/superclaude/cli/asks/commands.py` `relay_command` (line 82), keep `_resolve_run` and its exit-0 mapping before the module is called and keep `started = _monotonic()` (line 91) where it is, call the module for `--check`, and keep `--send` calling `relay.send` directly. Add new tests: `tests/engine/test_registry_modules.py` (`registry.modules()` loads both specs; `validate` accepts them; values are as above), a fake-clock test that the sweep still gets `max(left, MIN_SWEEP_S)` and the total budget is as it is on the base commit, and a test that running `asks relay --check` with `XDG_STATE_HOME` pointing at an empty folder creates no `engine` folder and writes no engine state. Each `CliRunner` test sets `SUPERCLAUDE_RUN_LEDGER`, `XDG_STATE_HOME` and `--ledger` under `tmp_path` and asserts the real paths are untouched (F5).

Acceptance criteria:
- `asks relay --check` returns the same exit codes and stderr text as before for a problem from `_resolve_run` (0), a complete empty scan (1) and a failed sweep (0).
- The sentinel tests of Task 3 and `tests/asks/test_run_discovery.py` (including the budget arithmetic at line 467) pass unchanged.
- The registry test loads both modules and the gate G passes.
- Dependent `src/superclaude/cli/asks/net.py` is unchanged and `net.PRECHECK` still names `superclaude asks relay --check`.

## Phase 5: The tick runtime

## Task 11: Add the per-module state record

Depends on: Task 5, Task 8

Covers: REQ-1210002

Design sections 5.2 and 6.1 of `./source.md`. In `src/superclaude/cli/engine/state.py` add the `ModuleState` record with the fields `schema_version` (integer 1, never boolean), `module_id`, `root_key`, `attempt_id`, `started_at`, `cycle_started_at`, `finished_at`, `last_success_at`, `last_complete_scan_at`, `status` (`running`, `success`, `degraded`, `failed`, `interrupted`), `failure_count`, `reason_code` (a bounded token, never raw output) and `last_attempt_was_retry`, with `read_module_state(path)` returning `(state_or_None, problem_text)` and never raising for content, and `write_module_state(path, state)` using `write_atomic`. State lives at `$XDG_STATE_HOME/superclaude/engine/<root-key>/<module>/state.json`, where `<root-key>` is the SHA-256 hex digest of the resolved checkout root; folders are created 0o700 and files 0o600. `write_atomic` makes its folder and temporary file with default modes and is shared with `src/superclaude/cli/asks/store.py`, so it is not edited: `write_module_state` runs inside `private_umask()`, a context manager in `engine/state.py` that sets `os.umask(0o077)` and restores the old value in a `finally`. It is used only from the main thread, never around module work, and no child process is started inside it. A leftover `running` is rewritten as `interrupted` before another attempt; the `running` record copies `last_success_at`, `last_complete_scan_at` and `failure_count` from the previous record unchanged; the `interrupted` rewrite keeps `last_success_at` and `last_complete_scan_at` and adds 1 to `failure_count` (N1). `read_module_state` returns `(None, problem)` for an unreadable file, a non-object, an unknown or boolean `schema_version`, and also when `status` is outside the five values, `last_attempt_was_retry` is not a boolean, `started_at` or `cycle_started_at` is missing or fails `clock.parse_time`, or `last_success_at` or `last_complete_scan_at` is neither null nor a parsable time. Add `tests/engine/test_state_record.py`: one test per unusable case above; a write is atomic; two roots with different paths get different keys; the mode test runs under `os.umask(0o022)` and under `os.umask(0)`, and `os.umask` is unchanged afterwards.

Acceptance criteria:
- Each unusable-file case returns `(None, <problem>)` and none raises.
- The written file has mode 0o600 inside a 0o700 folder under umask 022 and under umask 0, and the process umask is the same before and after.
- The dependent `write_atomic` re-export in `src/superclaude/cli/sweep/ledger.py` and the ask ledger writers in `src/superclaude/cli/asks/store.py` are untouched; gate G passes.

## Task 12: Add the tick lock and the due rule

Depends on: Task 11

Covers: REQ-1210002

Design sections 4.2 and 6.1 of `./source.md`. Create `src/superclaude/cli/engine/schedule.py` with `tick_lock(root_key)` (a context manager opening `engine/<root-key>/tick.lock` with `O_NOFOLLOW`, mode 0o600 and `LOCK_EX | LOCK_NB`, raising a `TickBusy` error at once when held and never waiting; its folder is created inside `private_umask()` of Task 11; `fcntl` imported inside the function as in `src/superclaude/cli/sweep/ledger.py:447` and `src/superclaude/cli/issue_watch/dispatch.py:161`) and `is_due(spec, state, now)`, which returns the clause that made the module due, or None. The clauses are `absent` (the state is absent or unusable), `clock` (`cycle_started_at` is in the future), `cadence` (`now - cycle_started_at >= cadence_s - 30`) and `retry` (the last attempt ended `failed`, `degraded` or `interrupted` and `last_attempt_was_retry` is false). `absent`, `clock` and `cadence` win over `retry`, and only `retry` makes an attempt a retry. The `running` record of each attempt stores `last_attempt_was_retry`: true only when `retry` alone made the attempt due, false for every attempt made due by another clause. A non-retry attempt sets `cycle_started_at` to its own `started_at`; a retry leaves it unchanged. Add `tests/engine/test_schedule.py` with the due-rule table: one row per clause; one row where `cadence` and `retry` both hold (result `cadence`, non-retry); 269.5 s not due and 299.5 s due; a future `cycle_started_at` after a `degraded` ending (attempt 1 is made due by `clock`, is a non-retry and sets `cycle_started_at` to its start, the next tick is due once more by `retry`, then not due until 270 s past attempt 1); a fail at t=0 retried at t=60 and due again at t=270, where the attempt at t=270 is a non-retry with `cycle_started_at` 270; and a module that always degrades is attempted at most twice per cycle (one non-retry attempt and at most one retry between two consecutive non-retry attempts), so that on exact 60 s ticks from t=0 the attempts fall at 0, 60, 300 and 360 (no 300 s window is asserted). Add a test that a second `tick_lock` on the same key raises `TickBusy` without waiting.

Acceptance criteria:
- The due-rule table passes with an injected clock, and the lock test shows the second caller returns at once.
- After a non-retry attempt `cycle_started_at` equals its `started_at`; after a retry it is unchanged; the table shows both.
- The lock path is under the engine folder and never the `latest.json` file (`src/superclaude/cli/sweep/commands.py`, `_latest_lock` at line 312).
- Gate G passes.

## Task 13: Add the process-group worker with deadlines

Depends on: Task 11, Task 12

Covers: REQ-1210002

Design sections 4.2, 6.1 and 6.4 of `./source.md`. Create `src/superclaude/cli/engine/worker.py`. The controller, holding `tick.lock`, starts the worker as a child process in its own process group, started as `[sys.executable, '-m', 'superclaude.cli.engine.worker', ...]` with no new click command (its argv is tested), and passes the lock descriptor with `pass_fds`; at 240 s it terminates the group, waits 5 s, kills survivors, and keeps the lock until the group is gone. The controller passes each due module's name and its retry flag (the clause of Task 12); the worker writes `last_attempt_was_retry` and `cycle_started_at` into the `running` record from them and does not call `is_due`. The worker runs every due tick module in process through gather, ingest, process and output, gives each module `ModuleContext.deadline` equal to its start plus `timeout_s`, caps each external call to the time left, writes `state.json` with status `running` before module work and the final status after output, and enforces its own monotonic deadline of 240 s plus the 5 s grace so a killed controller cannot leave it unbounded. The final status follows the rule of Task 8: `ok` false, an exception or a module that raises past its deadline gives `failed`; a worker or group kill writes nothing, `running` stays and the next tick records `interrupted` (F2); a `reason` gives `degraded` with the reason as `reason_code`; otherwise `success`; only `success` moves `last_success_at` and `last_complete_scan_at`. The worker forwards no module stdout and writes no raw text to stdout or to `reason_code`. Make the 240 s and 5 s values constants that tests can shorten. Add `tests/engine/test_worker.py`: kill the worker before the `state.json` replacement (old whole record, then `interrupted` on the next tick), after it (new whole record), during a `latest.json` rewrite (explicit unavailable latest data, never a new success or complete-scan timestamp) and before the final state commit (`interrupted`); the kill-point tests read `last_attempt_was_retry` and `cycle_started_at` back and assert that the `running` record copies `last_success_at`, `last_complete_scan_at` and `failure_count` unchanged from the previous record and that the `interrupted` rewrite keeps the two timestamps and adds 1 to `failure_count` (N1); `failure_count` is the previous value plus 1 on `failed`, `degraded` and `interrupted` and 0 on `success`, and is unchanged in the `running` record (N1) (one test); kill the controller (the worker ends within the grace); start two ticks at once (one admitted, one `skipped_overlap`, zero reads by the loser); a fake module that ignores its deadline is ended by the worker kill with shortened constants and the next tick asserts `interrupted` (F2); a fake module's external calls receive a timeout no larger than the time left; and the status mapping with fake modules, one test per case (`ok` false, an exception and a module that raises past its deadline give `failed`; a `reason` gives `degraded`; else `success`), where only `success` moves the two timestamps and a fake module that prints to stdout leaves the worker's stdout empty.

Acceptance criteria:
- Each kill-point test asserts the outcome named above and none leaves a partial `state.json`.
- The status mapping tests pass for every case and no module text reaches stdout or `reason_code`.
- The worker never starts when nothing is due (checked in Task 14) and the lock descriptor reaches the child (a second tick sees `skipped_overlap` while only the child lives).
- Dependents `src/superclaude/cli/sweep/commands.py` (`_publish_latest`, whose exclusive lock and in-place rewrite are not touched) and `src/superclaude/cli/observe/sweepfile.py` behave as before; gate G passes.

## Task 14: Add `engine tick`, `engine status` and register the group

Depends on: Task 9, Task 10, Task 12, Task 13

Covers: REQ-1210002

Design sections 4.3, 5.2 and 6.1 of `./source.md`. Before this task is done, count the lines of `src/superclaude/cli/engine/*.py` by the command of the Constraints, record the count, and stop to ask the owner when it exceeds 600. Create `src/superclaude/cli/engine/cli.py` with a click group `engine` holding `tick --root <checkout> [--module NAME]` and `status [--root <checkout>] [--json]`, and register it in `src/superclaude/cli/main.py` after the `asks` registration (lines 593-595) with the same deferred-import style. `--module NAME` accepts only a registered module whose trigger is `engine-tick` and runs only that module, and only if it is due; an unknown name or `asks` exits 2 with a usage message before the lock is taken, reading and writing nothing. `tick` resolves `--root` to an absolute path, takes the tick lock (printing `skipped_overlap` and exiting 0 when held, reading and writing nothing), reads each tick module's state, marks a leftover `running` as `interrupted`, selects due modules, prints `nothing_due` and starts no worker when none is due, and otherwise starts the worker and prints one JSON object with `schema_version`, `status` (`skipped_overlap`, `nothing_due`, `ran`), `root` and per-module `name`, `status`, `reason_code`, `duration_s`. It exits 0 for those three outcomes (a module's own `failed` status is in its record, not the exit code), 2 for a usage error and 1 only when the controller itself fails; the exit codes and the JSON shape are design proposals recorded as items to confirm in section 12.2 of `./source.md`. No module on the tick path reads `Path.cwd()` or calls `_check_root(None)`, and any child process a module starts gets `cwd=root`. `status` never writes, never repairs and takes no lock; it prints per module the `trigger`, `cadence_s`, the state record and health (the sweep module is unhealthy when its state is absent or unusable, with a problem text, or its `last_complete_scan_at` is absent or older than 600 s; for asks it prints its trigger and no ask-net health). Add `tests/engine/test_cli.py`: a tick with nothing due finishes in under one second and starts no worker; a tick over a fake registry module prints exactly one JSON object on stdout; a tick started from `/tmp` scans the given root; a tick against a temporary run ledger leaves its bytes unchanged (the Run-ledger `last_scan_at` is written only by `asks relay`); `engine tick --module asks` exits 2, leaves the Run-ledger bytes unchanged and creates no engine folder; `engine status` writes nothing; a recorder test that `asks relay --check` starts no engine worker, takes no engine lock and writes no engine state; and a test with the real `is_due` and a fake module that ends `degraded` on every attempt, ticked every 60 s for 20 minutes of an injected clock, that shows at most two attempts per cycle and no advance of `last_complete_scan_at`.

Acceptance criteria:
- `superclaude engine status --json` lists exactly two modules: `sweep` (`trigger` `engine-tick`, `cadence_s` 300) and `asks` (`trigger` `orca-automation`, `cadence_s` 300, no ask-net health).
- Nothing in the code base starts `engine tick`: no crontab line, no coordinator call and no automation change is added.
- The new tests pass; dependents `src/superclaude/cli/main.py` registrations for `sweep` (line 587) and `asks` (line 595) are unchanged in behaviour and `tests/sweep/test_cli_registration.py` passes; gate G passes.
- The line count of `engine/` is recorded in the task result and is at most 600, or the owner has decided.

## Phase 6: Per-module read-only boundary

## Task 15: Add the engine allowlist check and the per-module policy objects

Depends on: Task 9, Task 10

Covers: REQ-1210003

Design section 7 of `./source.md`. Create `src/superclaude/cli/engine/allowlist.py` with one check function (exact template match with placeholders and forbidden tokens, the same rules as `check_orca_argv` at `src/superclaude/cli/sweep/probes.py:304`) and `ArgvRejected`, a subclass of `OSError` and never `ValueError`. The sweep module keeps its policy as the objects `probes.ALLOWED_ORCA` (line 61) and `probes.ALLOWED_GIT` (line 94) with its existing matchers `probes.check_orca_argv` and `probes.check_git_args`, unchanged; those tuples and the pins `tests/sweep/test_probes_allowlist.py` (lines 420-448 and 3336) stay as they are. In `src/superclaude/cli/asks/module.py` declare the ask policies as data: read (`orchestration run-list --json`, `git remote get-url origin`), control plane (`automations list --json` and the `automations create` shape of `src/superclaude/cli/asks/net.py:31-54`) and send (the `orchestration send ... --type status ... --json` shape of `src/superclaude/cli/asks/relay.py:279-291`), and fill the asks `SPEC.allowlist` with the read policy; the send policy defines `<subject>` and `<body>` as free text matched with DOTALL, and its accepted vectors include a real `format_body` output. In `src/superclaude/cli/sweep/module.py` declare `RUN_LEDGER_ORCA` (`run-list`, `worktree list`, `task-list`, `worker-list`) for the `sweep ledger` command; it is not added to the sweep read policy. `orchestration run-current` is not in the ask read policy: it is checked by `ALLOWED_ORCA` through `probes.bind_run`. Add new tests `tests/engine/test_allowlist_sweep.py` (identity: `SPEC.allowlist.orca is probes.ALLOWED_ORCA` and `.git is probes.ALLOWED_GIT`), `tests/engine/test_allowlist_asks.py` (accepted vectors plus extra-token, reordered-token and malformed-placeholder cases for each ask policy) and `tests/engine/test_allowlist_isolation.py` (the ask read check refuses an argv only the sweep policy allows, and the sweep check refuses an argv only the ask policy allows, before any process starts; `send`, `automations create`, worker termination, `--include-remote` and a shell string are refused on both read paths). Confirm against `probes.py` lines 61-111 which argv each policy really allows before choosing the isolation vectors, and never widen `ALLOWED_ORCA`.

Acceptance criteria:
- `ArgvRejected` is an `OSError`, so a runtime rejection on the ask path is caught where `OSError` is caught (`discover_project_run` in `relay.py`).
- The three new test files pass and the existing allowlist pins pass unchanged.
- The runtime checks are not yet wired into any live call at the end of this task; gate G passes.
- The line count of `engine/` is recorded in the task result and is at most 600, or the owner has decided.

## Task 16: Add the call-site inventory, zero-invocation, harness and static tests with the checks off

Depends on: Task 15

Covers: REQ-1210003

Design sections 7 and 8 (step S9, first half) of `./source.md`. Add new tests under `tests/engine/` with the runtime checks still switched off. A call-site inventory test enumerates every subprocess path the two modules and their shared helpers reach (the Orca calls in `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/cli/asks/net.py`, `src/superclaude/cli/sweep/ledger.py`, the git call through `subprocess.run` in `relay.py`, and every `orca_runner` call in `tests/paid/`) and asserts each argv passes the policy of its caller; it fails on a new path that bypasses a policy or on a send that bypasses the send policy. A zero-invocation test proves a rejected argv starts no process. Extend the harness test of Task 3 so it asserts that none of the argv of `tests/paid/harness.py` is rejected when sent through `ledger.orca_runner`. A static AST test checks every literal argv passed to `orca_runner` in `src/superclaude/cli/asks/*.py` and `src/superclaude/cli/sweep/ledger.py` against its caller's policy; it is the only check that sees the git call.

Acceptance criteria:
- The inventory passes on every current argv, including the harness's `worktree create`, `terminal send`, `automations remove`, `automations runs` and `worktree rm --force`.
- The AST test fails when a literal argv outside its caller's policy is added (shown once, then removed).
- Whether `sweep ledger --add` makes an Orca call (`src/superclaude/cli/sweep/ledger.py:553`) is settled by this inventory and the result is written in the task result; gate G passes.

## Task 17: Build the checked ask runners and switch the runtime checks on

Depends on: Task 16

Covers: REQ-1210003

Design section 7 of `./source.md`. In `src/superclaude/cli/asks/module.py` (or a small helper beside it) build three checked runners over the unchecked `orca_runner`: read, control plane and send. Each checks the argv with `engine.allowlist` first, then calls the name it wraps looked up at call time (`relay.orca_runner`, `commands.orca_runner`), so the existing patches and fake runners still land. Wire `discover_project_run` and the run lookup in `src/superclaude/cli/asks/relay.py` to the read runner, `orca_send` (line 277) to the send runner, and `install_net_command` and `net_status_command` in `src/superclaude/cli/asks/commands.py` to the control-plane runner. `ledger.orca_runner` itself stays unchecked for `sweep ledger` and for `tests/paid/harness.py`, and no check is placed inside it. Switch the checks on only after the inventory test of Task 16 passes on every current argv. Update the tests of Task 16 so they now exercise the live checks.

Acceptance criteria:
- A rejected argv on any ask runner raises `ArgvRejected` before any process starts, and `asks relay --check` still exits 0 for it where it did before.
- `tests/sweep/test_readonly.py` (recorded-argv tests) passes unchanged and no Orca or git call is added to any existing path.
- Dependents `tests/asks/test_asks.py`, `tests/asks/test_run_discovery.py`, `tests/run_ledger/` and `tests/paid/test_harness.py` pass unchanged; gate G passes.

## Phase 7: Primitive text and the developer guide

## Task 18: Point the schedule text at the engine and refresh the required copies

Depends on: Task 14

Covers: REQ-1210002

Design step S10, first part (sections 8 and 10 of `./source.md`). Edit the sentence that gives the sweep interval in `src/superclaude/commands/sweep.md` (line 22) and the coordinator rule text in `src/superclaude/core/HOW-WE-WORK.md` (line 376) so that each says the sweep module's interval is set by the engine (`cadence_s` of 300 seconds) and is shown by `superclaude engine status`, while keeping the existing rule that the coordinator runs a sweep at most once every five minutes and that a person may still type `/sc:sweep`. Do not write that anything starts the tick yet: call the 300 s the declared cadence of a tick not yet scheduled and keep WC-16 (the coordinator's five-minute sweep rule) as the live rule. After editing `src/superclaude/core/HOW-WE-WORK.md`, copy it byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` and re-run the level-table copy into `src/superclaude/core/CLAUDE.md`, as the project `CLAUDE.md` requires; then run `make sync-dev` and `make verify-sync`. Name no `src/superclaude/...` path inside the edited primitives.

Acceptance criteria:
- The sweep command text and the coordinator rule text name the engine as the place the sweep interval is set, and say that `superclaude engine status` shows it; the existing statements that the coordinator runs a sweep at most once every 5 minutes and that nothing starts the sweep automatically stay true and stay in the text.
- The third schedule source, the `*/5 * * * *` trigger literal in `src/superclaude/cli/asks/net.py`, is not edited: it stays pinned by the test of Task 3 and is derived from the asks module only at cutover step 2 (Task 19 records this exception in the guide).
- `grep -rn 'src/superclaude' src/superclaude/commands src/superclaude/core` finds no new hit from this edit.
- Dependents pass unchanged: `tests/commands/test_sweep_command.py` (line 25), `tests/commands/test_routing_plugin_parity.py`, `tests/core/test_claude_md_routing_block.py` and the other tests under `tests/core/`, and `tests/skills/test_worker_contract.py`; `make sync-dev` and `make verify-sync` pass and nothing under `.claude/` is staged.

## Task 19: Write the developer guide with the positions, the cutover steps and the follow-ups

Depends on: Task 14, Task 17

Covers: REQ-1210004, REQ-1210005

Design step S10, second part (sections 1.1, 8, 11 and 12 of `./source.md`). Create `docs/developer-guide/sweep-engine.md`. It records the four answers (how a module reads another module's output, the process model, configuration and registration and state location, and why `issue_watch` does not become a module), the module contract and the engine state files, the per-module read-only policies, the Stage 1 move order, the documented cron line with its pinned absolute paths and the two cutover steps (both marked as owner-approved later steps and not installed), and the nine follow-ups FU-1 to FU-9 each with its starting condition and its done condition as in section 11 of `./source.md`: the change watcher as module 3, the publication policy for quiet ticks, the split of `probes.py` by source, cutover step 1, re-export removal, the lock and atomic-write defect fixes, cutover step 2, the fail-open widening of `check`, and engine-owned read budgets. It also lists the open items for the owner from section 12 of `./source.md`: whether to switch the ask-net automation back on, whether to file the five follow-up candidates as issues, whether to run the live send check, and the order with issue 1285. The guide also names WC-16 as a fourth schedule source that is not repointed.

Acceptance criteria:
- The guide states each of the four answers in one short paragraph with the file or symbol it rests on.
- All nine follow-ups appear with their start and done conditions, so the later stages are tracked as follow-ups in the repository.
- The cron line in the guide matches the `engine tick` command surface built in Task 14 and is described as documented, not installed.
- The guide records that the `*/5 * * * *` trigger literal of the ask automation (`src/superclaude/cli/asks/net.py`) stays pinned and is derived from the asks module only at cutover step 2, so the one remaining schedule source that does not yet read the engine is named and not hidden.
- The guide names no step as decided that section 12.1 leaves to the owner; `make lint` and `make verify-sync` pass.
