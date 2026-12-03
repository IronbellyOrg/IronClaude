---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planTheImplement-20261203-060040
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Implement the project scope of `superclaude sweep run` (issue 1103)

Source: ./source.md
Goal: `superclaude sweep run` (the command behind `/sc:sweep`) reads only the project of `--root`: its main checkout and the Orca worktrees of that project. It reads no other project's worktrees, transcripts, contracts, Runs, workers or tab-map entries, and its report holds none of their paths, rows or text. WC-19 and every doc that called the collection host-wide say so, and two-project tests prove it.

## Constraints

- The sweep stays read-only: no new subprocess, no entry added to `ALLOWED_ORCA` or `ALLOWED_GIT` in `src/superclaude/cli/sweep/probes.py`, no new flag on `superclaude sweep run`, no new key anywhere in the JSON v1 output (the golden tests in `tests/sweep/test_cli_contract.py` pin the exact key sets, for example the 12 top-level keys and `scope` = `{runs, root, worktrees}`).
- `probes.collect(ctx, runs, root, budget)` keeps its signature. `ledger.py`, `classify.py` and the `worktree ps` / `worker-list` call order in `collect` are not changed.
- Edit source files under `src/superclaude/`, `tests/` and `docs/` only. Run `make sync-dev` for the `.claude/` copies and never stage anything under `.claude/`. Do not commit anything under `.dev/issues/`.
- Python commands use UV (`uv run pytest`, `uv run python -c`); never bare `python` or `pip`.
- Project identity rule used everywhere: a path belongs to the project when its resolved path is inside the project's main checkout M, its Orca worktree folder W (`W = M.parent / "worktrees" / M.name`) or is the `--root` itself (the root may be a linked worktree that lies outside both, for example one made with `git worktree add ../x`); a repo id never admits a path alone; anything that cannot be tied to the project is foreign and is not read.
- Trust rule for Runs: a Run named with `--run` is always printed (the person asked for it) and is read for its `worker-list` only unless it is tied; a Run from the ledger is kept only when at least one of its worker rows has a path inside the scope (it is tied); the bound Run (the one `bind_run` found) is trusted even when untied. Ready Tasks that have no worker are published for the bound Run only.
- The design that this plan implements is the local file `.dev/issues/1103/design/design-spec.md` (not committed); every task below repeats the rules it needs.

## Phase 1: Project scope module

## Task 1: Create `src/superclaude/cli/sweep/scope.py`

Create the new file `src/superclaude/cli/sweep/scope.py`. It imports only the standard library (`dataclasses`, `os`, `pathlib`), so `models.py` can import it without a cycle.

Define `GIT_POINTER_LIMIT = 4096` (bytes read from a `.git` pointer file).

Define a frozen dataclass `ProjectScope` with the fields `root: Path` (the resolved `--root`), `main: Path | None` (M, the project's main checkout), `worktree_folder: Path | None` (W) and `reason: str | None = None` (why identity is unknown). Add a property `known` (true when `main` is not None) and a property `folders`: when known, the tuple `(root, main, worktree_folder)` without duplicates, all resolved; when unknown, `(root,)`. The root is always the first folder, so a root outside M and W is still inside its own scope. Add a method `contains(path: str | Path) -> bool` that resolves the path without requiring it to exist (a removed worktree's path must still count) and returns true when it is `is_relative_to` one of `folders`; an `OSError`, `RuntimeError` or `ValueError` while resolving returns false. Never use a string prefix test, so `worktrees/Alpha-x` is not inside `worktrees/Alpha`.

Define `project_scope(root: Path) -> ProjectScope`. Resolve `root`. If `root/.git` is a folder, M is `root`. If it is a file, read it with `(root / ".git").open("rb")` and at most `GIT_POINTER_LIMIT + 1` bytes; a longer file or an `OSError` (including `PermissionError`) gives unknown identity. The first line must start with `gitdir:`; the rest, stripped, is a path, resolved against `root` when relative. Accept only the shape `<X>/.git/worktrees/<name>` (`target.parent.name == "worktrees"` and `target.parent.parent.name == ".git"`) and only when `<X>/.git` is a folder; then M is `<X>`. Any other case gives unknown identity. W is `M.parent / "worktrees" / M.name`. When identity is unknown, `main` and `worktree_folder` are None and `reason` is exactly one of: `.git not readable`, `.git pointer too large`, `.git pointer has an unexpected shape`, `main checkout .git not found`.

Define `path_of_ident(ident: str | None) -> str | None`: the text after the first `::` of an identifier shaped `<id>::<absolute path>`, only when it starts with `/` and holds no NUL byte; otherwise None. This is the rule that `_worker_worktree_path` in `src/superclaude/cli/sweep/probes.py` (line 539) already applies to `worker.worktreeId`.

Define `ledger_entry_in_scope(entry: dict, scope: ProjectScope) -> bool`: true when `entry["live_worktree_ids"]` is missing, not a list, empty or yields no usable path (the Run is then judged later by the tie rule of Task 7); otherwise true only when at least one id's path (through `path_of_ident`) is contained in the scope. The ids are written by `ledger.decide` (`src/superclaude/cli/sweep/ledger.py`, line 140) as worker `resource.worktreeId` values.

