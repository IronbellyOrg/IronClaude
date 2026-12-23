---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue1443Stage2T-20261222-183952
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Read the Git state of a worktree whose Git output is over 8 MiB

Source: ./source.md
Goal: The sweep reads the Git state of a worktree whose tracked-path list, filter-attribute reply or status output is longer than 8 MiB, so the worktree row is read instead of unscanned with `worktree not readable`, while a selected executable filter, a failed or malformed Git reply, a timeout and a missing source still leave the row unscanned, and ask detection and ask relay behave as before.

## Constraints

- Edit only these files: `src/superclaude/cli/sweep/probes.py`, `tests/sweep/conftest.py`, `tests/sweep/test_probes_allowlist.py`, `tests/sweep/test_git_config_hole.py` and `tests/coord_watch/test_observation.py`. Do not edit `src/superclaude/cli/sweep/commands.py`, `pr_source.py`, `classify.py`, `report.py`, `contract.py`, `models.py` or anything under `src/superclaude/cli/coord_watch/`: the watcher needs no change, because an unscanned `git status` source already does not stop seeding (PR 1445 and PR 1596 stay as they are).
- Keep `ALLOWED_GIT` exactly as it is (the test `test_allowed_git_is_unchanged_by_issue_706` pins it) and keep every Git call going through `check_git_args` and the `_git` argv prefix (`git --no-optional-locks -C <path> -c core.fsmonitor=false`). Add no Git verb and no flag.
- Do not raise `OUTPUT_LIMIT`. It still bounds the Orca, `gh pr list` and inbox reads and every other `_git` call, and `_trim_history` in `src/superclaude/cli/sweep/commands.py` keeps its 8 MiB protection through the default.
- A read that fails, times out, is malformed or comes back with the wrong number of fields leaves the row unscanned as `worktree not readable` (or the existing time-budget reason when the budget was cut). Never treat an unread reply as read, and never skip the filter check to save size.
- The chosen reading method is a larger separate bound plus attribute reads in batches, not a streaming reader. The cheaper alternative of one Popen with a chunked read and a kill at the limit is left for the day a call is seen to exceed the new bound; `_git` records that trigger in its shortcut comment.
- Run Python and tests only through `uv run`. Task-owned evidence goes under `./artifacts/` in this package. Stage nothing under `.claude/`.

## Phase 1: A larger, separate bound for the two calls that can exceed 8 MiB

## Task 1: Add the large Git read bound and the `limit` keyword to `_git`

Covers: REQ-1443003

In `src/superclaude/cli/sweep/probes.py`, directly after `OUTPUT_LIMIT` (line 118), add three module constants with the same `# proposed` comment style as their neighbours: `GIT_LARGE_LIMIT = 64 * 1024 * 1024` (the bound for the tracked-path list and the status output of one worktree; 64 MiB is about 700,000 tracked paths of 90 bytes), `ATTR_BATCH_BYTES = 1 * 1024 * 1024` and `ATTR_BATCH_PATHS = 20_000` (the most tracked-path bytes and paths one `check-attr` call receives, so one reply stays near 1.4 MiB and far below `OUTPUT_LIMIT`). Give `_git` (line 411) a keyword-only parameter `limit: int = OUTPUT_LIMIT`, compare `len(proc.stdout) + len(proc.stderr)` against `limit` instead of `OUTPUT_LIMIT`, and raise `GitCallFailed(f"output over {limit} bytes")`, so the default message stays `output over 8388608 bytes`. Replace the shortcut comment above the `subprocess.run` call with one that says the output is buffered and checked after the child exits, that the 10 s call timeout and the `limit` bound it, and that the upgrade (Popen with a chunked read and a kill at the limit) is due only when a call is seen to exceed `GIT_LARGE_LIMIT`.

In `tests/sweep/conftest.py`, let `GitFake.__call__` (line 78) accept `limit=None` (a default of `probes.OUTPUT_LIMIT` would fail when the file loads, F1), map `None` to `probes.OUTPUT_LIMIT` after the import the method already does, store that value in the call record under the key `limit`, and let a canned response be a callable: when `out` is callable, replace it by `out(stdin)` before the bytes or text conversion. A response that is not callable behaves as before.

