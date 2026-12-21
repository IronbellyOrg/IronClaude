---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-brainstormMerged-20261220-201052
version: "1"
priority: Medium
created_date: "2026-12-20"
---

# Sweep Engine scans every project of the workspace and reports a blind scan as degraded

Source: ./source.md
Goal: `superclaude engine tick --workspace DIR` finds every ready checkout directly under the workspace on each tick, scans them one after another inside one time budget, exits 0 with `no_project` when there is none, and a scan of a folder that is not a project reports `degraded` with `scope_unknown` instead of success.

## Constraints

- Changes stay in this repository. The Coder startup template (`aidev-startup`, block `aidev02-engine-tick`) is a separate pull request in another repository and is not edited here; its test (A9 of the source) is out of scope, and Task 6 only writes the handoff text for it.
- `--root` keeps its exact behaviour, so the old cron line works on the new build. Project scope in `src/superclaude/cli/sweep/scope.py` is not widened to the workspace, and old `engine-root` state and reports are not deleted.
- New engine files (`discover.py`, `workspace.py`) must not import `superclaude.cli.sweep` or `superclaude.cli.asks`; `tests/engine/test_import_boundaries.py` enforces this for every file in `src/superclaude/cli/engine/`.
- Projects run one after another. Parallel scans are an unresolved decision of the source and are not built.
- Nothing writes `.dev/sweeps/` into a foreign repository's `.git/info/exclude`; the source marks that write as needing the owner's decision, so it is not built and reports in foreign repositories may show as untracked files.
- The per-project cap of the source (`term_after_s` of at most 100 s) also bounds the `asks` and `coord_watch` modules that run after the sweep in the same project tick (their timeouts are 45 s and 60 s). One worker deadline (at most 105 s) covers all three modules, so a project whose sweep always runs to the cap has those two cut every cycle, not only once (M12); stage one runs `--module sweep` only, so none is cut yet. This follows the source formula and is recorded here so a reviewer does not read it as a defect of the tasks.
- The Orca `repo list --json` reply shape (an `ok` envelope holding a `repos` list whose rows carry `kind` and a folder `path`) is taken from the source and was not observed from a live Orca, because a worker cannot call Orca. Task 3 treats any other shape as an Orca failure.

## Phase 1: Report a blind scan as degraded

## Task 1: Give an unknown project scope the reason `scope_unknown`

Edit `SweepModule.output` in `src/superclaude/cli/sweep/module.py` (reasons are defined at lines 42-43, the decision at lines 330-337): add a constant `REASON_SCOPE = "scope_unknown"` and set it as the reason when `result.ctx.scope is None or not result.ctx.scope.known`, ahead of `coverage_incomplete` and `latest_not_written`, so a blind scan is `degraded` and not `success`. Do not change `project_scope` in `src/superclaude/cli/sweep/scope.py`, the Orca worktree filtering in `src/superclaude/cli/sweep/probes.py`, or report publication: the report and `latest.json` are still written for such a root. Extend `tests/sweep/test_module_stages.py` using its `world` fixture, whose root holds an empty `.git` folder (known scope) and must keep giving no reason.

Acceptance criteria:
- A new test removes the fixture root's `.git` folder and shows `(out.ok, out.reason, out.exit_code) == (True, "scope_unknown", 0)` with `out.payload["report_path"]` an existing file and `latest.json` written under the root's `.dev/sweeps`.
- A new test with a `.git` pointer file of an unexpected shape also gives `scope_unknown`, and one with incomplete coverage on an unknown scope gives `scope_unknown`, not `coverage_incomplete`.
- `test_a_clean_scan_gives_no_reason`, the two coverage tests and `test_a_latest_file_that_is_not_written_gives_latest_not_written` in `tests/sweep/test_module_stages.py` and the tests in `tests/sweep/test_quiet_publication.py` pass unchanged, so a known project still reports success.
- The worker mapping in `src/superclaude/cli/engine/worker.py` (an `ok` result with a reason becomes `degraded`, lines 133-167) needs no edit; a new test in `tests/sweep/test_module_stages.py` or `tests/engine/test_worker.py` confirms the token `scope_unknown` passes its bounded-token check.

