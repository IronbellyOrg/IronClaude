---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261220-233328
version: "1"
priority: Medium
created_date: "2026-12-20"
---

# Keep git-tracked reports out of the sweep history trim

Source: ./source.md
Goal: `superclaude sweep run` and the engine tick stop deleting report files that git tracks under `.dev/sweeps/`, while old untracked reports are still removed after one hour, and a regression test and a real-git test prove it.

## Constraints

- Change only the files named in the tasks: `src/superclaude/cli/sweep/commands.py`, the sweep tests named below, and `docs/developer-guide/sweep-engine.md`.
- Add no git argument: `probes.ALLOWED_GIT` (src/superclaude/cli/sweep/probes.py:99-111) and its pinned tests (tests/sweep/test_probes_allowlist.py:445-448 and :3356) stay unchanged.
- Leave the four committed reports under `.dev/sweeps/` in place; do not move, delete or untrack them.
- Keep the `_trim_history` signature and the way `run` and the tick call it (src/superclaude/cli/sweep/module.py:139-144), because tests patch it through its module (module.py:10-13).
- A failed or incomplete git check must never permit a deletion.

## Phase 1: Guard the history trim

## Task 1: Skip git-tracked names in `_trim_history`

Change `_trim_history` in src/superclaude/cli/sweep/commands.py (defined at line 476, loop at lines 497-535) so it never unlinks a file that git tracks. Read git's tracked list lazily, once, at the first file that would be deleted (after the `old` check at lines 523-524 and the regular-file check at lines 526-527, before `os.unlink` at line 528): call `probes._git(output_dir, *probes.LS_FILES, timeout=10.0, binary=True)` (`probes` is already imported at line 31, `LS_FILES` is the existing `("ls-files", "-z")` entry at probes.py:109 and :112), split the bytes on NUL into a set, and skip a name when `os.fsencode(name)` is in that set. The working directory is `output_dir` so the names are relative to the sweep folder and the listing stays small. When `probes._git` raises `probes.GitCallFailed`, stop deleting and return the lines already collected plus one line `[sweep publish] could not remove old report: <sanitize(exc)>`, the same shape as the lines at lines 494 and 532-534. A tick with nothing old makes no git call. Mark the 10-second timeout with a short comment saying it is a literal with no shared constant. Covers the production caller `_trim` (module.py:139-144), which reaches the function from `output_step` (module.py:130, the `run` path and the engine publish) and `quiet_step` (module.py:228, the quiet tick); neither is edited.

Acceptance criteria:
- An old report-named regular file that git lists as tracked is never unlinked, whether it is reached by `sweep run` or by the engine tick.
- An old untracked report-named regular file is still removed after `HISTORY_RETENTION_SECONDS` (3600 s), and the newest report pair is still kept when `keep_newest` is set.
- When the tracked-list call raises `probes.GitCallFailed`, nothing further is deleted and the returned tuple holds exactly one added line starting with `[sweep publish] could not remove old report:`.
- `git ls-files -z` is invoked with `output_dir` as its working directory and no argument other than the existing allow-listed pair; `probes.ALLOWED_GIT` is byte-for-byte unchanged and tests/sweep/test_probes_allowlist.py still passes.
- The `_trim_history` signature, `module._trim` and the module-level patch points named in module.py:10-13 are unchanged; `uv run pytest tests/sweep/test_module_stages.py tests/sweep/test_cli_contract.py -v` passes without edits to those files.

## Phase 2: Unit tests and existing-test upkeep

## Task 2: Add unit tests for the tracked-file guard

Depends on: Task 1

Covers: REQ-1278002

Create tests/sweep/test_trim_tracked.py using the `patch_git` fixture (tests/sweep/conftest.py:111-118) and `GitFake.respond_inspect(cwd, "ls-files", output)` (conftest.py:75-76), with the helpers style of tests/sweep/test_quiet_publication.py:189-193 (`stamped`) and the `fixed_now` fixture (conftest.py:169-172). Cover: an old tracked pair survives while an old untracked pair in the same folder is removed (the regression test the issue asks for); `probes.GitCallFailed` from `ls-files` removes nothing and returns exactly one line; the recorded git call in `patch_git.precheck_calls` has `args == ("ls-files", "-z")` and `cwd` equal to the folder; a trim whose folder holds nothing old makes no git call; the newest-pair rule still keeps a pair when `keep_newest=True` and a tracked name is present. Write this test before Task 1 changes commands.py, run it, and record the failing output in progress.md; then apply Task 1 (or revert Task 1 through a temporary WIP commit, never a bare `git stash`) (M-01).

Acceptance criteria:
- tests/sweep/test_trim_tracked.py holds a test that calls `commands._trim_history` with an old git-tracked report and asserts the file still exists afterwards, and that test fails against the code from before Task 1 (the file is deleted there).
- A second test asserts an old untracked report in the same folder is removed, so the one-hour cleanup of untracked history is still covered.
- A test asserts that a `GitCallFailed` answer leaves every old file in place and returns one stderr-shaped line.
- A test asserts the `ls-files` call has `cwd` equal to the sweep folder and `args == ("ls-files", "-z")`, and another asserts no git call happens when nothing is old.
- `uv run pytest tests/sweep/test_trim_tracked.py -v` passes and starts no process (the autouse guard at tests/sweep/conftest.py:22-42 stays active).