In `tests/sweep/test_probes_allowlist.py`, extend `test_byte_limits_are_pinned` (line 1981) with `probes.GIT_LARGE_LIMIT == 64 * MIB`, `probes.ATTR_BATCH_BYTES == MIB` and `probes.ATTR_BATCH_PATHS == 20_000`, and add `test_subprocess_output_boundary_for_git_with_the_large_limit` next to `test_subprocess_output_boundary_for_git` (line 2161), parametrized with the same `BOUNDARY` cases: with `fake_run.git` sized to `GIT_LARGE_LIMIT + delta`, `probes._git(..., limit=probes.GIT_LARGE_LIMIT)` returns the output for the two non-failing cases and raises `GitCallFailed` with the text `output over 67108864 bytes` for the third.

Acceptance criteria:
- `probes._git(path, *GIT_STATUS, timeout=5.0)` with no `limit` still raises `output over 8388608 bytes` for a reply of 8 MiB plus 1 byte and returns a reply of exactly 8 MiB, so `test_subprocess_output_boundary_for_git` passes unchanged.
- With `limit=probes.GIT_LARGE_LIMIT` a reply of 64 MiB is returned and one of 64 MiB plus 1 byte raises `GitCallFailed`, shown by the new boundary test.
- `grep -n "limit=" src/superclaude/cli/sweep/commands.py` prints nothing: the history cleanup caller keeps the default bound.
- `uv run pytest tests/sweep/test_probes_allowlist.py tests/sweep/test_trim_tracked.py tests/sweep/test_pr_source.py -q` passes, so the changed `GitFake` signature still serves every existing test.

## Phase 2: Filter check in batches and status with the larger bound

## Task 2: Read tracked paths and attributes in batches and give status the larger bound

Depends on: Task 1

Covers: REQ-1443003, REQ-1443004, REQ-1443005

In `src/superclaude/cli/sweep/probes.py`, change `_filter_blocks_status` (line 1373) and the status call of `_read_worktree` (line 1423). The config read stays as it is (default limit). Read the tracked paths with `_git(path, *LS_FILES, timeout=timeout, binary=True, limit=GIT_LARGE_LIMIT)`. Split the reply on NUL, drop the single empty entry after the last NUL, and fail closed with `GitCallFailed("unreadable tracked paths")` when any other entry is empty. Then walk the paths in batches: a batch ends before the path that would take it past `ATTR_BATCH_PATHS` paths or `ATTR_BATCH_BYTES` bytes (each path counts its own bytes plus the NUL; a single path longer than the byte limit forms a batch of its own). Send each batch to `_git(path, *CHECK_ATTR, timeout=<time left>, stdin=<the batch paths each followed by one NUL>, binary=True)` and split the reply as today. A reply whose field count is not exactly three times the number of paths in the batch raises `GitCallFailed("unreadable git attributes")` (today only a count that is not a multiple of three is refused; a short reply is missing evidence). Return `(True, origin)` as soon as a batch reply holds an attribute value that is a driver of the config, without reading the later batches. `timeout` becomes one window for the whole attribute walk: take `deadline = time.monotonic() + timeout` before the first batch, pass `deadline - time.monotonic()` as the call timeout, and when no time is left raise `GitCallFailed(f"timeout after {timeout:g} s")` so that `_read_worktree` still tells a cut budget (`budget.cut()`) from a failed read. An empty tracked list and a config with no driver keep returning `(False, origin)` with the same calls as today (no `ls-files` call without a driver). Pass `limit=GIT_LARGE_LIMIT` to the status call `_git(path, *ALLOWED_GIT[0], timeout=timeout, limit=GIT_LARGE_LIMIT)`. Update the docstrings of `_filter_blocks_status` (the three calls become the config read, one list read and a batched attribute read) and keep `FILTER_REASON`, the `worktree not readable` text and the `_unscanned` handling untouched. `ALLOWED_GIT`, `check_git_args` and `parse_status` are not edited.