## Phase 2: Discover the projects of a workspace

## Task 2: Add `discover.py` with the folder scan, the readiness test and the exclude file

Depends on: Task 1

Create `src/superclaude/cli/engine/discover.py` and `tests/engine/test_discover.py`. The module defines `NoWorkspace` (raised when the workspace path is missing, is a symlink or is not a folder, matching `aidev-startup:109`, which creates a real folder), `ExcludeUnreadable`, `is_ready(path)`, `folder_checkouts(workspace)`, `load_excludes(file)` and `discover(workspace, *, exclude_file=None)` returning a sorted list of resolved paths. The `SOURCES` tuple starts as `(folder_checkouts,)`; Task 3 adds the Orca source.

Rules, from the source section "Discovery rule" and failure mode 2:
- A folder-scan candidate is a direct child of the workspace whose name does not start with `.` and whose `.git` is a real folder by `lstat` (not a symlink). A `.git` file (a linked worktree) is never a candidate; the sweep reaches linked worktrees through the main checkout.
- A candidate of any source is ready only when `.git/HEAD` resolves: it holds a 40-hex sha, or `ref: <name>` with a name under `refs/` that is either a file under `.git/` or a line `<sha> <name>` in `.git/packed-refs`. A half-finished clone (no HEAD, an unborn branch, a ref that does not exist yet) is not ready. Read HEAD with a small size bound.
- The exclude file defaults to `~/.aidev/engine-exclude` (the home folder is taken from `Path.home()` at call time). One absolute path per line, blank and non-absolute lines ignored, matched by resolved path against the merged candidate list. An absent file means no exclusions; any other read error raises `ExcludeUnreadable` so an excluded project is never scanned by accident.
- Duplicates collapse by resolved path, and a path is returned resolved (`~/workspaces/<name>`, the same state key as a manual `--root` run).

Acceptance criteria:
- `tests/engine/test_discover.py` covers a ready clone with a sha HEAD, a loose-ref HEAD and a packed-refs HEAD; an incomplete clone (missing HEAD, empty HEAD, unborn branch, ref missing from disk and from `packed-refs`); hidden children; a `.git` symlink; a linked worktree with a `.git` file; a plain file child; a symlinked child that resolves to another listed child (returned once); and an unrelated folder without `.git`.
- The exclude cases of the source test A7 pass: with the file naming one ready checkout it is not returned; with the file absent every ready checkout is returned; an unreadable file raises `ExcludeUnreadable`.
- A missing workspace, a symlinked workspace and a file path each raise `NoWorkspace`.
- `discover.py` imports nothing from `superclaude.cli.sweep` or `superclaude.cli.asks`, and `tests/engine/test_import_boundaries.py` passes with the new file.
- The tests create no folder under the engine state folder (discovery writes nothing).

## Task 3: Add the optional Orca source to `discover.py`

Depends on: Task 2

In `src/superclaude/cli/engine/discover.py` add `orca_repos` and make `SOURCES = (orca_repos, folder_checkouts)`, the same one-function-per-source registry shape as `MODULES` in `src/superclaude/cli/engine/registry.py`. `discover` gains `runner=orca_runner` (from `src/superclaude/cli/engine/orca.py`) and `on_orca=None`, a callback that receives one of `"ok"`, `"missing"` or `"failed"` per call so the controller of Task 4 can log a change.

Rules, from the source section "Orca (optional second source)":
- `orca_repos` calls `runner(["repo", "list", "--json"])` (the argv is one module constant) and keeps rows whose `kind` is `git` and whose folder path is an absolute string. A reply counts only as `ok` when the exit code is 0, the text is JSON, `ok` is true and `result.repos` is a list; any other shape is `failed`.
- `FileNotFoundError` from the runner (no Orca binary) is `missing` and silent. A timeout, any other `OSError` or `SubprocessError`, a non-zero exit, bad JSON or a wrong shape is `failed`. In both cases the folder scan alone is returned.
- The readiness test and the exclude list apply to every candidate after the sources are merged; Orca may add a project outside the workspace (and a nested clone), and a path found by both sources appears once.

