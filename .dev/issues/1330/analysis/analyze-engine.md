# Analysis of src/superclaude/cli/engine (issue 1330, depth deep, focus security and architecture)

Scope: `src/superclaude/cli/engine/` on `origin/integration` at 258b94143431ae099a97ab6131aa32bd3b0b9f8f (1306 lines in 11 files), plus the call sites in `src/superclaude/cli/sweep/`, `src/superclaude/cli/asks/` and the tests under `tests/engine/` that the working-directory question touches. Every file was read with `git show origin/integration:<path>`, because the worktree branch may not hold PR 1325. Nothing was run or changed.

Codegraph: not used for this run; the lookups were Grep and Read over `git grep origin/integration`. Degraded: graph:none (no index was checked).

## What the engine does with the working directory

- The controller `run_tick` (`worker.py:443`) starts the worker with `cwd=resolved`, the scanned checkout (`worker.py:480-488`), `start_new_session=True`, a cleaned environment (`_worker_env`, `worker.py:328-366`) and `python -I -c <boot>` (`worker.py:66-70`, `worker.py:268-277`).
- `-I` already removes the cwd and every `PYTHON*` variable from Python's own import path, so the Python side of the class is closed. What is left is every other thing a child process reads relative to its cwd: executables found through `PATH`, loader variables, Node options, and any path variable the code resolves itself.
- The environment cleaning is a deny-list: `PATH` (`worker.py:350-354`), `ORCA_CLI_COMMAND` (`worker.py:355-361`), eight loader directory variables and three library variables (`worker.py:372-407`), `NODE_OPTIONS` (`worker.py:365`). Every PR 1325 review round added one more name to it (commits d56b1a9c9, f29ba4fe2, 14fa99cf7, 047ecc0d3, 4aeeda133, 08ff6e08d, ccf0bcb78, 8504c4e09).

## Findings

| # | Severity | Domain | Finding | Evidence |
|---|---|---|---|---|
| 1 | High | security | The class is open-ended. A deny-list of variables cannot be complete while the worker's cwd is attacker-controlled; the next review round will find another name. This is the premise of the issue and the code supports it. | `worker.py:328-407`; eight cleaning commits on `worker.py` since d56b1a9c9. |
| 2 | Medium | security, correctness | `XDG_STATE_HOME` is a member of the same class and is not in the list. `run_tick` passes no `--state-home` when none was given (`worker.py:473-479`), and the worker re-reads `XDG_STATE_HOME` (`state.py:131`), so a relative value resolves against the controller's cwd in the controller and against the checkout in the worker. The worker then writes `state.json` into whichever it resolved. Read from the code; not reproduced. The sweep reads the same variable again in `sweep/probes.py:1999` and `sweep/ledger.py:371`. | `state.py:128-134`, `worker.py:462-483`, `worker.py:179-214`. |
| 3 | Low | architecture | The trusted-cwd change is smaller than the issue suggests. No module reads the cwd (`contract.py:53`, guide line 37). Sweep git calls already pass `-C <path>` (`sweep/probes.py:419-422`). Orca calls pass no `cwd=` (`sweep/probes.py:360`, `engine/orca.py:40`), so they will inherit the new trusted cwd. The one Orca read that depends on the cwd, `worktree current`, is pinned and "not called" (`sweep/probes.py:88`). Each module already receives the checkout as `ModuleContext.root` (`worker.py:142-144`), which is the "explicit root argument" of D1-a. | `worker.py:142-144`, `contract.py:48-58`. |
| 4 | Low | architecture | Cwd-dependent code outside the tick path: `asks/relay.py:57` runs `superclaude sweep run` and `asks/relay.py:183` runs `git remote get-url origin`, both with no `cwd=` or `-C`; `sweep/commands.py:116` walks up from `Path.cwd()`. The asks module is not an `engine-tick` module and `asks relay --check` runs from the caller's own cwd, so none of these change with D1-a. They matter only if a later stage runs the asks module under the worker (a comment near the end of `asks/module.py` says the tick worker never runs it in Stage 1). | `asks/relay.py:57`, `asks/relay.py:183`, `sweep/commands.py:112-116`. |
| 5 | Low | quality | The requirement text that D1-a changes is in two places: FR-012 ("a child process it starts gets `cwd=root`") in the design spec source `.dev/tasks/done/TASK-WF-designSpec-20261211-122459/source.md:146` (the `ModuleContext` row), and the same FR cited for `schedule.is_due` at line 166 of that file. Only the first concerns the cwd. The developer guide (`docs/developer-guide/sweep-engine.md:37`) already says a module never reads the working folder, so the guide needs a statement of the worker's own cwd, not a correction. | spec source lines 146 and 166; guide line 37. |
| 6 | Low | quality | Tests that pin the old rule: `tests/engine/test_cli.py:129` (`"cwd": str(where.root)`), the fake module probe at `tests/engine/fake_modules.py:85`, and tests in `tests/engine/test_worker.py` whose comments name the checkout as the cwd (lines 371, 381, 395, 422, 437-449, 493, 577, 609, 707). Tests of `_worker_env` itself (lines 506-725) stay valid while the per-variable cleaning is kept. | grep over `tests/engine`. |

## Design options for the trusted working directory

These are options for the plan, not decisions.

- Candidate directories: `/` (root-owned, no user files), the per-root engine state folder (`engine_dir(key)`, mode 0700 under `$XDG_STATE_HOME`), or a fresh empty temporary directory. A directory the checkout owner can write to defeats the point. The state folder depends on `XDG_STATE_HOME` being absolute (finding 2), so resolving it to an absolute path in the controller comes first.
- With a trusted cwd, a relative `PATH` entry resolves against that directory, not the checkout, so the cleaning for `PATH`, `ORCA_CLI_COMMAND` and the loader variables is not needed for cwd reasons; absolute entries under the checkout are still a separate concern (`worker.py:350-361` drops them, and the issue says keep the cleaning until a test shows it is no longer needed).
- The worker's `--root` argument already carries the checkout (`worker.py:182`, `worker.py:269`), so no new argument is needed for the two Stage 1 modules; a module that starts a child process must pass `cwd=ctx.root` or `-C` itself, which FR-012 already says.

## Recommendations

1. Pin the new rule with a test first: a checkout holding an executable `bin/probe` and a relative `PATH`, startup option and loader entry that would reach it, and a worker that never uses them (the issue's first done-when item). `tests/engine/test_worker.py:437-475` (`tools_seen`) already has this shape.
2. Change `Popen(cwd=...)` at `worker.py:481` to the trusted directory, resolve `XDG_STATE_HOME` and pass `--state-home` explicitly in `run_tick`, and update the worker docstring and the comment at `worker.py:62-65`.
3. Rewrite the tests listed in finding 6 and keep `_worker_env` tests.
4. Change FR-012 in the design spec source and add one paragraph to `docs/developer-guide/sweep-engine.md` stating the worker's working directory.
5. Leave `engine tick` unscheduled (pick-up note of the issue).

## Metrics

- Engine source: 1306 lines in 11 files; `worker.py` 501 lines; `tests/engine/test_worker.py` 986 lines.
- Test folders named by the issue's proof command: `tests/engine` (19 Python files), `tests/sweep` (17), `tests/asks` (6).
- Not measured: test run time, coverage.
