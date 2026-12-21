---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261220-231023
version: "1"
priority: Medium
created_date: "2026-12-20"
---

# Derive the relay's own-project keys from the sweep's project scope

Source: ./source.md
Goal: `own_project_keys` in `src/superclaude/cli/asks/relay.py` returns the same project key set from the main checkout and from a worker worktree inside the project's worktree folder, keeps worker and main-checkout asks, drops asks of unrelated project folders, and leaves keyless `orca:` rows exactly as they are.

## Constraints

- Change only `src/superclaude/cli/asks/relay.py` and `tests/asks/test_asks.py`; `src/superclaude/cli/sweep/scope.py` stays unchanged and `relay.py` gets no new import (`project_scope` is already imported at line 32 and `tests/engine/test_import_boundaries.py` already lists `superclaude.cli.sweep.scope`).
- `_in_project` (`relay.py` lines 220-224), the expiry handling (`relay.py` lines 213-214 and `store.py` lines 262-263) and the no-usable-root rule (`relay.py` lines 95-96) stay as they are.
- `own_project_keys` stays the one shared set read by `own_project_asks`, `expired_asks` and, as `scanned_keys`, by `store.observe`; no second helper, no key filter in `_scan`, `send` or `pending_relays`, and no migration of rows already stored under a foreign key.
- Never compare project keys by string prefix: the key encoding is lossy (`/` and `-` both become `-`), so `IronClaude-tools` must not match `IronClaude`.
- Tests build their folder layouts under `tmp_path` and never touch the real worktree or home folders of the machine.

## Phase 1: Own-project keys follow the sweep's project scope

## Task 1: Rewrite the body of own_project_keys in relay.py

In `src/superclaude/cli/asks/relay.py`, replace the body of `own_project_keys` (lines 187-199: the `own = {_project_key(root)}` line, the `folders = [Path(root).parent]` list, the worktree-folder append and the loop over `folder.iterdir()`) so the keys come from the sweep's project scope. Keep the early `return frozenset()` for a payload with no root. The new body is:

```python
scope = project_scope(Path(root))
own = {_project_key(root)} | {_project_key(str(f)) for f in scope.folders}
if scope.worktree_folder is not None:
    try:
        own |= {_project_key(str(p)) for p in scope.worktree_folder.iterdir() if p.is_dir()}
    except OSError:
        pass
return frozenset(own)
```

The raw `_project_key(root)` stays so a symlinked root keeps its current key (`project_scope` resolves the root). Keep the comment that the folder encoding is lossy and that keys are compared against real folders, never by prefix. Update the two docstrings that still say "every folder beside it under the checkout's parent": the one of `own_project_keys` (lines 175-177) and the one of `own_project_asks` (lines 205-206); they now say that the keys are those of the checkout root, its main checkout, the sweep's worktree folder and the real folders in that worktree folder. The docstring also states a known limit: the keys cover only worktree folders that still exist, so an ask from a worker whose worktree folder is already removed is not in the set (unchanged by this change), and for rows already stored the outcome reads as 'for newly scanned asks'. Do not touch `scope.py`, `_in_project`, `own_project_asks`, `expired_asks` or `_scan`.

Acceptance criteria:
- `own_project_keys` no longer reads `Path(root).parent`; it returns the keys of the root, the main checkout, the worktree folder and each real child directory of the worktree folder, and for a payload whose root has no usable `.git` it returns only the root's key.
- The keys cover only worktree folders that still exist; an ask from a worker whose worktree folder is already removed is not in the set (known limit, unchanged by this change).
- The dependents `own_project_asks` (`relay.py` line 210), `expired_asks` (line 229) and `_scan` (line 469, the `scanned_keys` argument of `store.observe`), plus `record_scan` in `src/superclaude/cli/asks/decision_ingest.py` (line 335, through `own_project_asks`), keep working unchanged and now read the one corrected set.
- `git diff --stat` shows only `src/superclaude/cli/asks/relay.py` changed for this task; `scope.py` and the import list of `relay.py` are untouched, so `tests/engine/test_import_boundaries.py` still passes.
- `uv run pytest tests/engine/test_import_boundaries.py tests/sweep/test_relay_contract.py -q` passes.
- Start state: none, launch path unchanged: src/superclaude/cli/asks/relay.py:306

