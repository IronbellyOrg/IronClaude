---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261222-205726
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Make three mode tests check git's stored mode and the owner's execute permission (issue 1639)

Source: ./source.md
Goal: A full test run passes in a checkout made under umask 077 (a new Orca worktree), because the three tests that compared a tracked script's on-disk mode with exactly 755 now check the mode git stores (100755) and the owner's execute permission, and still fail when git stores 100644 or the owner cannot execute the file. No source script and no file mode changes.

## Constraints

- Test-only change: do not edit `src/superclaude/hooks/scripts/ask-format-check.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh` or their file modes.
- Do not change tests that create or install their own files and compare exact modes (`tests/hooks/test_launch_level_pre_push.py`, `tests/skills/test_issue_l2_install.py`, `tests/skills/test_issue_orca_worktree.py`, `tests/engine/*`, `tests/cli/test_coordinator_standing_store.py`, `tests/issue_watch/*`), nor the `os.access(..., os.X_OK)` checks on other tracked hooks; they already pass when the owner can execute.
- Never run `chmod` on a tracked script to make a test pass.
- Do not touch anything under `.claude/`.

## Phase 1: Add the shared mode check

## Task 1: Create the helper `tests/hooks/git_mode.py`

Covers: REQ-1639001

Create `tests/hooks/git_mode.py` (the folder already holds `__init__.py`, and `tests/skills/release_testing_fakes.py` shows that test modules import helpers as `tests.<folder>.<module>`). It exposes one function, `assert_git_executable(path: Path) -> None`, with these rules:
- Find the repository root by looking for a `.git` entry (a folder or, in a worktree, a file) in `path` or any parent. When there is none (for example a source archive), call `pytest.skip` with a reason that says the stored mode cannot be read outside a git work tree; never pass silently.
- Inside a work tree, run `git -C <root> ls-files -s -- <path relative to root>` with the `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`, `GIT_PREFIX` and `GIT_COMMON_DIR` variables removed from the child environment (a hook that runs the tests sets them). If `git` is not on PATH, or the command fails, raise `AssertionError` with a message that says so; an untracked path (empty output) also raises `AssertionError`.
- Require that every mode git prints for the path equals `100755`; otherwise raise `AssertionError` naming the path and the stored mode (for example `100644`).
- Require the owner execute bit on disk: `stat.S_IMODE(path.stat().st_mode) & stat.S_IXUSR`; otherwise raise `AssertionError` naming the path and `owner execute permission missing`.
- Never compare group or other permission bits.

Acceptance criteria:
- `tests/hooks/git_mode.py` exists and `from tests.hooks.git_mode import assert_git_executable` imports without error under `uv run pytest`.
- Called on `src/superclaude/hooks/scripts/ask-format-check.sh` in this worktree it returns without error; it reads the mode with `git ls-files -s` and never compares the on-disk bits with `0o755`.
- A path git stores as `100644` raises `AssertionError` whose message contains the path and `100644`; a path stored `100755` without the owner execute bit raises `AssertionError` whose message contains `owner execute`.
- Outside a git work tree it skips with a reason instead of passing.
- `make lint` reports no new finding for the file.

## Phase 2: Pin the helper with regression tests

## Task 2: Create `tests/hooks/test_git_mode.py` with the umask 077, 100644 and no-owner-execute cases

Depends on: Task 1

Covers: REQ-1639001

Create `tests/hooks/test_git_mode.py` that builds a throwaway repository in `tmp_path` (`git init -q`, `git add`, no commit needed; every `git` call runs with the same `GIT_*` variables removed as in Task 1) and calls `assert_git_executable` from `tests/hooks/git_mode.py`. Cases, one test each:
- A file stored as 100755 whose on-disk mode was then changed to 700 passes.
- A file created while `os.umask(0o077)` is in force (restore the old mask in a `finally`), added with the owner execute bit set, so it is on disk as 700 and stored 100755, passes.
- A file that is 755 on disk but stored 100644 (made with `git update-index --chmod=-x`) fails with `AssertionError` and the message names `100644`.
- A file stored 100755 whose on-disk mode is changed to 600 fails with `AssertionError` and the message names `owner execute`.
- A file that was never added fails with `AssertionError`.
- A file in a folder with no `.git` in any parent raises the pytest skip exception (guard the test with a skip when `tmp_path` itself sits inside a git work tree).

Acceptance criteria:
- `uv run pytest tests/hooks/test_git_mode.py -v` passes all cases, including when the whole run is started under `umask 077`.
- The 100644 case and the owner-execute case each fail the helper for their own reason: the first message names the stored mode, the second names the owner execute permission, so neither can pass through the other's check.
- Every test cleans up through `tmp_path`; none of them edits a tracked file or runs `chmod` on one.
- `make lint` reports no new finding for the file.

## Phase 3: Switch the three tests to the helper

## Task 3: Replace the exact 755 assertion in `tests/hooks/test_ask_format_check.py`

Depends on: Task 1

Covers: REQ-1639001