Acceptance criteria:
- `src/superclaude/cli/sweep/scope.py` exists, imports no other `superclaude` module, and `uv run python -c "import superclaude.cli.sweep.scope"` exits 0.
- `project_scope` on a root with a `.git` folder returns a known scope whose `main` is the root and whose `worktree_folder` is `root.parent / "worktrees" / root.name`; on a root whose `.git` file points at `<X>/.git/worktrees/<name>` (absolute or relative target) it returns `main == <X>` and `folders` holds the root, `<X>` and W; every other shape returns an unknown scope with `folders == (root,)` and one of the four exact `reason` strings.
- `contains` is true for the root even when the root lies outside M and W, false for a prefix sibling folder, for a symlink that resolves outside the folders and for a `..` path that escapes, and true for a path inside W that does not exist.
- `path_of_ident("<id>::/abs/path")` returns `/abs/path`; it returns None for no `::`, a relative path, a NUL byte and None.

## Task 2: Add unit tests `tests/sweep/test_scope.py`

Depends on: Task 1

Create `tests/sweep/test_scope.py` with pytest tests of `src/superclaude/cli/sweep/scope.py`, using `tmp_path` folders only (no Orca, no git subprocess). Cover these groups, one or more tests each:
- A `.git` folder: known scope, `main` is the root, `worktree_folder` is `root.parent / "worktrees" / root.name`.
- A pointer file with an absolute `gitdir:` target and one with a relative target: `main` comes from `<X>/.git/worktrees/<name>`.
- A root that lies outside M and W (the pointer file belongs to a checkout made like `git worktree add ../x`, so the root is a sibling of M): `folders` includes the root and `contains(root)` is true, and `contains` of a path inside the root is true.
- Unknown identity, one test per `reason`: no `.git` at all (`.git not readable`); an unreadable `.git` pointer simulated by `monkeypatch.setattr(Path, "open", ...)` raising `PermissionError` for that file (never by file permission bits, which a root user and some containers ignore) (`.git not readable`); a pointer file over 4096 bytes (`.git pointer too large`); a pointer whose target is submodule-shaped such as `<X>/.git/modules/x`, or `gitdir: /nonexistent` (`.git pointer has an unexpected shape`); a valid pointer shape whose `<X>/.git` is not a folder (`main checkout .git not found`). Each asserts `folders == (root,)`.
- `contains`: inside M, inside W, the prefix sibling `worktrees/<name>-x`, a symlink inside W that points outside, a `..` path that escapes, and a path inside W that does not exist (true).
- `path_of_ident`: `<id>::/abs`, no `::`, a relative path after `::`, a NUL byte, None.
- `ledger_entry_in_scope`: missing, empty and unparseable `live_worktree_ids` give true; ids inside the scope give true; ids all outside give false; a mix gives true.

Acceptance criteria:
- `uv run pytest tests/sweep/test_scope.py -q` passes.
- Removing the `is_relative_to` containment from `ProjectScope.contains` (replacing it with a string prefix test) makes the prefix-sibling test fail, and removing the root from `folders` makes the outside-root test fail.

## Phase 2: Model fields and fixtures

## Task 3: Add `scope`, `bound_runs` and `trusted_runs` to the sweep models

Depends on: Task 1

In `src/superclaude/cli/sweep/models.py`, class `SweepContext` (lines 110 to 118): import `ProjectScope` from `.scope` and add two fields after `run_source`: `scope: ProjectScope | None = None` and `bound_runs: tuple[str, ...] = ()`. In the same file add one optional field `trusted_runs: tuple[str, ...] | None = None` at the end of `SweepInput` (the Runs that `collect` kept, see Task 7; None means "not reported"). All three have defaults, so every existing constructor call stays valid. Do not touch `SweepResult` or any other class, and do not add the new fields to any JSON builder.

Acceptance criteria:
- The constructors at `src/superclaude/cli/sweep/commands.py` line 281, `tests/sweep/test_classify.py` line 134, `tests/sweep/test_probes_allowlist.py` line 290, `tests/sweep/test_readonly.py` line 122 and `tests/sweep/test_report.py` line 134 are unchanged and valid.
- `uv run pytest tests/sweep/test_report.py tests/sweep/test_classify.py -q` passes without any edit to those two files, and the golden JSON tests in `tests/sweep/test_cli_contract.py` pass unchanged.

## Task 4: Migrate the sweep test fixtures onto project-owned paths and bound Runs

Depends on: Task 1, Task 3

This task changes test fixtures only, before any collection code changes, so each later task can run the existing tests. Every edit here must pass with the old collection code and with the new one.