## Phase 2: The existing ownership test uses a real project layout

## Task 2: Rewrite test_only_the_destination_projects_asks_are_kept with a real .git layout

Depends on: Task 1

In `tests/asks/test_asks.py`, rewrite `test_only_the_destination_projects_asks_are_kept` (lines 71-101). Today its `root` (`base/IronClaude/issue-980`) has no `.git`, so after Task 1 the scope helper falls back to the root alone and the sibling worktree ask `B` (`issue-981`) would be dropped. Build the layout the sweep sees: a main checkout `tmp_path/IronClaude` with a `.git/worktrees/issue-980` directory, the worktree folder `tmp_path/worktrees/IronClaude` holding `issue-980` and `issue-981`, a `.git` pointer file in `issue-980` with the single line `gitdir: <main>/.git/worktrees/issue-980`, and the look-alike `tmp_path/worktrees/IronClaude-tools/issue-5`. Keep the six asks and the expectation that the kept list is the own-project ask, the sibling worktree ask and the keyless `orca:` ask, in that order; keep the `no_root` half (a payload with `scope` holding only runs keeps only the `orca:` ask). Keep the existing module-level constants (`ROOT`, `OWN_KEY`, `FOREIGN_KEY`) used by other tests.

Acceptance criteria:
- `uv run pytest tests/asks/test_asks.py::test_only_the_destination_projects_asks_are_kept -q` passes against the Task 1 code, with the sibling worktree ask `B` (`issue-981`) kept because it sits in the worktree folder of a root that has a real `.git` pointer.
- The test keeps the prefix look-alike (`IronClaude-tools`) dropped and the `transcript:` row with no key dropped.
- `uv run pytest tests/asks -q` passes; the rewritten test is the only existing test in `tests/asks` whose setup changed.

## Phase 3: Regression tests for both checkout layouts

## Task 3: Add the main-checkout test with a real foreign project beside it

Depends on: Task 2

Covers: REQ-1238002

In `tests/asks/test_asks.py`, add a helper `_build_project_layout(tmp_path)` that returns the paths of the main checkout, the worker worktree, `OtherProject` and the foreign worker, and builds this layout under `tmp_path`: a main checkout `IronClaude` with a `.git` directory and `.git/worktrees/issue-7`, a worker worktree `worktrees/IronClaude/issue-7` whose `.git` file points at that admin folder, an unrelated project folder `OtherProject` beside the main checkout with its own `.git` directory, and a foreign worker `worktrees/OtherProject/issue-9`. Add `test_main_checkout_root_keeps_workers_and_drops_other_projects`: with `payload["scope"]["root"]` set to the main checkout, asks keyed by `relay._project_key(str(worker))` and `relay._project_key(str(main))` are kept, and asks keyed by the key of `OtherProject` and of the foreign worker are dropped.

Acceptance criteria:
- The new test passes against the Task 1 code and fails against the old code (the old code kept the `OtherProject` ask), so it states from the main checkout that a worker ask under `<tmp>/worktrees/<Project>/<worker>` is kept and another project's ask is dropped.
- To show the new test fails against the old code, run it before applying Task 1, or against a scratch copy of `git show HEAD:src/superclaude/cli/asks/relay.py`, and record which assertion fails.
- The helper creates real directories and `.git` entries only under `tmp_path`.
- `uv run pytest tests/asks/test_asks.py -q` passes.

## Task 4: Add the same-answer test from the main root and from a worker root

Depends on: Task 3

Covers: REQ-1238001

