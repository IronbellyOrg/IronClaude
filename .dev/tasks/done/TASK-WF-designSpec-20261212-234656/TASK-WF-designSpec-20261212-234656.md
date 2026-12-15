---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261212-234656
version: "1"
priority: Medium
created_date: "2026-12-12"
---

# Run Sweep Engine modules from a trusted working folder with an explicit root (issue 1330)

Source: ./source.md
Goal: The engine worker starts in `/` instead of the scanned checkout, the checkout reaches every module only through the explicit root, and the state paths, the sweep's Orca binding, the tests and the documentation all agree with that rule.

## Constraints

- The source is the design spec snapshot `./source.md` (its last section, "Revision 1", lists the review findings this plan answers); tasks cite its section numbers (for example section 4.1) and decision ids (DR-1 to DR-13). Its failure ids F1 to F11 and requirement ids FR-1 to FR-10 are the design's own.
- No safeguard of `_worker_env` or `_clean_loader_vars` in `src/superclaude/cli/engine/worker.py` is removed or weakened; no new environment variable, command option, config file or process start is added to production code.
- `engine tick` stays unscheduled: no task writes a cron line or an installation step.
- Production budget (design DR-10): at most 25 counted lines added to `src/superclaude/cli/engine/worker.py` and about 45 across `worker.py`, `src/superclaude/cli/engine/state.py`, `src/superclaude/cli/engine/cli.py`, `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/module.py`; counted as added non-comment, non-blank lines of `git diff`. It is a drift alarm, not a target.
- Edit only files under `src/superclaude/`, `tests/`, `docs/` and the one design-spec file named in Task 16; never edit mirrors under `.claude/`.
- Python and pytest are run through `uv run` only.
- Evidence a task owns goes under `./artifacts/` in this package. The design spec names `.dev/issues/1330/` for its recorded checks; this plan keeps them in `./artifacts/` (that folder is staged with the package), and the final report links them and names `.dev/issues/1330/` as superseded for them.

## Phase 1: The proof that fails first

## Task 1: Add the three fake module behaviors for the proof tests

Add the behaviors `runs`, `runs_control` and `orca_where` to `tests/engine/fake_modules.py`: append the three names to `BEHAVIORS` (lines 26-41) and add one branch each to `Fake.gather` (lines 49-94). The loop at lines 128-130 then exposes `M_runs`, `S_runs`, `M_runs_control`, `S_runs_control`, `M_orca_where` and `S_orca_where` with no further edit. Source: design spec sections 8.2 and 8.3.

Behavior `runs` attempts one case, chosen by the test-selected environment variable `SC1330_CASE` (any equivalent way to pass the case is fine), by `subprocess.run(..., check=False)` with `OSError` caught:
- `relative_executable` runs `["bin/sc1330probe"]`.
- `relative_path_entry` and `empty_path_element` run `["sc1330probe"]`; the test decides the worker's `PATH`.
- `relative_orca_command` calls `superclaude.cli.engine.orca.orca_runner(["x"])` (`src/superclaude/cli/engine/orca.py:30`) and catches `FileNotFoundError`.
- `module_built_path` runs `["sc1330probe"]` with `env={**os.environ, "PATH": "bin"}` built by the module itself, after the controller's cleaning has run.
- `bash_env` runs `["bash", "-c", ":"]` and `node_options` runs `["node", "-e", "0"]`; when the program is missing the attempt is recorded as not attempted with outcome `missing`.

After the attempt `runs` writes `<state_dir>/runs.json` holding the case name, whether it was attempted, the outcome (a return code or an exception class name), `os.getcwd()`, `str(ctx.root)` and the result of `orca_binary_path()` (`orca.py:15`). Behavior `runs_control` runs `["bin/sc1330probe"]` with `cwd=ctx.root` and writes the same record under the case name `control`. Behavior `orca_where` calls `orca_runner(["x"])` and writes `<state_dir>/orca_where.json` with the return code.

Acceptance criteria:
- `tests/engine/fake_modules.py` lists `runs`, `runs_control` and `orca_where` in `BEHAVIORS`, and `fake_modules.M_runs`, `fake_modules.S_runs_control` and `fake_modules.S_orca_where` resolve.
- `uv run pytest tests/engine -q` still passes, because no existing test uses the new behaviors.
- Every record the behaviors write holds the working folder of the process (`os.getcwd()`), so Task 2 and Task 7 can assert on it.

## Task 2: Add the proof test and its negative control, and record that the proof fails today

Depends on: Task 1

Covers: REQ-1330001