In `tests/sweep/conftest.py` change `SweepRoot.worktree(name)` (lines 224 to 229) to create `self.base / "worktrees" / self.root.name / name` (W of the fixture root `tmp_path/root`, whose `.git` is a folder, so M is the root); keep its `.git` pointer file. Then migrate the tests so that every worker row the sweep should read carries `resource.worktreeId` as `<repoId>::<absolute path inside W or the root>`, every path listed by `worktree ps` that a test wants read lies inside W, and every test that needs ready Tasks or a worker read uses a bound Run (answer `orchestration run-current` with the Run and pass no `--run`; read how the bound-Run tests in `tests/sweep/test_cli_contract.py` already do it and reuse that helper):
- `tests/sweep/test_probes_allowlist.py`: `_ctx` (lines 288 to 292) sets `bound_runs=tuple(runs)`, because `_ctx` defaults to `(RUN,)` while `_collect` (line 295) defaults to `(RUN1,)` and a literal `(RUN,)` would bind the wrong Run (for example in the test near line 1383). `_rows` (lines 307 to 311) takes the worker path as a new argument with a default of W of the fixture root, so existing call sites need no edit. The worker rows built by hand (near lines 1572 and 2922 to 2926) get a `worktreeId` through the same helper. The 60-worker test (lines 1224 to 1236) keeps its assertion of 60 shows and 60 observations, fed by 60 rows that carry paths inside W. This file has 49 `collect(` calls; fix them by changing the shared helpers, not each call.
- `tests/sweep/test_probes_allowlist.py` (N2): `_stock_captured` (lines 364 to 379) serves `tests/sweep/fixtures/captured-worker-list.json`, whose `resource.worktreeId` paths are under `/home/user/...`; rewrite those ids onto W of the fixture root in the loaded JSON only (as `_captured_world` does), so `test_full_sweep_records_only_template_argv` (lines 650 to 662, asserts `len(orca_argv) == 1+2+5+1`) and `test_a_middle_worker_show_failure_leaves_the_sweep_going` (lines 1043 to 1066, five shows and five rows) keep passing.
- `tests/sweep/test_readonly.py`: `_collect` (line 122) sets `bound_runs=(RUN,)`. The CLI test around lines 358 to 361 and 454 stops passing `--run RUN`, answers `run-current` with RUN, and its canned worker (in `_canned_orca`, line 112, which today answers `{"workers": []}`) has a `worktreeId` path inside W. The exact-set assertion at line 454 stays an exact-set check and its new set is the old four reads (`WORKER_LIST`, `TASKS_READY`, `TASKS_ALL`, `WORKTREE_PS`) plus the `run-current` read plus the `worker-show` call of that one worker. The path at lines 456 to 459 (`base/worktrees/wt-a`) becomes the new fixture path from `SweepRoot.worktree`.
- `tests/sweep/test_cli_contract.py`: `_captured_world` rewrites the captured worker ids (`<id>::/home/user/workspaces/worktrees/IronClaude/issue-504` and its siblings in `tests/sweep/fixtures/captured-worker-list.json`) onto W of the fixture root, in the loaded JSON only (the fixture file is not edited); the FR-005 test (lines 853 to 862, 4 rows of which 3 are `orca:`) and the `scope.worktrees == 2` assertion (line 860) keep their meaning; the tests at lines 886 to 909 (ready Task row, totals `(2, 1, 3)`) and 1091 to 1121 (worker with no path plus a ready Task) move to a bound Run with a worker path inside W and keep their counts; `test_window_reaches_the_classification` (lines 543 to 557, `--run RUN` with `_world`, no worker) also moves to a bound Run (answer `run-current`, no `--run`, no worker added), because under Task 7 its new unscanned row would add "Run not confirmed" and keep an older transcript visible (N1); `_single_worker_world` (lines 1124 to 1180) gives its workers a `worktreeId` inside W. The golden JSON tests (lines 998 to 1041) are not touched. Do not add workers to the shared `_world` (line 166): `test_zero_counts_are_present_for_every_class` (line 1081, `rows == []`) uses it.
- `tests/sweep/test_ledger_input.py` (lines 97 and 152): it imports `_world` from `test_cli_contract.py` (line 28); give this file its own `_world` variant that holds one worker row with a path inside W, so `scope.runs == [RUN, RUN2]` still holds under the tie rule of Task 7 for ledger entries that have no ids.
- Run `uv run pytest tests/sweep/ -q` after the edits. Any failing file not named above is fixed in its fixture, never by weakening an assertion. The tests whose expectations change only under the new collection rules are left alone here and owned by Task 11.

Acceptance criteria:
- `uv run pytest tests/sweep/ -q` passes with the unchanged collection code (this task edits `tests/sweep/` only).
- `git diff --stat tests/sweep/` shows only fixture and helper edits: no assertion about the number of shows, rows or calls is loosened (the one new call-set assertion in `test_readonly.py` is an exact set), and the `GOLDEN_V1` block and the 12-key assertion in `tests/sweep/test_cli_contract.py` are untouched.

## Phase 3: Collection gates

## Task 5: Admit `worktree ps` rows by project scope in `probes.py`

Depends on: Task 4

In `src/superclaude/cli/sweep/probes.py`:
- Change `_worker_worktree_path` (line 539) so its body is `return path_of_ident(_text(_get(show, "worker", "worktreeId")))`; behavior stays identical (its only caller is `parse_worker_show`, line 556, covered by tests such as `tests/sweep/test_probes_allowlist.py` lines 2624 and 2653).
- Add `_list_row_path(row)`: `path_of_ident` of `resource.worktreeId` of a `worker-list` row, else of `projection.workspace.id` (both are shaped `<repoId>::<absolute path>` in `tests/sweep/fixtures/captured-worker-list.json`).
- Change `_worktree_paths` (line 1551) to `_worktree_paths(root, result, scope)` returning `(paths, rows)`, where `rows` is a tuple of `SourceCoverage` rows. The root stays first. The reference row is the row whose resolved `path` equals `scope.root`, else the row whose path equals `scope.main`; its `repoId` and `repo` (non-empty strings) are the reference ids; a reference row with neither id counts as no reference row. For each listed row, resolve its `path`: a path not contained in the scope is dropped without any trace (not read, not counted, not named, even when its repo id equals the reference id). A contained path is admitted when there is no reference row, or when the row's `repoId` equals the reference `repoId` OR its `repo` equals the reference `repo`; a contained path that fails that check is not read and is counted. Add rows: `SourceCoverage("project worktrees", f"{n} not read", None, "repo id and repo name differ from the root's")` when n is at least 1; `SourceCoverage("project scope", "repo check not run", None, "root has no listing row")` when at least one row other than the root was admitted and there was no reference row.
- In `collect` (line 1565): `scope = ctx.scope if ctx.scope is not None else project_scope(root)` (import both from `.scope`); call the new `_worktree_paths(root.resolve(), ps_result, scope)`; extend `sources` with its rows; add `SourceCoverage("project scope", "root only", None, f"identity unknown: {scope.reason}")` when `scope.known` is false and `SourceCoverage("project scope", "listing truncated", None, "own worktrees may be missing")` when `worktree ps` answered `truncated: true`. When `worktree ps` fails (Orca unavailable), only the root is read and the existing failure row stays. Keep the order of the calls in `collect` as it is.