Acceptance criteria:
- Tests in `tests/engine/test_discover.py` with a fake runner show: an Orca repo outside the workspace is added; a path found by both sources appears once; rows of another `kind` are dropped; an Orca-listed path that is not ready is dropped; an Orca-only path named in the exclude file is dropped (source test A8 and the exclude half of A7).
- The runner is called with exactly `["repo", "list", "--json"]` and once per `discover` call; the tests cover a runner that raises `FileNotFoundError` (state `missing`), raises `subprocess.TimeoutExpired`, returns exit 1, returns non-JSON and returns JSON of another shape (state `failed`), and each still returns the folder-scan results.
- `on_orca` is called once per `discover` with the state, and the real `orca_runner` is never reached in a test.
- `tests/engine/test_callsite_inventory.py`, `tests/engine/test_callsite_static.py` and `tests/engine/test_import_boundaries.py` pass unchanged (the inventory scans only `engine/orca.py` among engine files).

## Phase 3: Scan the discovered projects inside one tick

## Task 4: Add the sequential workspace controller in `workspace.py`

Depends on: Task 2, Task 3

Create `src/superclaude/cli/engine/workspace.py` and `tests/engine/test_workspace.py`. `run_workspace(workspace, *, only, specs, refs, state_home=None, now=utc_now, clock=time.monotonic, runner=run_tick, find=discover, log=...)` returns a result object that Task 5 prints. It calls the existing `run_tick` in `src/superclaude/cli/engine/worker.py` once per root and changes neither `run_tick` nor `src/superclaude/cli/engine/schedule.py`: each root keeps its own `tick.lock`, state folder `engine/<sha256(resolved root)>/` and reports in `<root>/.dev/sweeps`, and there is no outer lock.

Rules, from the source sections "Zero projects", "Sharing the 240 s budget" and "State and report scoping":
- Take the start time before discovery. The invocation's usable time is `TICK_BUDGET_S - TICK_OVERHEAD_S` (210 s, from `src/superclaude/cli/engine/registry.py:19-20`); a slow Orca call spends part of it.
- `NoWorkspace` gives status `no_workspace`; `ExcludeUnreadable` gives `exclude_unreadable` with the failed flag set (M2: nothing is scanned); an empty candidate list gives `no_project`. All three return before any `run_tick`, `tick_lock`, state folder, lock or report exists.
- Order candidates by the `last_complete_scan_at` of their `sweep` module record (read with `read_module_state(module_state_path(root_key(root), "sweep", state_home))`, which creates nothing), ascending; an absent record and a record whose `last_complete_scan_at` is `None` (only a `success` sets it) both go first, so `None` is never compared with text (M10); ties by path.
- For each project in that order, `term_after_s = min(100, remaining - 35)` (the sweep timeout, and 30 s overhead plus the 5 s kill grace). Start no project when that value is under 20 and report it and every later project as `deferred`. Pass `term_after_s` to `run_tick`; leave `kill_grace_s` at its default.
- A `skipped_overlap` result is reported and the next project starts at once. An exception from one project's `run_tick` (including `UntrustedCwd`) is recorded for that project as `controller_failed` with the exception class name only, the loop continues, and the result carries a failed flag for Task 5's exit code.
- Quiet log (source "Zero projects"): write one stderr line through `log` only when the sorted set of discovered roots differs from the remembered one, when the Orca state from `on_orca` changes between `ok` and `failed`, when a project's `run_tick` returns `ran` (M4: the controller learns that a scan started only then, because `plan_tick` decides inside `run_tick`), and at most once an hour while the set is non-empty. Remember the set, the Orca state and the last-logged time in one small file `engine/workspace-<sha256(resolved workspace)>.json` under `state_base`, written with the existing atomic writer under `private_umask` and only when it changes and the set is non-empty or the file already exists, so a workspace that has always been empty creates no file.