In `tests/engine/test_worker.py` add `test_a_relative_executable_or_startup_file_in_the_checkout_is_never_used`, parametrized over `cleaning` in `real` and `passthrough` and over the seven cases named in Task 1, and `test_the_probe_runs_when_a_module_chooses_the_checkout_as_cwd`. Source: design spec section 8.2.

Also add one helper to `tests/engine/test_worker.py`, `trusted_root_or_skip()`, which reads `os.stat("/")` and calls `pytest.skip` with the reason "this host's / fails the worker folder rule (owner not 0 or the engine user, or group or other writable)" when `st_uid` is not in `{0, os.geteuid()}` or `st_mode & 0o022` is set (the rule of `worker_cwd`, design spec section 4.1; on such a host the engine refuses to tick, spec section 7, F2 and F3). Every new test of this plan that runs a real tick (Tasks 2, 7 and 9) calls it first; existing tests are not changed.

Setup, modeled on `tools_seen` (lines 437-458): the `where` fixture (line 49) gives the checkout and the state home; the checkout holds executables `bin/sc1330probe` and `bin/sc1330orca` and a copy `sc1330probe` at its top, each a `#!/bin/sh` script that appends its own file name to a marker file under `tmp_path`, plus `pwn.sh` (appends a marker line) and `pwn.js` (appends a marker line through `require('fs').appendFileSync`); the controller runs from `tmp_path` through `monkeypatch.chdir(tmp_path)`. Per case the test passes the case and its environment to `worker.run_tick(where.root, specs=[spec_for("runs")], refs=["fake_modules:S_runs"], state_home=where.home, env={**ENV, ...})`: `relative_path_entry` sets `PATH=bin` followed by `os.defpath`; `empty_path_element` sets `PATH=` followed by `:` and `os.defpath` and uses the top-level `sc1330probe`; `relative_orca_command` sets `ORCA_CLI_COMMAND=bin/sc1330orca`; `bash_env` sets `BASH_ENV=pwn.sh`; `node_options` sets `NODE_OPTIONS=--require=./pwn.js`. In `passthrough` the test replaces `worker._worker_env` with a function of the real signature `(env=None, root=None)` that returns `{**(os.environ if env is None else env), worker.WORKER_PATH_VAR: str(HERE)}`, because `run_tick` calls it with two arguments (`src/superclaude/cli/engine/worker.py:483`; the definition is at `worker.py:328-330`); the working folder is then the only defence.

Assertions per case: no marker file exists; `ran_ok(result)` (line 366); `runs.json` records an attempt (except a program that is missing); its `cwd` is `/`; and the resolved Orca path, when there is one, does not resolve under the checkout, asserted with a realpath comparison and never as `is None`. The `bash_env` and `node_options` cases call `pytest.skip` with a reason when `bash` or `node` is not found; the other five cases never skip (apart from the `trusted_root_or_skip()` host check). The negative control runs the tick with the `runs_control` behavior and asserts that the marker holds `sc1330probe`, which proves the plant is live; it skips with a reason only when the probe cannot be executed at all (a `noexec` temporary folder).

Then, before any production change, run the new tests against today's code and save the output: `uv run pytest tests/engine/test_worker.py -k "relative_executable_or_startup_file or probe_runs" -q -rs` redirected to `./artifacts/proof-fails-before-change.log`.