Acceptance criteria:
- With a root that has a `.git` folder and a listing of the root (`repoId` R, `repo` equal to the root's folder name), two rows under `<root.parent>/worktrees/<root.name>/` that carry the same `repoId` R and `repo`, and one row elsewhere, `collect` runs `git status` for the root and the two inside rows only (`patch_git.calls` and `patch_git.precheck_calls` in `tests/sweep/conftest.py` hold no other `cwd`).
- A row inside the folders whose `repoId` differs but whose `repo` equals the reference `repo` is admitted; a row inside the folders with neither is not read and `project worktrees` says `1 not read`; a row outside the folders is never admitted even when its `repoId` equals the reference.
- A root that lies outside M and W is read and is not removed (its path is inside `scope.folders`).
- `uv run pytest tests/sweep/test_probes_allowlist.py -q -k "worktree_id or worker_worktree"` passes (behavior of `_worker_worktree_path` is identical).

## Task 6: Filter the tab map by launch folder in `probes.py`

Depends on: Task 5

In `src/superclaude/cli/sweep/probes.py`, change `_tab_map` (line 957) to `_tab_map(state_dir, scope=None)`. With a scope, keep an entry only when `scope.contains(entry.launch_dir)` (`TabMapEntry.launch_dir`, `src/superclaude/cli/sweep/models.py` line 185); foreign tab files are still opened because the file name names no project, and that is the one declared exception to "no foreign read". `read_tab_map` (line 985) keeps calling `_tab_map(state_dir)` without a scope, so its public behavior is unchanged (its only caller is `tests/sweep/test_probes_allowlist.py` lines 2754 to 2761). In `collect`, call `_tab_map(state_dir, scope)`; the `ccsession orca-tabs` coverage row (lines 1616 to 1623) then counts the kept entries.

Acceptance criteria:
- A tab-map entry whose `launch_dir` is outside the scope is absent from `SweepInput.tab_map` and from the `ccsession orca-tabs` count; an entry whose `launch_dir` is inside the scope, or is the root itself even when the root lies outside M and W, is kept.
- `uv run pytest tests/sweep/test_probes_allowlist.py -q -k tab_map` passes unchanged.

## Task 7: Gate the Run family by worker path in `probes.py`

Depends on: Task 5

In `src/superclaude/cli/sweep/probes.py`, change `_orca_reads` (line 1314) to take keyword arguments `scope`, `bound` (a frozenset of Run ids) and `from_ledger` (bool), and `_run_rows` (line 1398) to take `hidden_task_ids`. In `collect`, pass `scope`, `frozenset(ctx.bound_runs)` and `ctx.run_source is not None`. Before editing, read how the failure path of `_orca_reads` writes the `orca task-list {run}` and `orca task-list --ready {run}` source rows (status `unscanned`, reason `orca unavailable`) and how `_origin_unknown` (`src/superclaude/cli/sweep/classify.py`, defined at line 697, its loop at line 713 and the "Run not confirmed" test at lines 718 to 728) reads them: the rows written below use exactly those names and fields.

For each Run, after its `worker-list` (all pages): `path(row)` is `_list_row_path(row)`; `admitted` are the rows whose path is contained in the scope; `pathless` are the rows with no path; the Run is tied when `admitted` is not empty and trusted when it is in `bound` or tied or was named with `--run` (`from_ledger` false).

Buffering (this closes the leak of a foreign Run id through the source rows): the source rows of one Run (`orca worker-list {run}`, `orca worker-list {run} rows`, task-list rows) and the `truncated` flag are collected in a per-Run buffer and committed only when the Run is trusted. The shared `available` flag is host state: it is committed whatever the trust of the Run. A ledger Run (`from_ledger` true) that is neither bound nor tied commits no source row and no `truncated` flag and makes no call after its `worker-list`; when its `worker-list` failed (unavailable), one generic row `SourceCoverage("orca worker-list (ledger Run)", "call failed", None, "orca unavailable")` with no Run id is committed instead.
- Untied, not bound, named with `--run`: make no `task-list` and no `worker-show` call and keep no worker; commit the `worker-list` rows; append `SourceCoverage(f"orca Run {run}", "not tied to this project", None, "not read")` and the two unscanned `task-list` rows (`orca task-list {run}`, `orca task-list --ready {run}`) with reason `not tied to this project`, so `_origin_unknown` still marks "Run not confirmed" without any change to `classify.py`. A named Run whose `worker-list` failed keeps the rows the failure path writes today (reason `orca unavailable`).
- Trusted and tied or bound: make both `task-list` calls as today; drop the pathless rows and the not-contained rows before any `worker-show`; pass only the admitted rows to `_show_jobs`, `_read_shows` and `_run_rows`; pass the `taskId` of every removed row as `hidden_task_ids` so `known` at line 1442 becomes `{r.get("taskId") for r in workers} | hidden_task_ids` and a removed worker's Task is not shown again as a ready Task. Task text enriches an admitted worker row only. Ready Tasks that have no worker are published for a Run in `bound` only; a tied Run that is not bound shows its admitted worker rows and nothing else, because a Run that holds one own worker can still hold another project's Tasks. When n such ready Tasks are not shown (n at least 1), append `SourceCoverage("orca ready Tasks", f"{n} not shown", None, "Run is not the bound Run")`.
- Record in `_OrcaState` (new fields) `admitted_dispatches` (the dispatch ids of the admitted worker rows, each mapped to its admitted list-row path) and `admitted_ready` (the Task ids of the workerless ready Tasks published for a bound Run, recorded where `_run_rows` builds those observations at lines 1443 to 1453, where `dispatch` holds the Task id).
- For a bound Run where some row has a path and none is admitted, append `SourceCoverage(f"orca Run {run}", "bound Run not tied to this checkout", None, "no worker worktree is inside the project folders")`.
- Sum the `pathless` rows of trusted Runs and, when the sum is at least 1, append `SourceCoverage("orca worker rows", f"{n} without a worktree path", None, "not read: unknown ownership is foreign")`.
- Set `SweepInput.trusted_runs` to the Runs named with `--run` plus the ledger Runs that were trusted, in their input order; `collect` still receives and returns through the same signature.
- `Budget.share_shows(runs, wanted)` (lines 190 to 217) needs no change: it reads `wanted.get(run, 0)`, so a skipped Run gets no shows.

Acceptance criteria:
- A bound Run holding one own worker and one foreign worker: `worker-show` is called for the own dispatch only, and the foreign worker, its Task and its dispatch id appear in no row and no source row.
- A tied Run that is not bound and holds a ready Task with no worker: that Task is not a row and the row `orca ready Tasks` says `1 not shown`; the same Task in the bound Run is a row.
- `--run <id>` of a Run with no worker inside the scope: exactly one `worker-list` call for that Run, no `task-list`, no `worker-show`, the row `orca Run <id>` / `not tied to this project`, and the two unscanned `task-list` rows, so the transcripts of that sweep carry "origin unknown: Run not confirmed" (the same note as `tests/sweep/test_cli_contract.py` line 366).
- A ledger Run with no admitted worker produces no source row naming it, no `truncated` flag from its read, and is absent from `SweepInput.trusted_runs`; when its `worker-list` failed the only trace is the generic `orca worker-list (ledger Run)` row; a worker row with no path is not read and is counted in `orca worker rows`.
- `uv run pytest tests/sweep/test_probes_allowlist.py tests/sweep/test_readonly.py -q` passes; the only tests allowed to fail here are the ones Task 11 lists as changed by the Run rules, and they are left for Task 11.

## Task 8: Add `_scope_guard` to `probes.py`

Depends on: Task 6, Task 7

In `src/superclaude/cli/sweep/probes.py` add `_scope_guard(...)` and call it in `collect` after the reads and before `SweepInput` is built. It reuses `ProjectScope.contains`, so the rule exists once, and removes anything that still lies outside the scope: a `WorktreeState` unless `scope.contains(w.path)` (the root is inside `scope.folders`, so it is never removed); a `TranscriptTail` unless `t.project_key` is in `{_project_key(p) for p in paths}` (`_project_key`, line 1162); a `ContractRecord` unless `_inside(c.path, p)` for some admitted path `p`; an `OrcaObservation` unless its dispatch id is in `admitted_dispatches` or in `admitted_ready` (it is judged by the dispatch id that admission used, not by a second path test, because `OrcaObservation.worktree_path` prefers `terminal.worktreePath` over the list row path, `probes.py` lines 585 to 588, and the two can differ in normal data); a `TabMapEntry` unless `scope.contains(e.launch_dir)`.

Foreign text from an admitted worker's show answer: for a kept observation whose `worktree_path` is not None and not contained in the scope, replace it with the admitted list-row path recorded for its dispatch in `admitted_dispatches` (never blank it, because a relative contract path needs a path to be placed against), using `dataclasses.replace` when the observation is frozen, and count the replacement as no removed item. Other fields copied from the show answer (`assigneeHandle`, `parent`, `nextAction`) are text, not paths, and are a documented limit.

It returns the cleaned tuples and the number removed. When the number is at least 1 append `SourceCoverage("scope guard", f"removed {n} items", None, "outside the project scope")`. The guard cannot undo a read; it only stops publication, and it never stops the report.

Acceptance criteria:
- In a normal run the source list has no `scope guard` row, including a run whose `worker-show` path differs from the list path, a run whose root lies outside M and W, and a bound Run with a workerless ready Task whose ready row is kept.
- A worker admitted by a list row inside the scope whose show answer names a terminal path outside the scope is published with the admitted list-row path, and the foreign path appears nowhere in the Markdown or JSON.
- With `probes._read_transcripts` patched to also return a `TranscriptTail` whose `project_key` is foreign, the result lacks that transcript and holds the row `scope guard` / `removed 1 items`.
- `uv run pytest tests/sweep/test_readonly.py -q` passes (reads stay read-only; `collect` is called through `_collect` at `tests/sweep/test_readonly.py` lines 120 to 123).

## Phase 4: CLI and report wiring

## Task 9: Derive the scope, filter the ledger and rebuild the context in `commands.py`

Depends on: Task 1, Task 3, Task 7

In `src/superclaude/cli/sweep/commands.py`, function `run` (line 245): after `checkout = _check_root(root)` (line 253) set `scope = project_scope(checkout)` (import from `.scope`). In the ledger fallback (line 279) keep an entry only when `ledger_entry_in_scope(entry, scope)`: `runs = tuple(entry["id"] for entry in data["runs"] if ledger_entry_in_scope(entry, scope))`. When `bind_run` succeeds (line 271) set `bound = (runs[0],)`, otherwise `bound = ()` (explicit `--run` ids and ledger Runs are never bound). Build the context as `SweepContext(now, span, now - span, checkout, runs, run_source, scope, bound)` (line 281). After `collect` returns and before classify and render (lines 282 to 287), when `run_source is not None` and `sweep_input.trusted_runs` is not None rebuild the frozen context with `dataclasses.replace(ctx, runs=sweep_input.trusted_runs)` and use it for classify and render, so the header line `Scope: Runs ...` and the JSON `scope.runs` hold only trusted Runs; an explicit `--run` Run stays printed. Do not change `ledger.py`, the flags, the exit codes or `_check_output`.

Acceptance criteria:
- With a ledger holding one Run whose `live_worktree_ids` are inside the scope, one whose ids are all outside, and one with empty ids that has no admitted worker, `runs` in the first context holds the first and the third; the second id never reaches an Orca argv, and after the rebuild neither the Markdown header, nor the JSON `scope.runs`, nor the `sources` list names the second or the third Run.
- A `--run <id>` Run that failed its `worker-list` still gives the origin-call-failed note (`_origin_unknown`, `src/superclaude/cli/sweep/classify.py` line 697, reads the committed source row of a named Run), and an unknown `--run` id still gives "origin unknown: Run not confirmed".
- `uv run pytest tests/sweep/test_ledger_input.py tests/sweep/test_cli_contract.py -q` passes after Task 11 has re-pinned the tests it names, and the golden JSON tests in `tests/sweep/test_cli_contract.py` (lines 998 to 1041) pass unchanged.

## Task 10: Print the project folders in the report header

Depends on: Task 3

In `src/superclaude/cli/sweep/report.py`, `_header` (line 189): after the optional `run_source` line (line 204) add one line, only when `ctx.scope is not None`: `Project folders: <M> . <W>` when `ctx.scope.known`, else `Project folders: <root> only (identity unknown: <reason>)`; build both through `sanitize`. Do not change `to_json` (line 635): the JSON stays exactly as pinned, and `scope.worktrees` is `len(result.worktrees)`, which counts the root and the admitted worktrees.

Acceptance criteria:
- A context built without a scope (`make_ctx` in `tests/sweep/test_report.py`) renders exactly as before; `uv run pytest tests/sweep/test_report.py -q` passes unchanged.
- A context with a known scope renders the line `Project folders: <M> . <W>`; with an unknown scope it renders `Project folders: <root> only (identity unknown: <reason>)`.
- A golden Markdown test that goes through the CLI and pins the header gets the new `Project folders:` line and no other change; the golden JSON tests pass unchanged.

## Task 11: Re-pin the existing tests that the Run rules change

Depends on: Task 7, Task 8, Task 9, Task 10

Task 4 moved the fixtures; this task owns the tests whose expected result changes only under the new Run rules. Run `uv run pytest tests/sweep/ -q`, then handle every failure by this list, and by nothing else:
- `tests/sweep/test_cli_contract.py` lines 313 to 320: a `--run` Run with no worker inside the scope no longer calls `task-list`; the assertion that `_task_list(RUN)` is called once becomes "called zero times", and the assertion that the two unscanned `task-list` rows exist stays. This is the one assertion allowed to change by count.
- `tests/sweep/test_cli_contract.py` lines 333 to 368 (unknown `--run` Runs): under Task 7 their task-list rows carry the synthetic reason `not tied to this project`, so the two reason assertions at line 359 (`orca call failed (exit 1)`) and line 363 (`None`) are allowed to change to that reason, the "Run not confirmed" note assertion (line 366) stays, and the test asserts that neither task-list call happens (N1). Lines 394 to 410 and 451 to 464 (`_assert_disk_only_continuation`), and `tests/sweep/test_probes_allowlist.py` lines 1017 to 1029 (an unavailable `worker-list` for RUN1; the `task-list` rows read `unscanned` / `orca unavailable` and `orca_available is False`): expected to pass unchanged because Task 7 writes the same unscanned rows and commits the `available` flag; if one fails, fix the code of Task 7, not the assertion.
- A failure not named here is a bug in the new code and is fixed in the new code. No assertion about shows, rows, notes or totals is loosened or deleted.

Acceptance criteria:
- `uv run pytest tests/sweep/ -q` passes.
- `git diff tests/sweep/test_cli_contract.py tests/sweep/test_probes_allowlist.py` against the state after Task 4 shows only the one count change of lines 313 to 320 (the duplicate-Run call count), the two reason assertions at lines 359 and 363 changed to `not tied to this project` (N1), plus the new assertion that the two task-list calls of the unknown-Run test do not happen (R1), and no change to the `GOLDEN_V1` block or the 12-key assertion.

## Phase 5: Two-project tests

## Task 12: Add the two-project tests `tests/sweep/test_project_scope.py`

Depends on: Task 11

Create `tests/sweep/test_project_scope.py`. Build a fixture of two projects under `tmp_path` with the existing helpers (`sweep_root`, `sweep_home`, `patch_git` with `calls` and `precheck_calls`, `patch_orca.respond`, and the `CliRunner` pattern of `tests/sweep/test_cli_contract.py`): project Alpha is `sweep_root.root` (M) with worktrees `a1` (a `.git` pointer file `gitdir: <M>/.git/worktrees/a1`) and `a2` under W; one own worktree row with a stale `repoId` and Alpha's `repo`; one row inside W with neither Alpha's `repoId` nor `repo`; a symlink `W/link` pointing at a Zed worktree; project Zed is `tmp_path/ws/Zed` (a `.git` folder) with worktree `tmp_path/ws/worktrees/Zed/z1`; a trap folder `tmp_path/worktrees/root-x`. Every Zed object holds a unique marker `ZED-MARKER-<n>`: a transcript under `home/.claude/projects/<key of z1>/`, a package under z1's `.dev/tasks`, a tab-map entry whose `launch_dir` is z1, Task specs, dispatch ids and a Run id. Worker rows carry `resource.worktreeId` as `<repoId>::<path>`.

Write these tests: `test_collect_reads_no_foreign_worktree` (every `cwd` in `patch_git.calls` and `patch_git.precheck_calls` is an admitted path; `scope.worktrees` equals the admitted count, and the root counts as one of them); `test_collect_reads_no_foreign_transcript_or_contract` (spies on `probes._transcript`, `probes._contract` and `os.scandir`, with the tab-map folder exempted by name, see no Zed path); `test_bound_run_never_shows_foreign_worker` (no `worker-show --dispatch <Zed dispatch>` argv, a Zed worker's ready Task is not a row); `test_bound_run_keeps_its_ready_task_through_the_guard` (a bound Run with a workerless ready Task keeps the ready row and has no `scope guard` row); `test_foreign_show_path_is_replaced_by_the_list_path` (list row inside W, `worker-show` answer with `terminal.worktreePath` under Zed: the Markdown and JSON hold the admitted path and no Zed path); `test_mixed_run_publishes_no_foreign_ready_task` (a tied Run that is not bound holds an own worker and a ready Task with no worker: only the own worker is a row and the row `orca ready Tasks` says `1 not shown`); `test_untied_run_reads_only_worker_list` (`--run <Zed Run>`: exactly one `worker-list` argv, no `task-list`, no `worker-show`, the row `orca Run <id>` / `not tied to this project`); `test_unknown_run_id_keeps_the_run_not_confirmed_note` (an unknown `--run` id: the transcripts carry "origin unknown: Run not confirmed"); `test_ledger_fallback_keeps_own_runs_and_drops_foreign` (the Zed Run id is in no argv, an own Run with empty ids and an admitted worker is kept, and the Zed Run id is absent from the Markdown header line `Scope: Runs`, the JSON `scope.runs` and every source row); `test_own_ledger_run_without_workers_is_pruned_and_header_says_none` (a ledger Run with `workers: []` is dropped and the header reads `Scope: Runs none`, a documented limit); `test_failed_worker_list_of_ledger_run_gives_generic_row` (the only trace is `orca worker-list (ledger Run)` / `call failed` and `orca_available` is false); `test_failed_worker_list_of_named_run_keeps_origin_note`; `test_pathless_worker_is_foreign_and_counted`; `test_stale_repo_id_is_rescued_by_name_and_mismatch_is_counted`; `test_root_without_listing_row_admits_by_path_and_says_so`; `test_root_outside_main_and_worktree_folder_is_kept` (root is a linked worktree made like `git worktree add ../x`: its `WorktreeState`, its tab-map entries and its workers are in the report and no `scope guard` row appears); `test_truncated_listing_adds_scope_row` (`worktree ps` answers `truncated: true`: the row `project scope` / `listing truncated`); `test_orca_unavailable_reads_root_and_shows_folders` (`worktree ps` fails: only the root is read and the header still shows the project folders); `test_unknown_identity_reads_root_only` (pointer `gitdir: /nonexistent`, the row `project scope` / `root only`, header `Project folders: <root> only (identity unknown: ...)`); `test_main_checkout_is_read_when_root_is_a_linked_worktree` (root `a1`: git calls include M and `a2`); `test_tab_map_filters_by_launch_dir`; `test_whole_payload_has_no_foreign_text` (through `CliRunner`, neither the published Markdown nor the stdout JSON holds a marker, a Zed path raw or as `_project_key`, the Zed repo name, `repoId`, Run id, dispatch id, tab handle or branch, and no line counts other projects); `test_invariance_when_foreign_objects_are_deleted` (the same layout built twice, with and without the Zed objects, gives identical Markdown and JSON after normalising the times, the report path and the base folder text); `test_scope_guard_removes_a_leaked_item`. A shared helper `assert_no_guard_row(payload)` is used by every other test to assert that the `scope guard` row is absent.

Acceptance criteria:
- `uv run pytest tests/sweep/test_project_scope.py -q` passes.
- Temporarily replacing the `scope.contains` admission in `_worktree_paths` with `True` makes `test_collect_reads_no_foreign_worktree` and `test_whole_payload_has_no_foreign_text` fail; temporarily publishing ready Tasks for every trusted Run makes `test_mixed_run_publishes_no_foreign_ready_task` fail; temporarily skipping the context rebuild in `run` makes `test_ledger_fallback_keeps_own_runs_and_drops_foreign` fail; temporarily dropping the `admitted_ready` check in the guard makes `test_bound_run_keeps_its_ready_task_through_the_guard` fail; temporarily skipping the path replacement in the guard makes `test_foreign_show_path_is_replaced_by_the_list_path` fail.

## Phase 6: Contract wording, guide and docs

## Task 13: Update WC-16 and WC-19 in `WORKER-CONTRACT.md` and their pins

In `src/superclaude/core/WORKER-CONTRACT.md` replace four sentences and leave every other line of WC-16 and WC-19 as it is.
- Line 324 (last sentence of WC-16). Old: "Rows of the `/sc:sweep` report that belong to another project are ignored under WC-19, because the report's discovery of worktrees is host-wide." New: "The `/sc:sweep` report holds only the coordinator's own project, because the sweep command reads only the project of its checkout root; a row that still looks foreign is ignored under WC-19."
- Line 328 (second sentence of WC-19). Old: "The Orca inbox, terminal, worktree and prompt-wait listings cover every project on the host, and the worktree discovery behind the `/sc:sweep` report is host-wide too, so a listing shows sessions of projects that are not the coordinator's." New: "The Orca inbox, terminal, worktree and prompt-wait listings cover every project on the host, so a listing shows sessions of projects that are not the coordinator's."
- Line 334. Old: "A coordinator MUST filter the rows of the `/sc:sweep` report the same way before it reads or acts on any row of it, because its discovery of worktrees is host-wide." New: "A coordinator MUST run `/sc:sweep` from its own project's checkout, with no `--root` or `--run` of another project, and MUST still check each row of the report the same way before it acts on it."
- Line 335. Old: "The sweep command's own collection still reads every worktree it discovers, because the sweep CLI has no project filter. This rule covers what the coordinator reads, relays and acts on from the report, not what the command collects; a project filter inside the sweep CLI is a separate follow-up." New: "The sweep command's own collection MUST read only the project of its checkout root: it admits a worktree by this rule before any git, contract, transcript or worker read, reads only the root when the project of the root cannot be established, and keeps every other project's paths, rows and text out of the report."

Neither new sentence may contain the word "may". In `tests/skills/test_worker_contract.py` update the pins in `RULE_PHRASES`: the phrase of `scope-sweep-report-filtered` (line 785) becomes "A coordinator MUST run `/sc:sweep` from its own project's checkout, with no `--root` or `--run` of another project, and MUST still check each row of the report the same way before it acts on it."; the entry `scope-sweep-collection-host-wide` (lines 788 to 793) is renamed `scope-sweep-collection-own-project` and its phrase becomes "The sweep command's own collection MUST read only the project of its checkout root"; the phrase of `scope-pointer-in-wc16` (line 827) becomes the new line-324 sentence.

Acceptance criteria:
- `grep -n "host-wide\|no project filter\|every worktree it discovers\|discovery of worktrees" src/superclaude/core/WORKER-CONTRACT.md` prints nothing.
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, including `test_scope_rule_section_never_says_may` and the parametrized MUST-to-may checks over `_SCOPE_MUST_RULES`.

## Task 14: Update `HOW-WE-WORK.md`, its plugin mirror and the guide pins

In `src/superclaude/core/HOW-WE-WORK.md`: line 378 loses the clause `, and so does the worktree discovery behind the `/sc:sweep` report`, so the sentence reads "Orca's inbox, terminal, worktree and prompt-wait listings cover every project on the host, so the coordinator filters first. In short:". Line 381 becomes: "- A coordinator MUST filter before any screen, transcript or worker read and before any relay, and MUST run `/sc:sweep` from its own project's checkout and still check each row of its report the same way before it reads or acts on any row. The sweep command's own collection reads only the project of its checkout root." Then copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` with `cp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. In `tests/core/test_how_we_work_routing_table.py` (`_SCOPE_CLAUSES`, lines 1097 and 1098): the phrase of `sweep-report-filtered` becomes "MUST run `/sc:sweep` from its own project's checkout and still check each row of its report the same way before it reads or acts on any row"; the key `sweep-collection-host-wide` is renamed `sweep-collection-own-project` with the phrase "The sweep command's own collection reads only the project of its checkout root". The new text contains no "may".

Acceptance criteria:
- `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` reports no difference, and `grep -n "host-wide" src/superclaude/core/HOW-WE-WORK.md` prints nothing.
- `uv run pytest tests/core/test_how_we_work_routing_table.py -q` passes, including `test_scope_rule_never_says_may` and the mirror check.

## Task 15: Document the project scope in the sweep command, skill and user guides

Edit four files; read each section before editing it.
- `src/superclaude/commands/sweep.md` (options table, line 39), `docs/user-guide/commands.md` (table row at line 606) and `docs/user-guide/orchestrator-mode.md` (table row at line 52): the `--root <dir>` row becomes "The checkout root; it must hold `.git`. It also decides which project is read."
- After the flag table in each of those three files add this paragraph: "**Which project it reads.** The sweep reads only the project of `--root`: that project's main checkout and the worktrees Orca keeps for it under `<workspaces>/worktrees/<Repo>/`. It reads no other project's worktrees, transcripts, Runs or tabs, and its report names none. There is no flag to read every project; to sweep another project, run it with that project's `--root`. When the checkout is not recognised, the sweep reads the root alone and the report says `Project folders: <root> only`. A Run found only through the ledger is kept when one of its workers works inside the project; a ledger Run with no worker rows is not listed, and the ready Tasks of ledger Runs are not shown. A Run named with `--run` is always listed, but its ready Tasks are shown only when it is the Run the coordinator is bound to; the report counts the ones it hides. The ledger lists Runs by their worker identifiers, so the sweep still asks Orca about a ledger Run that has no worker identifiers (it publishes nothing from it unless one of its workers works inside the project). The ready Tasks of the bound Run are shown without an ownership check, because the bound Run is the project's own."
- `docs/user-guide/commands.md` (line 609) and `docs/user-guide/orchestrator-mode.md` (line 55): "`git status` in each worktree" becomes "`git status` in each worktree of the project".
- `src/superclaude/skills/sc-sweep-protocol/SKILL.md` (Inputs, line 19): append the sentence "The command reads only the project of `--root`; the skill adds no flag for another project."
- Leave `docs/designs/orchestrator-mode.md` unchanged (its line 561 describes Phase 1 calls, not scope).
Afterwards run `make sync-dev`.

Acceptance criteria:
- `grep -n "Which project it reads" src/superclaude/commands/sweep.md docs/user-guide/commands.md docs/user-guide/orchestrator-mode.md` prints three lines, and the SKILL.md sentence is present.
- `make sync-dev` then `make verify-sync` exit 0, `make lint` exits 0, and `uv run pytest tests/sweep/ tests/skills/test_worker_contract.py tests/core/test_how_we_work_routing_table.py -q` passes.
- `git status --short` shows no path under `.claude/` staged.