In `tests/asks/test_asks.py`, using the Task 3 helper, add `test_own_project_keys_are_the_same_from_the_main_root_and_a_worker_root` asserting `relay.own_project_keys` is equal for a payload whose root is the main checkout and for one whose root is the worker worktree, and `test_a_worker_root_keeps_the_main_checkouts_ask_and_drops_other_projects` asserting that from the worker root an ask keyed by the main checkout is kept and the `OtherProject` ask is dropped (the old code dropped the main checkout's ask from a worker root).

Acceptance criteria:
- Both tests pass against the Task 1 code and fail against the old code.
- To show the new tests fail against the old code, run them before applying Task 1, or against a scratch copy of `git show HEAD:src/superclaude/cli/asks/relay.py`, and record which assertion fails.
- The key-set equality test also asserts the set holds neither the key of `OtherProject` nor the key of the folder that holds all projects' main checkouts.
- The equality holds for a worker that is a direct child of the worktree folder; the set from an external linked worktree is a superset (Task 5).
- `uv run pytest tests/asks/test_asks.py -q` passes.

## Phase 4: Edge layouts, keyless rows and stored rows

## Task 5: Add the edge-layout tests for the key set

Depends on: Task 3

In `tests/asks/test_asks.py`, using the Task 3 helper, add tests for these layouts, one test each: the look-alike folders `IronClaude-tools` beside the main checkout and `worktrees/IronClaude-tools/issue-5` are dropped from both roots; a main checkout with a `.git` directory but no `worktrees/<name>` folder raises nothing and yields the keys of the root and the scope folders; a root with no `.git` and a root whose `.git` file has a malformed first line each yield only their own key; a symlink to the worker worktree, created at `tmp_path/link-to-issue-7` outside the worktree folder, used as the root yields the real path's keys plus the link's own key; a linked worktree that lives outside the worktree folder keeps its own root key, the main checkout key and the keys of the real children of the worktree folder, and none of the folders beside it. Variant layouts (no `worktrees/<name>` folder, no `.git`, malformed `.git`, symlink, external worktree) are built inline from `tmp_path`, not by the Task 3 helper.

Acceptance criteria:
- Each of the five tests passes against the Task 1 code; the test for the missing worktree folder shows no exception.
- None of the tests creates a path outside `tmp_path`; the symlink test removes nothing it did not create.
- The symlink test asserts that the symlinked root's keys minus `_project_key(str(link))` equal the real worker root's keys, and that `_project_key(str(link))` is in the symlinked root's keys.
- `uv run pytest tests/asks/test_asks.py -q` passes.

## Task 6: Add the keyless-row and stored-row tests

Depends on: Task 3

Covers: REQ-1238003

In `tests/asks/test_asks.py`, using the Task 3 helper, add `test_keyless_rows_keep_their_behaviour_from_both_roots`: from the main root and from the worker root an `orca:` ask with `project_key` None is kept, a `transcript:` ask with `project_key` None is dropped, and a payload with no `scope.root` keeps only the `orca:` ask. Add `test_a_foreign_stored_row_stays_pending_and_an_own_row_closes`: store one row under the key of `OtherProject` and one under the worker's key with `store.observe`, run `relay.check` from the main root with an empty complete scan (the pattern of the existing test around `test_asks.py` line 1893 and its `ledger_file`, `NOW` and `RUN` fixtures), and assert the foreign row is still `pending` while the own row is closed as `reply_observed`.

Acceptance criteria:
- Both tests pass against the Task 1 code; the keyless-row test shows the same results from both roots.
- `uv run pytest tests/asks tests/lifecycle/test_launch_paths.py tests/sweep/test_relay_contract.py tests/sweep/test_scope.py tests/engine/test_import_boundaries.py -q` passes.
- `uv run ruff format --check src/superclaude/cli/asks/relay.py tests/asks/test_asks.py` reports nothing to reformat.
- `make lint` reports no new finding in the two changed files and `make test` reports no new failure; the only existing test whose outcome changed is the one rewritten in Task 2.
- For the type half of source.md:22, run mypy on `src/superclaude/cli/asks/relay.py` before and after the change (baseline from a scratch copy made with `git show HEAD:src/superclaude/cli/asks/relay.py`) and show no new error, or record that `make lint` is the repository's type check, per source.md:20.