Acceptance criteria:
- With zero projects and with a missing or symlinked workspace, a test shows `run_tick` is never called, the state home tree is unchanged byte for byte and stderr stays empty (source test A1).
- Ordering test: with records for two projects, none for a third and a record with `last_complete_scan_at` `None` for a fourth (M10), the third and fourth (by path) are scanned first, then the older of the two.
- Budget test with an injected clock and a fake runner (source test A4): the first project consumes 100 s, the second is still started with `term_after_s == 75`, and after the second has used its time the third is `deferred` and `run_tick` is not called for it; a start with under 20 s of cap never happens.
- Overlap test: with the real `tick_lock` held on one project's key, the controller reports `skipped_overlap` for it and still scans the next project; the key of a project reached through a symlinked child equals `root_key` of its resolved folder.
- Exclude test (A7, M3): with an exclude file naming one of two ready clones, a real `run_workspace` run calls `run_tick` only for the other.
- A project whose `run_tick` raises `UntrustedCwd` is reported `controller_failed` and the others still run; a real run through `fake_modules` in `tests/engine` leaves distinct state folders and distinct `.dev/sweeps` report folders per project and nothing keyed by the workspace except the `workspace-<hash>.json` file.
- Quiet-log tests: an unchanged set and Orca state write no line and no file change; adding a clone, a project result `ran` (M4), an Orca `failed` after `ok`, and the one-hour mark each write exactly one line.
- `workspace.py` imports nothing from `superclaude.cli.sweep` or `superclaude.cli.asks`; `tests/engine/test_import_boundaries.py` passes.

## Task 5: Add `--workspace` to `engine tick` and run the clone acceptance check

Depends on: Task 4

Edit `tick_command` in `src/superclaude/cli/engine/cli.py` (the `--root` option is at lines 39-44 and is `required=True`, the call is at line 57). Make `--root` optional, add `--workspace DIR` (a plain `click.Path()`; a missing path is not a usage error), and require exactly one of them with `click.UsageError` (exit 2) when both or neither are given. The `--module` check stays shared. `--root` keeps its output and exit codes byte for byte. For `--workspace` call `run_workspace` of Task 4 and print one JSON object with `schema_version`, `status` (`no_workspace`, `exclude_unreadable`, `no_project`, `ran` or `nothing_due`), `workspace`, `candidates`, and, when projects exist, `projects` (each with `root`, `status`, `modules`) and `deferred`; the zero-project forms carry at least the keys of the source text `{"status":"no_project","workspace":"<path>","candidates":0}`. Exit 0 in every case except a project `controller_failed` or the status `exclude_unreadable` (M2), which print the same stderr line the `--root` path prints for a controller failure (the text `engine tick`, then the exception class name, `ExcludeUnreadable` for the latter) after the JSON and exit 1. Refresh the module docstring of `cli.py`, which still says the checkout comes only from `--root`.