In `test_the_script_is_executable_and_stored_as_755` (the function that holds `mode = stat.S_IMODE(HOOK.stat().st_mode)` and `assert mode == 0o755`), replace those two lines with `assert_git_executable(HOOK)` imported from `tests.hooks.git_mode`. Keep `assert os.access(HOOK, os.X_OK)` and the function name. Remove the `stat` import only if nothing else in the file uses it.

Acceptance criteria:
- The function no longer compares the on-disk mode with `0o755` and still asserts `os.access(HOOK, os.X_OK)`.
- `uv run pytest tests/hooks/test_ask_format_check.py -v` passes in this worktree and when the file set is copied under `umask 077` so the hook is 700 on disk.
- If git stores the hook as 100644, or the owner execute bit is removed, the function fails (shown by Task 2's cases for the same helper).
- `make lint` reports no new finding for the file.

## Task 4: Replace the exact 755 assertion in `tests/hooks/test_ask_format_check_registration.py`

Depends on: Task 3

Covers: REQ-1639001

In `test_the_script_is_a_file_with_mode_755`, keep `assert SCRIPT.is_file()` and `assert os.access(SCRIPT, os.X_OK)`, and replace `assert stat.S_IMODE(SCRIPT.stat().st_mode) == 0o755` with `assert_git_executable(SCRIPT)` imported from `tests.hooks.git_mode`. Keep the function name. Remove the `stat` import only if nothing else in the file uses it (the other tests in the file use `json`, `os` and `Path`).

Acceptance criteria:
- The function no longer compares the on-disk mode with `0o755` and still asserts `is_file()` and `os.access(SCRIPT, os.X_OK)`.
- `uv run pytest tests/hooks/test_ask_format_check_registration.py -v` passes in this worktree and with the script at mode 700 on disk.
- The other tests of the file (the `_FRESHNESS_SCRIPTS` count and the `hooks.json` registration checks) still pass unchanged.
- `make lint` reports no new finding for the file.

## Task 5: Replace the exact 755 assertion in `tests/skills/test_release_testing_build_template.py`

Depends on: Task 4

Covers: REQ-1639001

In `test_the_script_is_a_bash_script_with_mode_755_and_passes_bash_n`, replace `assert stat.S_IMODE(SCRIPT.stat().st_mode) == 0o755` as follows. `SCRIPT` is `Path(os.environ.get("BUILD_TEMPLATE_UNDER_TEST") or SCRIPTS_DIR / "build-template.sh")`, and the test-only `BUILD_TEMPLATE_UNDER_TEST` setting points at an untracked copy in other tests, so: call `assert_git_executable(SCRIPTS_DIR / "build-template.sh")` (imported from `tests.hooks.git_mode`) for the tracked script, and assert `SCRIPT.stat().st_mode & stat.S_IXUSR` for the script under test. Keep the first-line check `startswith("#!/bin/bash\n")`, the `bash -n` syntax check, the `SCRIPT` definition and the replacement-script setting exactly as they are. Keep the `stat` import (still used).

Acceptance criteria:
- The function no longer compares the on-disk mode with `0o755`, and still checks the `#!/bin/bash` first line and `bash -n` on `SCRIPT`.
- `uv run pytest tests/skills/test_release_testing_build_template.py -v` passes in this worktree, and the function passes with the script at mode 700 on disk.
- With `BUILD_TEMPLATE_UNDER_TEST` set to a copy that lacks the owner execute bit, the function fails; with it unset the tracked script is checked.
- The guard tests that set `BUILD_TEMPLATE_UNDER_TEST` still pass unchanged.
- `make lint` reports no new finding for the file.

## Phase 4: Record the exact-mode audit

## Task 6: Write the exact-mode audit to `./artifacts/t6-mode-audit.md`

Depends on: Task 5

Covers: REQ-1639002, REQ-1639003

Re-run the audit over `tests/` with Grep for `S_IMODE`, `st_mode`, `0o755`, `0o700`, `0o777` and `os.access`, and write `./artifacts/t6-mode-audit.md` with two tables. Table one lists every test that compares a tracked file's exact mode, with its new state (expected: none left outside the helper after Tasks 3 to 5). Table two lists every other exact-mode or `os.access` hit with the reason it stays unchanged: it creates or installs its own file in a temporary folder, or `os.access(..., os.X_OK)` which already holds when the owner can execute. Any tracked-file exact comparison found beyond the three is changed the same way as Tasks 3 to 5 within this task, and named in table one. Then run, from the plan's checkout, the three edited test files, `tests/hooks/test_git_mode.py` and `make lint`, and record the commands and their pass counts at the end of the file.

Acceptance criteria:
- `./artifacts/t6-mode-audit.md` exists with the two tables and the recorded command results.
- No test under `tests/` compares a tracked file's on-disk mode with an exact value; a Grep for `== 0o755` on tracked-file paths in `tests/hooks/test_ask_format_check.py`, `tests/hooks/test_ask_format_check_registration.py` and `tests/skills/test_release_testing_build_template.py` finds nothing.
- The recorded runs of the three edited files and `tests/hooks/test_git_mode.py` show no failure, and `make lint` shows no new finding.
- The file states that the full `make test` run in a fresh worktree without `chmod` is run by the owner after the pull request, because it takes too long for this task.
