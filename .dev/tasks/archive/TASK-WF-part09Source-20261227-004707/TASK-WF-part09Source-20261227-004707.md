---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-part09Source-20261227-004707
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# The tests catch scanner drift and the push-hook tests cannot skip silently (issue 1775, part 09)

Source: ./source.md
Goal: A new test fails when the scanner copy in `block-bare-python.sh` and the one in `require-orca-worktree-agent.sh` differ anywhere outside a written list of seven places, and the push-hook test file no longer skips any test because the hook lacks its `L2_GIT=` line: those tests always run, and the one expected failure is strict. Only two test files change.

## Constraints

- Only these two files change outside this package: `tests/hooks/test_launch_level_pre_push.py` and the new `tests/hooks/test_shell_scanner_copies.py`. No file under `src/`, `plugins/` or `docs/` changes.
- No test is deleted or loosened, and no skip is added. The test bodies under the removed skip marks stay as they are.
- If `test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual` passes once its expected failure is strict, the builder stops and reports it and does not loosen it.
- Tests start hook scripts only with a temporary home folder and made-up input. The new scanner test only reads the two scripts as text and writes only under the pytest temporary folder. No installed hook and no real settings file is touched; nothing under `.claude/` is staged.
- While building, run only the named test files. No full test run, commit, push or pull request is part of this plan; each needs the coordinator's word. No GitHub issue is created.
- Each `superclaude evidence capture` command is run from the repository root with `--owner TASK-WF-part09Source-20261227-003246`; its `--out` value is the path, from the root, of the named file inside the `artifacts` folder of this package (the folder that holds this plan).
- If a retry ladder is needed, its adviser calls use the sonnet alias.

## Phase 1: A test that notices scanner drift

## Task 1: Record the baseline and write the scanner comparison test, failing first

Before any edit, run `uv run pytest tests/hooks/test_launch_level_pre_push.py -q -rsxX -p no:cacheprovider` once and save the summary as `./artifacts/t1-baseline.md` with `superclaude evidence capture --kind pytest`.

Then create `tests/hooks/test_shell_scanner_copies.py`. It reads `src/superclaude/hooks/scripts/block-bare-python.sh` and `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh` as text and starts no hook.

- A helper returns the lines between the opening marker line `read -r -d '' SCANNER <<'AWK'` and the next line that is exactly `AWK`, and raises `AssertionError` with a clear message when the text does not hold exactly one opening marker or has no closing line after it.
- A helper returns the differing places of two scanner texts in order, each as a pair (lines of the first text, lines of the second text), built with `difflib.SequenceMatcher` from the standard library.
- A module constant `ALLOWED` is the written list of the seven places that differ today (source fact 1 says eight, counting the `sep` line twice): the block of 13 lines that only the worktree hook has (from `isorca[d] = 0` to the end of the function `fin`), the line of the function `sep`, the line `if (!need[o]) ...`, the command-word line (the python and pip names in one script, the `orca` and `orca-ide` test in the other), and the three other lines where the worktree hook adds `fin(...)` after `endword(...)`. Each entry holds the exact lines of both scripts, and a comment above the list says in one line why each kind of difference exists.
- Test 1: the differing places of the two real scripts equal `ALLOWED`.
- Test 2: a copy of `block-bare-python.sh` written under `tmp_path` with one shared scanner line changed (a line that is equal in both scripts) is compared with the real worktree hook; the result is not equal to `ALLOWED`, and one reported place holds the changed line.
- Test 3: the first helper raises `AssertionError` on a text without the markers.

Write the file first with `ALLOWED` holding only six of the seven places (leave out the `sep` line), run it, and save that failing run; then add the seventh place.

Acceptance criteria:
- `./artifacts/t1-baseline.md` exists, was captured before any edit, and shows the counts of the unchanged push-hook test file (passed, skipped with reasons, xfailed).
- With `ALLOWED` one place short, `uv run pytest tests/hooks/test_shell_scanner_copies.py -q -p no:cacheprovider` fails in Test 1 and the failure output names the `sep` line; the summary is saved as `./artifacts/t1-red.md` with `superclaude evidence capture --kind pytest`.
- With the complete list the same command passes (3 tests or more, 0 failed, 0 skipped); the summary is saved as `./artifacts/t1-green.md` the same way.
- `ALLOWED` holds exactly seven entries, and `git status --short` shows no change to any file under `src/` or `plugins/`.
- `uv run ruff check tests/hooks/test_shell_scanner_copies.py` and `uv run ruff format --check tests/hooks/test_shell_scanner_copies.py` exit 0.

## Phase 2: The push-hook tests always run

## Task 2: Remove the seam skip, make the expected failure strict and prove the skips are gone

Depends on: Task 1

First, before changing the test file, make the "before" half of the one-time proof: create a temporary folder with `mktemp -d` outside the checkout, copy into it what the test file needs to be collected and run (the file `tests/hooks/test_launch_level_pre_push.py` with the helper and fixture files it uses under `tests/`, the root pytest configuration, and the `src/superclaude` files it reads), remove the line that starts with `L2_GIT=` from the copied `src/superclaude/hooks/scripts/launch-level-pre-push.sh`, and run the copied test file there with `-rs`, selecting the tests that carry the seam skip. Save the summary as `./artifacts/t2-seam-before.md` (`superclaude evidence capture --kind pytest`). The real hook script is never changed.