Acceptance criteria:
- Start state: none, reads no runtime id at start: src/superclaude/cli/engine/cli.py:46
- New tests in `tests/engine/test_cli.py` (using its `where` and `fake` fixtures) show: both flags and neither flag exit 2 with a message naming both; `--workspace` on an empty folder exits 0 with `no_project`, empty stderr and an unchanged engine state folder (A1); a missing path and a symlinked path print `no_workspace` and exit 0; an unreadable exclude file prints `exclude_unreadable`, starts no scan and exits 1 (M2); two ready clones under the workspace both run through the real worker and the JSON lists both, each under its own state key; `--module` with an unregistered name still exits 2; `tick --help` lists `--workspace` (the check the Coder template makes at boot). Every `--workspace` test sets `ORCA_CLI_COMMAND` to a missing file and `HOME` to a folder under `tmp_path` (M9: the `where` fixture sets neither), so the Orca source reports `missing`, no real Orca is called and the real `~/.aidev/engine-exclude` is never read.
- A5 at command level (M1): in the disposable environment of the clone check, `superclaude engine tick --module sweep --root <a folder with no .git>` prints a `sweep` row with status `degraded` and `reason_code` `scope_unknown`, exits 0, and the output is saved to `./artifacts/t5-a5-empty-root.log`.
- All existing `--root` tests in `tests/engine/test_cli.py`, and `tests/engine/test_runbook.py`, pass unchanged; the runbook test now sees `--workspace` among the options of `tick_command`.
- Clone check (source test A2, evidence owned by this task): in a disposable workspace under a temporary `HOME` and `XDG_STATE_HOME` (M14: with a valid version-1 Run ledger file made or copied outside the disposable environment (N1: with real Orca by `superclaude sweep ledger --ledger <file>`, or by hand, because that command calls Orca) and passed in `SUPERCLAUDE_RUN_LEDGER`, because without a ledger or an Orca identity the real sweep raises `BindingError` before any report; and `ORCA_CLI_COMMAND` pointing at a missing file, the only setting that guarantees no real Orca call, because unset falls back to `orca-ide` or `orca` on `PATH` (M11: with `--module sweep`, `asks` and `coord_watch` do not run)), `git clone` a repository of at least 1000 commits, run `superclaude engine tick --module sweep --workspace <that folder>` once, and save the command, the elapsed seconds, the printed JSON and the report's project-scope lines to `./artifacts/t5-a2-clone.log`. The log shows elapsed time of 160 s or less, the scope root is the clone, and "Project folders" does not read "only". A degraded status caused by missing Orca coverage is acceptable; `scope_unknown` is not, and neither is a `failed` status from `BindingError` (M14).
- A3 holds in `tests/engine/test_workspace.py` or `tests/engine/test_cli.py`: while a candidate's `.git/HEAD` is not yet resolvable, no state folder or lock exists for it, and it is scanned on the first tick after HEAD resolves.

## Phase 4: Document the rollout for the Coder template

## Task 6: Add the workspace section and Coder handoff to the runbook

Depends on: Task 5

Edit `docs/developer-guide/sweep-engine-runbook.md` (the cron blocks `cron-stage-one` and `cron-stage-two` are at lines 76-90) and `tests/engine/test_runbook.py`. Add a section "Workspace cron line" after the stage-two block with one new fenced block `cron-workspace` holding the cron line `engine tick --module sweep --workspace <absolute path of the workspace folder>` in the shape of the stage-one line (M13: `--module sweep` stays; lifting it is the owner's `go wake`, which this plan does not give), and the handoff text for the separate Coder pull request:
- The template writes the `--module sweep --workspace ${HOME}/workspaces` line (M13: the stage-one limit is kept), guarded by `[ -d ${HOME}/workspaces ]`, only when `superclaude engine tick --help` lists `--workspace`; otherwise it writes today's `--root ${HOME}/.aidev/engine-root` line unchanged and keeps the `mkdir -p` of the engine-root folder for that line. It drops that `mkdir` only when it writes the new line. Its own test uses a stub `superclaude` with and without `--workspace` in its help (source test A9).
- Rollout order: this repository ships and is installed first; the template follows. Rollback: revert the template change; the old `--root` line still works and the old engine-root state and reports stay where they are.
- The exclude file `~/.aidev/engine-exclude` (one absolute path per line) and the three non-project folders found today: `/home/coder/workspaces/orchestrator-sandbox`, `/home/coder/workspaces/rehearsal-release-testing-20261216` and `/home/coder/workspaces/run-evidence`.
- Open items for the owner: the `.dev/sweeps/` write into foreign repositories and parallel scans, both not built, and the unmeasured scan time with 25 or more worktrees.

Acceptance criteria:
- Start state: none, launch path unchanged: docs/developer-guide/sweep-engine-runbook.md:89
- `tests/engine/test_runbook.py` gains a test that the `cron-workspace` block uses only options `engine tick` has (it is read with the existing `fenced_block` and `unknown_options` helpers) and that the section text names the `--help` capability check, the old-line fallback with its `mkdir`, the rollout order and the rollback; the existing runbook tests still pass.
- The runbook section contains no instruction to edit any file outside this repository and states that the Coder change is a separate pull request.