Acceptance criteria:
- A worktree with a configured clean or process filter, 90,000 tracked paths of 100 bytes (about 9 MB of path bytes, more than `OUTPUT_LIMIT`) and no path that selects the filter is read: `read_worktree` returns a `read` row, `state.status_read` is True and the status call ran once with `limit=GIT_LARGE_LIMIT` (new tests in Task 3 and Task 4 prove this).
- A path that selects an executable filter is refused with `FILTER_REASON` and no status call, wherever it sits in the list, including the last batch; and the walk stops after the batch that held it.
- A failed `ls-files`, a failed or short or odd `check-attr` reply in any batch, an empty tracked path, a status failure and a timeout all give `worktree not readable` (or the budget reason when the budget was cut) and make no status call where the filter check did not finish.
- Ask detection and relay are unchanged: `uv run pytest tests/sweep/test_asks.py tests/sweep/test_relay_contract.py tests/sweep/test_classify.py tests/sweep/test_report.py tests/sweep/test_cli_contract.py tests/sweep/test_watch_contract.py tests/asks -q` passes with no edit to those files.
- The existing safety and path tests pass unchanged: `uv run pytest tests/sweep/test_git_config_hole.py tests/sweep/test_readonly.py tests/sweep/test_trim_tracked.py tests/sweep/test_trim_tracked_real_git.py -q`, and in `tests/sweep/test_probes_allowlist.py` the tests `test_tracked_paths_reach_check_attr_byte_for_byte`, `test_a_failed_or_unclear_inspection_is_refused_as_not_readable` and `test_allowed_git_is_unchanged_by_issue_706`.
- `uv run ruff check src/superclaude/cli/sweep/probes.py` prints no finding.

## Phase 3: Regression tests for the reader

## Task 3: Test the batching, the larger bound and every refusal with the Git fake

Depends on: Task 2

Covers: REQ-1443003, REQ-1443004

In `tests/sweep/test_probes_allowlist.py`, in the filter-test region that starts at line 3160, add tests that use the `patch_git` fixture and `probes.read_worktree(root, probes.Budget())`. Use a helper that builds N tracked paths of a given byte length, a `LFS_CONFIG` driver config (the constant already in the region) and a `check-attr` response callable that answers `path, filter, <value>` for every NUL-separated path of the stdin it receives (the value is `unspecified`, or `lfs` for one named path). The cases, each its own test with its inputs written out:
- Many paths: 90,000 paths of 100 bytes with no selecting path give a `read` row; every `check-attr` call recorded in `patch_git.precheck_calls` has stdin of at most `ATTR_BATCH_BYTES` bytes and at most `ATTR_BATCH_PATHS` paths, the stdin of all batches joined equals the `ls-files` reply byte for byte, the `ls-files` call record has `limit == GIT_LARGE_LIMIT`, the config call record has the default limit, and the one status call record has `limit == GIT_LARGE_LIMIT`.
- Batch edges: exactly `ATTR_BATCH_PATHS` short paths make one `check-attr` call and one more path makes two; paths whose bytes end exactly at `ATTR_BATCH_BYTES` stay in one batch and one more byte starts a second; one path longer than `ATTR_BATCH_BYTES` forms its own batch; non-UTF-8 path bytes (`\xff`) that fall across a batch edge arrive unchanged.
- Late selection: the selecting path is the last path of the last batch (answer `FILTER_REASON`, `patch_git.calls == []`, `state.status_read` False); the selecting path is in the first batch of several (same answer and exactly one `check-attr` call, so the walk stops early).
- Refusals: a `GitCallFailed` on the second batch, a reply with one triple too few, a reply with one triple too many, and an `ls-files` reply that holds an empty entry (`b"a\0\0b\0"`) each give `unscanned` with the text `worktree not readable` and no status call.
- Time: with `probes.time.monotonic` patched so the window of the attribute walk is used up before the second batch, the row is `unscanned`; its text is `worktree not readable` with the default `Budget()` and the budget reason (`Budget.budget_reason()`) with `Budget(total_s=5.0)`, whose call timeout is cut below the per-call limit.
- Large status: a status reply of 90,000 porcelain entries (` M path`, about 9 MB, more than `OUTPUT_LIMIT`) gives a `read` row whose `state.changed_paths` has 90,000 entries.

Acceptance criteria:
- Every new test name starts with `test_large_worktree_` so one selection runs them: `uv run pytest tests/sweep/test_probes_allowlist.py -q -k test_large_worktree_` passes, and its output is saved to `./artifacts/t3-pytest.log`.
- The tests that hold a 9 MB reply build it once per test from a helper and finish in well under a second each, so the file's run time grows by seconds at most; the whole file passes with `uv run pytest tests/sweep/test_probes_allowlist.py -q`.
- The existing tests in the filter-test region (from `SELECTED` to `test_tracked_paths_reach_check_attr_byte_for_byte`) are unchanged and pass.

## Task 4: Test a real Git worktree whose Git output is over 8 MiB

Depends on: Task 2

Covers: REQ-1443003, REQ-1443004