Then change `tests/hooks/test_launch_level_pre_push.py`:

- Remove the definition of `HOOK_HAS_SEAM` (lines 1361 to 1363) and of `needs_seam` (lines 1364 to 1367), all 31 `@needs_seam` lines (the first above `test_budget_resets_imported_seconds` at line 1476, the last at line 3798), and the two hand-written `@pytest.mark.skipif(not HOOK_HAS_SEAM, ...)` marks above `test_install_fake_git_replaces_only_the_seam_line` (lines 1530 to 1533) and `test_allowed_ordinary_actor_no_git` (lines 1802 to 1805).
- In `test_order_protected_beats_ignored` (line 1971), `marker = fake_git(repo) if HOOK_HAS_SEAM else None` becomes `marker = fake_git(repo)`, and the last two lines become the plain `assert not marker.exists()` with its comment.
- The mark above `test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual` (line 3468) becomes `strict=True`; its reason text stays.
- Add one test next to `test_install_fake_git_replaces_only_the_seam_line`: it takes the `repo` fixture, rewrites the installed hook copy `repo.hook` (inside the temporary home) without its `L2_GIT=` line, and asserts that `install_fake_git(repo, "/tmp/fake-git")` raises `AssertionError` whose message holds `expected one L2_GIT= line, found 0`.
- Nothing else in the file changes. `install_fake_git` (line 1456) and its callers `fake_git` (line 1671), `git_stub` (line 2547) and `test_pathcheck_git_missing` stay as they are; `tests/hooks/test_launch_level_guard_l2_tokens.py`, which imports this module, uses neither removed name.

Last, make the "after" half of the proof: copy the changed test file over the one in the temporary folder, run the same selection again, save the summary as `./artifacts/t2-seam-after.md`, and remove the temporary folder. If the copied tree cannot run the file at all, write what happened into `./artifacts/t2-seam-note.md` and show the same with `--collect-only` output of the copied file before and after (skip marks with the seam reason before, none after); no script is changed and no test is weakened to make the proof work.

Acceptance criteria:
- `uv run pytest tests/hooks/test_launch_level_pre_push.py tests/hooks/test_launch_level_guard_l2_tokens.py -q -rsxX -p no:cacheprovider` exits 0; for the push-hook file the passed count is the baseline count of `./artifacts/t1-baseline.md` plus one, 1 test is xfailed, no test is xpassed, and no skip reason holds `L2_GIT`. The summary is saved as `./artifacts/t2-green.md` with `superclaude evidence capture --kind pytest`.
- A search of `tests/` for `needs_seam` and for `HOOK_HAS_SEAM` finds no line; the result is written into `./artifacts/t2-note.md`.
- `./artifacts/t2-seam-before.md` shows the selected tests skipped with the reason that names the `L2_GIT=` line, and `./artifacts/t2-seam-after.md` shows no skip with that reason for the same tests (they fail or error). If the fallback was used, `./artifacts/t2-seam-note.md` says so and holds the two collection results.
- The diff of `tests/hooks/test_launch_level_pre_push.py` against the state before this task, saved as `./artifacts/t2-diff.md` with `superclaude evidence capture --kind diff`, holds only: the removed definitions and marks named above, the two changed places of `test_order_protected_beats_ignored`, the one word `strict=True`, and the added test. No test function is removed and no assert is removed or weakened.
- `src/superclaude/hooks/scripts/launch-level-pre-push.sh` is unchanged (`git status --short` shows no change under `src/`), and the temporary folder no longer exists.

## Phase 3: Checks and notes

## Task 3: Run the repository checks and write the pull request notes

Depends on: Task 2

Write `./artifacts/t3-pr-notes.md` in plain words. It holds: what changed in each of the two files; one outcome line for each finding number C-1402, C-0868, C-1053, C-1054 and C-1096, taken from what Tasks 1 and 2 delivered (the scanner drift test, the removed skip mark with its two copies and the removed condition, the strict expected failure); the tests with the result before (`./artifacts/t1-baseline.md`, `./artifacts/t1-red.md`, `./artifacts/t2-seam-before.md`) and after (`./artifacts/t1-green.md`, `./artifacts/t2-green.md`, `./artifacts/t2-seam-after.md`), with counts; that the seven differing places of the part text of 2026-12-25 still hold today; that no script changed and no refusal verdict changed; the line `Refs IronbellyOrg/IronClaude#1775 (part 09)` and that no closing word is used with the issue number; and the follow-up list of the source section "Not changed, listed as follow-up".

Acceptance criteria:
- `make sync-dev`, `make verify-sync` and `make lint` exit 0, and `uv run ruff format --check src/ tests/` reports no file to change; the results are saved as `./artifacts/t3-checks.md`.
- `./artifacts/t3-pr-notes.md` exists and holds each item named above; every count in it equals the count in the evidence file it names.
- `git status --short` shows changes outside `.dev/` only in `tests/hooks/test_launch_level_pre_push.py` and `tests/hooks/test_shell_scanner_copies.py`; the output is saved as `./artifacts/t3-status.md`.