Acceptance criteria:
- Against the unchanged code (worker cwd still the checkout) the `relative_executable` case and the `module_built_path` case fail in both cleaning modes (the module builds its own `PATH` after the controller's cleaning), and the negative control passes; `./artifacts/proof-fails-before-change.log` shows these failures and the passing control, lists every other failure and every skip with its reason, and shows no `TypeError` from the pass-through stand-in.
- No fixture name collides with a real program: the test uses only `sc1330probe` and `sc1330orca`.
- `trusted_root_or_skip()` exists, and a test that calls it is reported as skipped with the stated reason when `os.stat` of `/` is patched to fail the rule.

## Phase 2: One absolute state base

## Task 3: Add `state_base` and make `engine_dir` use it

Edit `src/superclaude/cli/engine/state.py`: add `state_base(state_home: str | os.PathLike | None = None) -> Path` above `engine_dir` (line 129) and change `engine_dir` to return `state_base(state_home) / "superclaude" / "engine" / key`. Source: design spec sections 4.2 and 5.4.

`state_base` takes a non-empty `state_home`, else a non-empty `XDG_STATE_HOME` of the process environment, else `~/.local/state` (the current logic at lines 129-133), and returns `Path(os.path.abspath(...))`. It does no tilde expansion, because no reader of `XDG_STATE_HOME` expands one (`state.py:131`, `src/superclaude/cli/sweep/ledger.py:371`, `src/superclaude/cli/asks/store.py:44`), and does no I/O. The signature of `engine_dir` and of `module_state_path` (line 136) does not change. Dependents that must keep working: `tick_lock` (`src/superclaude/cli/engine/schedule.py:41`), `module_state_path` (`state.py:139`), `engine status` (`src/superclaude/cli/engine/cli.py:96`) and the tests in `tests/engine/test_schedule.py`, `tests/engine/test_state_record.py`, `tests/engine/test_cli.py` and `tests/engine/test_worker.py`.

Add unit tests to `tests/engine/test_state_record.py`: an explicit relative `state_home`, a relative `XDG_STATE_HOME` with no `state_home`, and the default home (HOME moved to `tmp_path`, `XDG_STATE_HOME` unset) each give an absolute `Path`; an explicit value wins over `XDG_STATE_HOME`; an empty `state_home` and an empty `XDG_STATE_HOME` fall through to the next source.

Acceptance criteria:
- `state_base` returns an absolute path in each of the cases above, and `engine_dir(key, state_home)` equals `state_base(state_home) / "superclaude" / "engine" / key`.
- `uv run pytest tests/engine/test_state_record.py tests/engine/test_schedule.py tests/engine/test_cli.py -q` passes with no assertion changed.
- The production diff of this task is about 7 lines in `state.py` and nothing else.

## Phase 3: The worker starts in the trusted folder

## Task 4: Start the worker in `/` through `worker_cwd`

Depends on: Task 2, Task 3

Covers: REQ-1330001

Edit `src/superclaude/cli/engine/worker.py`: add `WORKER_CWD = "/"` beside `WORKER_PATH_VAR` (line 61); add `class UntrustedCwd(ValueError)`; add `worker_cwd(root: str | os.PathLike) -> str`; import `state_base` in the import block of lines 42-51; and wire `run_tick` (line 443). Source: design spec sections 4.1, 5.1 and DR-1 to DR-4.

`worker_cwd` checks in this order and raises `UntrustedCwd` with exactly one of three fixed message tokens: `_inside(WORKER_CWD, root)` (line 424) gives `root_holds_cwd`; an `os.stat(WORKER_CWD).st_uid` that is not in `{0, os.geteuid()}` gives `cwd_not_owned`; `st_mode & 0o022` gives `cwd_group_or_other_writable`; otherwise it returns `WORKER_CWD`. One `os.stat`, no writes. The message never holds a path or an environment value. An `os.stat` that fails (an unreadable `/`) is not turned into one of the tokens: its `OSError` propagates and the controller exits 1 with the class name only. In `run_tick`, after `resolved = Path(root).resolve()` (line 462): `cwd = worker_cwd(resolved)`, then `state_home = state_base(state_home)` (one rebinding, so the lock at line 465, the plan at 470, `worker_argv` at 477 and the summary at 492 read the absolute value with no further edit), then the existing `with tick_lock(...)`; and replace `cwd=resolved` (line 482) by `cwd=cwd`. `run_tick`'s signature, `worker_argv` and `main` do not change. Dependents: `tick_command` (`src/superclaude/cli/engine/cli.py:56`) and the helpers `tick`, `tick_with` and `tools_seen` of `tests/engine/test_worker.py`.

Also change the one existing assertion that pins the old cwd: `tests/engine/test_cli.py:129`, `assert seen == {"root": str(where.root), "cwd": str(where.root)}`, becomes `"cwd": "/"`.

Acceptance criteria:
- The worker starts from a trusted working directory outside the scanned checkout: the `where` fake of `tests/engine/test_cli.py` records `cwd == "/"` and the absolute resolved checkout as `root`, so each module receives the checkout root explicitly.
- A relative executable or startup option placed in the checkout is never used: the proof tests of Task 2 pass in both cleaning modes (every proof case, and the negative control); save `uv run pytest tests/engine/test_worker.py -k "relative_executable_or_startup_file or probe_runs" -q -rs` to `./artifacts/proof-passes-after-change.log`, which shows the five never-skip cases and the negative control passed, and the `bash_env` and `node_options` cases executed (or, where `bash` or `node` is missing on this host, the skip reason).
- Restoring only `cwd=resolved` in the `Popen` call makes the `relative_executable` case fail again (the revert check, run once by hand and noted in the log).
- `uv run pytest tests/engine -q` passes, including the kill-point, overlap, nothing-due (`tests/engine/test_cli.py:101-115`) and `_worker_env` tests with their assertions unchanged.
- The `worker.py` diff of this task and Task 8 together stays within 25 counted added lines.

## Task 5: Print the refusal reason and test the exit code of a refused tick

Depends on: Task 4

Covers: REQ-1330001

Edit `src/superclaude/cli/engine/cli.py`: in `tick_command` (lines 45-59) import `UntrustedCwd` next to `run_tick` (line 48) and make the handler at lines 57-59 print `[engine tick] <class name>` as today and, for an `UntrustedCwd`, append `: <message>` (one of the three fixed tokens). The exit code stays 1 and nothing is printed on stdout. Source: design spec sections 4.3 and 5.2, F1.

Add `test_engine_tick_with_root_slash_exits_1` to `tests/engine/test_cli.py`, using the `run`/`tick` helpers (lines 61-66): `run("tick", "--root", "/")` exits 1, stdout is empty, stderr is `[engine tick] UntrustedCwd: root_holds_cwd`, and the engine state folder (`where.xdg`) holds no `superclaude` folder afterwards. Dependents: `status_command` (`cli.py:117`) is not touched.

Acceptance criteria:
- A tick whose root is `/` exits 1 with `[engine tick] UntrustedCwd: root_holds_cwd` on stderr and nothing on stdout.
- No engine folder and no lock file exist after the refused tick.
- A failure of any other kind still prints only its class name, as before (the existing test for the controller-failure case, if present, keeps its assertion).

## Task 6: Add the fail-closed and boundary tests for `worker_cwd`

Depends on: Task 4

Covers: REQ-1330001

Add tests to `tests/engine/test_worker.py` (design spec sections 7 and 8.3, F1 to F4). Never change the mode of the real `/`; patch `os.stat` as seen from `superclaude.cli.engine.worker` instead. That patch replaces the global `os.stat` (the module does `import os`, `worker.py:24`), so the fake returns the mocked metadata only for the path `/` and calls the real `os.stat` for every other path, which keeps `Path.is_dir`, `mkdir` and the tick lock working.
- `test_worker_cwd_refuses_a_root_that_holds_it`: `worker.run_tick("/", specs=[spec_for("ok")], state_home=<tmp folder>)` raises `UntrustedCwd` with the token `root_holds_cwd`, and `engine_dir(root_key("/"), <tmp folder>)` does not exist.
- Mocked-metadata tests: an owner that is neither 0 nor `os.geteuid()` gives `cwd_not_owned`; mode `0o775` gives `cwd_group_or_other_writable`; owner 0 with mode `0o755` is accepted; an unreadable `/` (the patched `os.stat` raises `OSError` for `/`) makes `run_tick` raise that `OSError` (not `UntrustedCwd`) and starts no worker.
- On every refusal `subprocess.Popen` is never called and no module record is written (patch `subprocess.Popen` to fail the test if called).
- `test_the_lock_is_free_after_a_failed_spawn`: patch `subprocess.Popen` to raise `OSError`, call `run_tick`, expect the exception, then take `schedule.tick_lock(where.key, where.home)` and expect it to succeed.
- A tick through a symlinked root (a symlink to `where.root`) records the same cwd `/` and the same absolute `root` as the real path.
- With a state home inside the checkout the worker cwd is still `/`.

Acceptance criteria:
- Each of the three causes is raised with its own token, the accepted case returns `/`, and an unreadable `/` raises `OSError` and starts no worker.
- A refused or failed tick leaves the tick lock free and writes no module record.
- `uv run pytest tests/engine/test_worker.py -q` passes with no existing assertion changed.

## Task 7: Add the test that an Orca child starts in the worker's folder

Depends on: Task 1, Task 4

Covers: REQ-1330001

Add `test_an_orca_child_starts_in_the_worker_folder` to `tests/engine/test_worker.py` (design spec section 8.3, row for D-2). The test calls `trusted_root_or_skip()` of Task 2 first, writes an executable `#!/bin/sh` script under `tmp_path` that records `pwd` into a file under `tmp_path`, passes its absolute path as `ORCA_CLI_COMMAND`, and runs one tick with the `orca_where` behavior of Task 1 (`refs=["fake_modules:S_orca_where"]`). `engine/orca.py` `orca_runner` (line 30) passes no `cwd=`, so the child inherits the worker's folder.

Acceptance criteria:
- The recorded `pwd` is `/`, so every Orca child of the worker inherits the trusted folder.
- The test needs no live Orca and passes on a host that has none.
- `uv run pytest tests/engine/test_worker.py -k orca_child -q` passes.

## Phase 4: Environment values that depend on the folder

## Task 8: Make the three state and ledger variables absolute in `_worker_env`

Depends on: Task 4

Edit `src/superclaude/cli/engine/worker.py`: add `_CWD_RELATIVE_VARS = ("XDG_STATE_HOME", "SUPERCLAUDE_RUN_LEDGER", "SUPERCLAUDE_ASK_LEDGER")` beside `_LOADER_LIB_VARS` (line 382) and one loop in `_worker_env` (lines 328-366) before `return out`. Source: design spec sections 4.1 and DR-5, DR-6.

For each name: a non-empty value of `XDG_STATE_HOME` becomes `os.path.abspath(value)` against the controller's cwd, the caller's value being kept and not replaced by the state base; a non-empty value of the two ledger names becomes absolute the same way unless it starts with `~` (the worker expands those itself with its own `HOME`, `src/superclaude/cli/sweep/ledger.py:370`, `src/superclaude/cli/asks/store.py:43`); empty and absent values are left untouched; the mapping passed in is never changed (the existing rule of the docstring at lines 331-339). The names are literals because `tests/engine/test_import_boundaries.py:18-23` forbids `engine/` from importing `sweep` or `asks`.

Add unit tests to `tests/engine/test_worker.py` next to the other `test_worker_env_*` tests (lines 506-764): `XDG_STATE_HOME="s"` becomes absolute against the controller cwd (set with `monkeypatch.chdir`); `SUPERCLAUDE_RUN_LEDGER="~/l.json"` is unchanged; `SUPERCLAUDE_ASK_LEDGER=""` is unchanged; a literal `XDG_STATE_HOME="~/x"` becomes absolute against the controller cwd; the argument mapping is not changed; and `_CWD_RELATIVE_VARS` equals `("XDG_STATE_HOME", superclaude.cli.sweep.ledger.LEDGER_ENV, superclaude.cli.asks.store.LEDGER_ENV)` (tests may import both modules).

Acceptance criteria:
- The new rule touches only the three names, on the copy, and every existing test whose name starts `test_worker_env_` in `tests/engine/test_worker.py` (13 at this writing, lines 506-764) passes with its assertions unchanged.
- A rename of either ledger variable fails the literal-tuple test.
- The `worker.py` diff of Task 4 and this task together stays within 25 counted added lines.

## Task 9: Add the test that controller and worker use one state folder

Depends on: Task 3, Task 8

Add `test_a_relative_state_home_names_one_folder_in_both_processes` to `tests/engine/test_worker.py` (design spec sections 5.4 and 8.3, F6), parametrized over four cases, each run with `monkeypatch.chdir(tmp_path)` and each calling `trusted_root_or_skip()` of Task 2 first: an explicit relative `state_home="rel"` passed to `worker.run_tick`; a relative controller `XDG_STATE_HOME="rel"` with `state_home=None`; the default home (`HOME` moved under `tmp_path`, `XDG_STATE_HOME` unset); and a caller `env` whose `XDG_STATE_HOME` conflicts with an explicit absolute `state_home`. Use the `where` fixture (line 49) and the `tick` helper (line 84) or `worker.run_tick` directly with `spec_for("ok")`.

Acceptance criteria:
- In every case there is exactly one lock tree under the expected absolute base (`tmp_path/"rel"` for the first two cases), `ran_ok(result)` holds, and the summary status read from the controller's result equals the record read from that same file.
- In the conflicting-env case the engine state is under the explicit `state_home`, not under the caller's `XDG_STATE_HOME`.
- `uv run pytest tests/engine/test_worker.py -k one_folder -q` passes.

## Phase 5: The sweep stops guessing the Orca terminal

## Task 10: Add `guess_terminal` to `_build_context` and pass `False` from the sweep module

Covers: REQ-1330001

Edit `src/superclaude/cli/sweep/commands.py`: change `_build_context(now, span, checkout, scope, runs)` (lines 515-521) to take a keyword-only `guess_terminal: bool = True`, and inside the existing inner `try` (line 537), before `probes.bind_run(budget)` (line 538), raise `probes.BindingError("no Orca identity")` when `guess_terminal` is false and `os.environ.get("ORCA_AGENT_SESSION_ID", "").strip()` is empty and `os.environ.get("ORCA_TERMINAL_HANDLE")` is empty. The existing `except probes.BindingError` branch (lines 540-553) then reads the Run ledger and keeps only in-scope Runs, as it does today when `bind_run` fails. `os` is already imported (line 21). Edit `src/superclaude/cli/sweep/module.py`: the call at line 173 (`commands._build_context(now, span, checkout, scope, runs)` inside `SweepModule.gather`, line 159) passes `guess_terminal=False`. Source: design spec sections 4.4, 4.5 and 5.3, DR-7.

Reason: with no Orca identity, `orchestration run-current` infers the terminal from the cwd (`terminal-identity.js:153-156` and `selectors.js:115-133` of the installed Orca CLI), and from `/` the worktree scope is lost; a lone active terminal of the application would be returned and its bound Run skips the scope filter (`commands.py:537-552`). The two identity tests mirror the CLI: the session id is stripped, the terminal handle is not. Dependents: `sweep run` (the `run` function near `commands.py:606`) keeps the default `True` and is unchanged; the sweep tests that pass explicit `runs` never reach the guard, which sits inside `if not runs:`.

Acceptance criteria:
- With `guess_terminal=False` and no Orca identity set, `_build_context` makes no Orca call to find the Run and takes the Run-ledger branch.
- `uv run pytest tests/sweep -q` passes with no existing assertion changed, so manual `sweep run` behaves as before.
- The production diff of this task is about 6 lines across the two files.

## Task 11: Add the identity guard tests and the ledger pinning test

Depends on: Task 10

Covers: REQ-1330001

Add tests to part 2 of `tests/sweep/test_module_stages.py` (lines 164 onward), reusing `world` (line 27), `RUN` (line 23), `module_context` and `run_module` (lines 167-181) and the `patch_orca` fixture of `tests/sweep/conftest.py` (line 160). The existing `module_context` hard-codes `params={"runs": (RUN,)}`, so the guard tests build their own context with `params={}` (a variant of `module_context`, so that no run list is given) and call the module's stages as `run_module` does. Every test pins both identity variables with `monkeypatch.setenv` or `monkeypatch.delenv`, because a developer's Orca terminal sets `ORCA_TERMINAL_HANDLE` and CI does not. Write the Run ledger with a small local helper that follows `put_ledger` in `tests/sweep/test_ledger_input.py` (lines 83-103: version 1, `generated_at`, the `orca` and `counts` blocks and `runs` entries with `id`, `source` and `reasons`) and sets `SUPERCLAUDE_RUN_LEDGER`. The helper takes an optional `live_worktree_ids` per entry, because a Run is out of scope only when it names a worktree outside the project: `ledger_entry_in_scope` (`src/superclaude/cli/sweep/scope.py:123-134`) keeps an entry that has no usable `live_worktree_ids`. Each id has the shape `<id>::<absolute path>` (`scope.py:113-120`); an out-of-scope fixture Run names a path outside every folder of the project scope of `world.root`, and an in-scope Run names a path inside it. Source: design spec section 8.3 and F7, F8.
- No identity: zero `run-current` calls reach `patch_orca` and the in-scope ledger Runs are used.
- No identity and no ledger: `probes.BindingError` is raised, so the failure shows and is never an empty success.
- `ORCA_TERMINAL_HANDLE` set: exactly one `run-current` call (`("orchestration", "run-current")`).
- A whitespace-only `ORCA_AGENT_SESSION_ID` counts as absent.
- A canned answer for `run-current` that names a foreign Run, with no identity: zero binding calls, so that Run is never used.
- Pinning test: no identity and a ledger whose Runs all carry `live_worktree_ids` outside the project: the module returns `success` with the ledger source line, as `--run` does today, so a later change to that behavior is deliberate.

Acceptance criteria:
- The tests fail if `SweepModule.gather` passes `guess_terminal=True` again.
- The pinning test's ledger holds at least one Run that `ledger_entry_in_scope` rejects (asserted in the test), so the all-out-of-scope case is really exercised.
- `uv run pytest tests/sweep/test_module_stages.py -q` passes, and so does `uv run pytest tests/sweep tests/asks -q`.
- No test depends on the identity variables of the machine that runs it.

## Task 12: Record the Orca identity comparison

Depends on: Task 11

Create `./artifacts/orca-identity-check.md` in this package (design spec section 8.1, tier 4, and section 12, limit 4). It records, with the date, the host and the Orca version (`orca-ide --version` if the CLI answers): the output of `orca-ide orchestration run-current` run from `/` and from the checkout, once with the identity variables set as they are in this session and once under `env -u ORCA_TERMINAL_HANDLE -u ORCA_AGENT_SESSION_ID -u ORCA_CLI_CWD`; and one `engine tick` run without identity (`uv run superclaude engine tick --root <checkout>` under that environment) showing that the sweep took the ledger fallback. `ORCA_CLI_CWD` is unset because the installed Orca CLI reads it before its own working folder. The four `run-current` calls are read-only. The `engine tick` is not: it takes the tick lock, writes engine state under the state folder, publishes a report and `latest.json` and trims history under the checkout's gitignored `.dev/sweeps/` (`src/superclaude/cli/sweep/module.py:107-128`). Run it with `XDG_STATE_HOME` set to a temporary folder so no engine state lands in the real state folder, and with `SUPERCLAUDE_RUN_LEDGER` set to a Run ledger file written for the check (F1: `ledger_path` reads that variable before `XDG_STATE_HOME`, `src/superclaude/cli/sweep/ledger.py:366-372`, so a temporary `XDG_STATE_HOME` alone leaves the tick with no ledger and ends in the "no ledger" error); say in the file which folders it wrote to and which ledger file it used. If the environment refuses to run the Orca CLI, the file says so, with the refusal text, and marks the comparison as not run.

Acceptance criteria:
- The file exists and holds, for each of the four `run-current` runs, either the command output (with Run ids shortened to their first 8 characters) or the exact reason it could not be run.
- The file states in one line whether the two runs with identity matched from `/` and from the checkout, or that this was not established.
- The file records the identity-free tick result, or why it could not be run, names the folders that tick wrote to and the ledger file it used (F1), and contains no secret or token.

## Phase 6: A detector for new working-folder sites

## Task 13: Add the one-row change detector

Depends on: Task 4

Add one test to `tests/engine/test_callsite_inventory.py` (design spec section 8.3 and DR-8) with its own direct `ast` walk over `src/superclaude/cli/engine/*.py`, `src/superclaude/cli/sweep/*.py` and `src/superclaude/cli/asks/*.py`. Do not reuse the module's `FILES` list (lines 43-44), which holds the `asks` files plus `sweep/ledger.py` and `engine/orca.py` and omits `engine/worker.py` and `sweep/probes.py`. The test fails on any `cwd=` keyword argument or any `os.chdir(...)` call except the one allowed site, the `Popen` call in `run_tick` of `engine/worker.py`; it asserts a floor on the number of files walked; and a second test, the rogue-site self-check, writes a temporary source file with a `cwd=` keyword and proves the walk reports it. It is a change detector; the real-worker tests remain the proof.

Acceptance criteria:
- The walk finds exactly one site today (the spawn in `run_tick`) and fails when a second `cwd=` keyword or an `os.chdir` call is added in any of the three folders.
- The rogue-site self-check passes only when the walk flags the planted site.
- `uv run pytest tests/engine/test_callsite_inventory.py -q` passes, with its existing tests unchanged.

## Phase 7: Comments and documentation describe the rule

## Task 14: Rewrite the production comments and docstrings that call the checkout the worker's folder

Depends on: Task 4, Task 8, Task 13

Covers: REQ-1330002

Edit comments and docstrings only, no code, in three production files (design spec section 9, last rows):
- `src/superclaude/cli/engine/worker.py`: the comment at lines 62-65 ("The worker runs with cwd = the scanned checkout") becomes "The worker runs in `WORKER_CWD`; -I still ignores every PYTHON* variable and the user site"; the `_worker_env` docstring at lines 331-339 (the phrase "the worker's cwd" at line 335); the comments at lines 343-349, 363-364 and 369-371. Each says which half of a rule is meaning (a relative value keeps the caller's meaning, resolved against the controller's cwd) and which is safety (absolute entries into the checkout are dropped).
- `src/superclaude/cli/engine/contract.py:53`: the docstring of `ModuleContext` becomes "What a module gets for one attempt. A module never reads `Path.cwd()`; the checkout is `root`. A child a module starts names the checkout in its arguments (`git -C root`), never `cwd=root`."
- `src/superclaude/cli/engine/cli.py`: the module docstring (lines 1-6) gains one sentence that the worker runs in `/` and a root that holds `/` exits 1.

Acceptance criteria:
- A search of `src/superclaude/cli/engine` for the phrases "cwd = the scanned checkout", "the checkout as cwd" and "the worker's cwd" finds none that describe the checkout as the worker's folder.
- The docstring of `ModuleContext` states that a child a module starts never gets `cwd=root`, as the amended FR-012 does.
- `uv run pytest tests/engine -q` and `make lint` pass; the diff of this task contains no code change.

## Task 15: Reword the test comments that call the checkout the worker's folder

Depends on: Task 4

Edit comments only in `tests/engine/test_worker.py`, at the lines found by searching the file for `cwd`: line 371 ("The worker runs with cwd = the scanned checkout"), line 381, lines 422-423 ("the child's cwd (the checkout)"), line 493 ("with the checkout as cwd"), line 577 ("the worker's cwd") and line 707 ("an empty PATH would mean the cwd"). Each becomes a statement of what would happen if the worker's folder were the checkout ("would resolve inside the checkout if the worker's folder were there"), so the test keeps its meaning as a guard. No assertion changes.

Acceptance criteria:
- No comment in `tests/engine/test_worker.py` says the worker's cwd is the checkout.
- `git diff` of this task shows comment lines only.
- `uv run pytest tests/engine/test_worker.py -q` passes.

## Task 16: Amend FR-012 and name both copies

Depends on: Task 4

Covers: REQ-1330002

Edit `.dev/tasks/done/TASK-WF-designSpec-20261211-122459/source.md` at line 146, the Notes cell of the `ModuleContext` row: replace the clause "a child process it starts gets `cwd=root` (FR-012)" with the amended text from section 9 of `./source.md`: "A module never calls `Path.cwd()` or `_check_root(None)` on the tick path. The worker runs with `/` as its working folder, never a folder at or under the checkout, and a root that holds `/` is refused; the checkout reaches a module only as the absolute `ctx.root`, from the worker's `--root`. A child process a module starts names the checkout in its arguments (`git -C <root>`, Orca by id) and inherits the worker's folder; it is never started with `cwd=root` (FR-012, amended by issue 1330)." Line 166 of that file cites FR-012 for `schedule.is_due` only and stays unchanged. The original row in `.dev/brainstorms/20261211-020327-sweep-engine/merged-requirements.md` (line 291, in the issue-1210 worktree) is another session's untracked file and is not edited.

Also write `./artifacts/fr-012-copies.md` in this package: two lines naming each copy (path and line), saying which one was amended (the tracked `source.md:146`) and which was not (the untracked original), so the pull request body can name both.

Acceptance criteria:
- FR-012 describes the new rule: the amended cell in the tracked design-spec source says the worker runs in `/`, that the checkout reaches a module only as `ctx.root`, and that a child is never started with `cwd=root`.
- `./artifacts/fr-012-copies.md` names both copies and which one is amended.
- Only the one cell of line 146 changed in that file (`git diff` of that file shows one changed line).

## Task 17: Update the developer guide

Depends on: Task 4, Task 8, Task 10

Covers: REQ-1330001, REQ-1330002

Edit `docs/developer-guide/sweep-engine.md` in three places (design spec section 9 and DR-9):
- The `ModuleContext` row of the module-contract table (line 37): the cell already ends with "A module never reads the working folder."; replace that last sentence by "A module never reads the working folder; the checkout is `root`, an absolute path from `--root`."
- A new paragraph "The worker's working folder (issue 1330)" directly after the "Process model" paragraph (line 23). It states: the worker starts in `/` and why; `worker_cwd` refuses a root of `/` and a `/` that is not owned by root or the engine user or that others can write, with the reason on stderr; the `_worker_env` cleaning stays because a working folder does not stop an absolute path into the checkout, and an absolute startup option into the checkout (`BASH_ENV=/<checkout>/x.sh`, an absolute `--require`) is that separate concern; a module never passes `cwd=root`, and a test in `tests/engine/test_callsite_inventory.py` fails on any new `cwd=` or `os.chdir` site; the state home is resolved once to an absolute path, and `XDG_STATE_HOME`, `SUPERCLAUDE_RUN_LEDGER` and `SUPERCLAUDE_ASK_LEDGER` are made absolute (ledger values that start with `~` are left to the worker); `/` is an ancestor of every checkout and holds writable folders (`/tmp`, `/var/tmp`, `/dev/shm`), so no module may build a relative name that starts there or spells the checkout's own path; unsupported on the tick path: a state home inside the checkout, a relative `HOME` for anything but engine state, `TMPDIR`, `SSH_*`, `GIT_*`, a relative `XDG_STATE_HOME` for `engine status` run from another folder, and `ORCA_CLI_CWD`; a tick with no Orca identity takes the Run ledger, so it needs a present, fresh one (`superclaude sweep ledger` first). It says nothing that implies a schedule is installed.
- The "Cutover step 1 (FU-4)" paragraph (line 115): add the precondition "An identity-less tick uses the Run ledger; run `superclaude sweep ledger` first."

The proof that the issue's first acceptance criterion names is run here, after the last edit of the plan: `uv run pytest tests/engine tests/sweep tests/asks -q` and `make lint`, with their output saved to `./artifacts/acceptance-run.log`.

Acceptance criteria:
- `uv run pytest tests/engine tests/sweep tests/asks -q` passes as one command, and `make lint` passes; the combined output is in `./artifacts/acceptance-run.log`, which also notes whether the `bash_env` and `node_options` cases executed.
- The guide describes the new rule: the row, the new paragraph and the precondition are present, and the paragraph sits after the "Process model" paragraph and before "Configuration, registration and state location".
- No sentence in the guide says the worker runs in the checkout or that a schedule is installed; the cron example (lines 105-111) is unchanged and still marked "Documented, not installed".
- The paragraph names each unsupported value listed above, and `git diff` of the guide shows only these three edits.