In `tests/sweep/test_git_config_hole.py`, add a helper `make_wide_repo(tmp_path, count)` that runs `git init -q -b main` in a new folder, writes one blob with `git hash-object -w --stdin`, and puts `count` index entries on that blob with one `git update-index --add --index-info` call fed `100644 <blob>\t<path>` lines (paths of the form `d<zero padded number>/<100 characters>.txt`, so no file exists on disk and status reports them as deleted), then add integration tests (decorated like the file's existing ones, using `sweep_read`, `hook`, `assert_plant_works` and the `_isolated_git` fixture):
- A filter driver is configured with a clean command that writes a marker file (`filter.lfs.clean` set to `hook(marker)`), no `.gitattributes` selects it, and the index holds 90,000 entries: `sweep_read` returns a `read` row and a state with `status_read` True and 90,000 changed paths, the marker file does not exist afterwards, and the helper's own assertion that the tracked-path list is longer than 8 MiB (`len(git(repo, "ls-files", "-z")) > probes.OUTPUT_LIMIT`) holds, so the test cannot pass by accident on a smaller repository.
- The same repository with a `.gitattributes` file in the worktree that selects the driver for one extra tracked path sorted last (`zz-last.dat` with `*.dat filter=lfs`): `sweep_read` returns `unscanned` with `git filter could run a program`, the marker file does not exist, and `assert_plant_works` shows the plant runs on a plain status. For that control (F2), write `zz-last.dat` to disk and `git add` it before the filter config and `.gitattributes` exist, then set the config and call the file's existing `make_stat_dirty` on it before `assert_plant_works` and again before `sweep_read`, because Git runs a clean filter only for a tracked file that exists on disk and is stat-dirty (an index-only entry is reported deleted and runs none).

Acceptance criteria:
- Both tests pass with `uv run pytest tests/sweep/test_git_config_hole.py -q -m integration` and each finishes in under 60 s on this machine; the elapsed time is written to `./artifacts/t4-timing.md`.
- The first test cannot pass on a repository below the old bound: it asserts that the `ls-files -z` output is longer than `probes.OUTPUT_LIMIT` before it reads the worktree, and on the code before Task 2 the same repository gives `worktree not readable` (the reply of `check-attr` is over 8 MiB).
- The tests do not depend on the host's Git configuration: they use the existing `_isolated_git` fixture and leave no file outside `tmp_path`.

## Phase 4: The watcher and the sweep consumers see the large worktree as read

## Task 5: Pin that a large read worktree and the removed-worker rows seed together

Depends on: Task 2

Covers: REQ-1443001, REQ-1443002, REQ-1443004

In `tests/coord_watch/test_observation.py`, add a test that connects the real producer to the watcher. Monkeypatch `probes._git` with a small stand-in that answers the config call with a clean-filter driver (`file:/x\0filter.lfs.clean\ncat\0`), the `ls-files` call with 90,000 paths of 100 bytes, each `check-attr` call with `unspecified` triples for the paths of its stdin, and the status call with the line `## main\0`. Call `probes.read_worktree(tmp_path, probes.Budget())` and build the payload sources from its `SourceCoverage` row the way the sweep reports it (an unscanned row becomes `source(row.name, row.unscanned)`, a read row adds no source). Use the file's existing helpers `settled`, `gone`, `source` and `payload` to add two settled finished rows of removed workers (each with `NOTE_CONTRACT_UNREADABLE` and its `gone(...)` source, as the stage 1 tests do). Assert that the row is read, that the sources hold no `git status` entry, and that `observe(...)` gives `obs.complete is True` with no unread row. Add two more cases built the same way: the stand-in raises `GitCallFailed` from `check-attr`, so the sources hold `git status <path>` with `worktree not readable` (a Git read that failed is shown as unscanned, never as read) and the scan stays complete because that source alone never counts; and a settled row whose own `contract d3` source reads `worktree not readable` (a truly unreadable contract, not the removed text) stays unread and makes `obs.complete` False.

Acceptance criteria:
- All three cases pass with `uv run pytest tests/coord_watch/test_observation.py -q`. The first case builds its `check-attr` reply from the stand-in per call, so it can only pass when the production code sends the paths in batches and each reply stays small.
- No file under `src/superclaude/cli/coord_watch/` changed: `git diff --stat -- src/superclaude/cli/coord_watch` prints nothing.
- `uv run pytest tests/coord_watch tests/sweep -q` passes in full, which includes the stage 1 removed-worker tests (`test_only_the_removed_worktree_exemption_marks_a_row_cleaned` and its neighbours) and `tests/coord_watch/test_module.py`, unchanged.