## Task 3: Give the three direct `_trim_history` tests the git fake

Depends on: Task 1

In tests/sweep/test_quiet_publication.py, add the `patch_git` fixture parameter to the three tests that call `commands._trim_history(tmp_path, ...)` directly: `test_trim_history_keeps_the_newest_pair_when_it_is_older_than_the_retention` (line 196), `test_trim_history_without_keep_newest_still_removes_every_old_pair` (line 211) and `test_the_newest_pair_is_the_one_with_the_highest_suffix_of_the_latest_second` (line 221). Without it the first old file triggers the real git call, which the autouse guard in tests/sweep/conftest.py:34-42 turns into an assertion error. The fake answers `ls-files` with empty bytes, so their existing expectations stay as written. The tick-based tests in the same file go through the `world` fixture of tests/sweep/test_module_stages.py, which already fakes git, and need no edit; tests/sweep/test_project_scope.py needs no edit because its fixture seeds no old report (its `seen <= admitted` check at lines 224-227 only fails if a git call with the sweep folder as working directory happens, so run the file and allow `<root>/.dev/sweeps` there only if it fails).

Acceptance criteria:
- The three tests named above take `patch_git` and keep their assertions unchanged.
- `uv run pytest tests/sweep/test_quiet_publication.py tests/sweep/test_project_scope.py -v` passes.
- No test in tests/sweep starts a real process except tests that carry the `integration` mark on the test function itself; the whole-folder run of Task 6 checks it (B-01).

## Phase 3: Real-git proof

## Task 4: Prove the fix with real git and `sweep run`

Depends on: Task 1

Covers: REQ-1278001

Create tests/sweep/test_trim_tracked_real_git.py with one test carrying the `integration` mark on the function itself (the guard at tests/sweep/conftest.py:30-33 reads only a function's own marks; tests/sweep/test_git_config_hole.py:19-20 does both module and function). Copy or import the isolated git environment of tests/sweep/test_git_config_hole.py (its `_isolated_git` fixture at lines 28-46, which is local to that module, and its `git(...)` helper at lines 49-57) and drive `superclaude sweep run --root <checkout>` with the run arguments of the `_run` helper of tests/sweep/test_cli_contract.py (lines 184-188). Do not request the `env` or `patch_git` fixtures, because they fake git; build the Orca fake, the clock patch and `sweep_home` directly, in the shapes of tests/sweep/test_cli_contract.py:89-98 and tests/sweep/conftest.py:181-189, and leave `probes._git` real. Create the checkout with `git init` in a fresh folder under `tmp_path`, not `sweep_root.root`, and add `skipif(shutil.which('git') is None)` to the test (M-02). Before invoking, bind a Run the way `_bind` does (tests/sweep/test_cli_contract.py:172-174) and answer the Run reads the way `_world` does (tests/sweep/test_cli_contract.py:177-181), or pass `--run <id>`; pass `--root` of the fresh checkout; assert the run exits 0 before checking files and `git status` (B-02). Build the temporary `git init` checkout with no `.gitignore` copied into it (M-03), so `.dev/sweeps/` is not ignored; its `.dev/sweeps/` holds old report-named files (for example `20200101-000000-sweep.md`) that are committed, plus one old report-named file that is not committed. Write this test before Task 1 changes commands.py, run it, and record the failing output in progress.md; then apply Task 1 (or revert Task 1 through a temporary WIP commit, never a bare `git stash`) (M-01).

Acceptance criteria:
- The run exits 0 before any file or status check (B-02).
- After the run, `git status --porcelain .dev/sweeps` in the temporary checkout shows no deleted entry and no untracked entry other than the new report `.md` and `.json` pair and `latest.json` (M-03; issue criterion that a run leaves the status empty apart from new untracked reports).
- The committed old report still exists on disk, and the old uncommitted report is gone.
- The test fails against the code from before Task 1 (the committed file is deleted there), which is the negative witness for the real boundary.
- The test starts a process only because it carries the `integration` mark, and `uv run pytest tests/sweep/test_trim_tracked_real_git.py -v` passes.

## Phase 4: Documentation

## Task 5: State in the engine guide that a tracked report is never removed

Depends on: Task 1

In docs/developer-guide/sweep-engine.md, at the sentence that says a tick on the default folder trims old reports but keeps the newest pair (around line 69, `keep_newest` and `_trim_history` in `sweep/commands.py`), add one sentence saying a report that git tracks is never removed, and that a failed tracked-list read leaves every old report in place with one stderr line; the same sentence states the accepted risk that an inherited `GIT_INDEX_FILE` or an absolute `GIT_DIR` can make the tracked list read as empty, with no production-code change (M-04). Do not edit the other guides that repeat "deletes its own reports older than one hour" (docs/user-guide/observer.md, docs/user-guide/commands.md, docs/user-guide/cli-groups.md, docs/user-guide/orchestrator-mode.md).

Acceptance criteria:
- docs/developer-guide/sweep-engine.md holds one added sentence that names the tracked-file rule and the fail-safe, next to the existing `keep_newest` sentence.
- No other documentation file is changed.

## Phase 5: Final gate

## Task 6: Run the final gate (B-01)

Depends on: Task 5

Run lint and the whole sweep test folder once all other tasks are done.

Acceptance criteria:
- `make lint` passes.
- `uv run pytest tests/sweep -v` passes.
