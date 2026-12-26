---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan02WriteGuard-20261225-070922
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# The evaluation write guard cannot be widened by a link, and its tests leave the real home folder alone

Source: ./source.md
Goal: A path below an allowed folder that is a symbolic link is refused before anything is written in the link's target, the folder names `.` and `..` are refused as evaluation folders, and no test in `tests/cli/eval/test_hard_guard_real_home.py` reads or writes the developer's real `~/.claude`.

## Constraints

- Only these files change: `src/superclaude/cli/eval/config.py`, `src/superclaude/cli/eval/artifact_layout.py`, `tests/cli/eval/test_hard_guard_real_home.py`, `tests/cli/eval/test_scratch_root_allowlist.py`, `tests/cli/eval/test_symlink_attacks.py`, `tests/cli/eval/test_artifact_layout.py`, `docs/eval/scratch-roots.md`. Evidence goes under `./artifacts/`.
- `src/superclaude/cli/eval/isolation.py`, `src/superclaude/cli/eval/commands.py` and `src/superclaude/cli/eval/coverage.py` are not edited. The two checks in `isolation.py` change only through the shared helper.
- The tasks run in the order given (audit findings C-1047, then C-0423, then C-0511), so that no test points at the real home folder while the guard is being changed.
- No real evaluation run and no model call. No test in `tests/cli/eval/test_hard_guard_real_home.py` may read or write the real `~/.claude` (F2).
- The machine is busy: while building, run only the test files a task names (`uv run pytest <file> -q`). The full `uv run pytest tests/cli/eval -q` and `make lint` run once, before the commit.
- Not part of this plan: a link deeper inside a folder given with `--output-dir` is still followed; a folder replaced by a link after the check; the path-safety pattern still uses `match` with `$`.
- Use `uv` for every Python command.

## Phase 1: The home-folder tests work on a stand-in

## Task 1: Make `tests/cli/eval/test_hard_guard_real_home.py` use a stand-in home folder in a temporary folder

Audit finding C-1047. Today the fixture `real_claude_dir` in `tests/cli/eval/test_hard_guard_real_home.py` returns `Path.home() / ".claude"` and skips the test when that folder is missing, the fixture `cleanup_leaked_eval_homes` deletes folders inside it, and two tests accept new entries there when their name starts with the test prefix.

First add the test `test_stand_in_claude_dir_is_temporary(real_claude_dir, tmp_path)`: it asserts that `real_claude_dir` is inside `tmp_path`, then that it holds at least one entry. Before the first run (F1), make a folder with `mktemp -d` (outside the repository and pytest's temporary tree) that holds `.claude` with one file, and type the literal path it prints (no shell variable) as `<stand-in>` in the commands below. Run only the new test with `HOME` set to that folder and save the failing output. Then change the file, and run the whole file with the same `env HOME=<stand-in>` form until the new test passes; only then run it with the plain command, and delete the folder. The changes:

- The fixture `real_claude_dir` takes `tmp_path` and `monkeypatch`, creates a home folder inside `tmp_path`, sets the environment variable `HOME` to it, creates `.claude` inside it with one file and one subfolder, and returns `Path.home() / ".claude"`. Both `pytest.skip` calls are removed.
- The fixture `cleanup_leaked_eval_homes` is removed, with its parameter in every test that names it and the `shutil` and `Iterator` imports when nothing else uses them.
- In `test_setup_refuses_real_dot_claude_as_home_root` and `test_setup_refuses_when_scratch_root_symlinks_into_real_dot_claude` the blocks that accept new entries with the test prefix are replaced by one assertion that the set of entry names after the refused call equals the set before it.
- The module text at the top and the docstrings of the changed tests are corrected: they no longer say that a folder is created before the refusal, that the tests are skipped without `~/.claude`, or that leaked folders are cleaned up. They say the folder is a stand-in.

Acceptance criteria:
- `./artifacts/t1-red.log` holds the output of `uv run env HOME=<stand-in> pytest tests/cli/eval/test_hard_guard_real_home.py -q -k test_stand_in_claude_dir_is_temporary` (F1) taken after adding the new test and before changing the fixture, and it shows `test_stand_in_claude_dir_is_temporary` failing.
- `./artifacts/t1-green.log` holds the output of `uv run pytest tests/cli/eval/test_hard_guard_real_home.py -q` (F1) after the change, with every test in the file passing and none skipped.
- The file contains no `pytest.skip`, no `cleanup_leaked_eval_homes` and no assertion that accepts a new entry under the stand-in folder.
- Every test in the file still asserts the same refusal as before (`HomeContainmentViolation` with the same `check` value), and `test_hard_guard_contract_pin` still passes.

## Phase 2: An allowed folder that is a link no longer allows its target

## Task 2: Change `_resolve_prefix` so the allowed folder's own name is not resolved

Depends on: Task 1

Audit finding C-0423. `_resolve_prefix` in `src/superclaude/cli/eval/config.py` returns `Path(prefix).expanduser().resolve(strict=False)`, which follows a link in the last name. The candidate path is fully resolved, so a path below an allowed folder that is a link is accepted in the link's target.

First add three tests, run the two test files and save the failing output:

- `test_symlinked_root_does_not_allow_its_target` in `tests/cli/eval/test_scratch_root_allowlist.py`: a folder inside `tmp_path`, a link to it inside `tmp_path`, an `EvalConfig` whose `allowed_scratch_roots` holds only the link; `resolve_scratch_root(link / "x", config=config)` raises `ScratchRootViolation`.
- `test_root_below_a_symlinked_parent_is_accepted` in the same file: a real folder `real/root` inside `tmp_path`, a link `parent-link` to `real`, an `EvalConfig` that allows `parent-link / "root"`; `resolve_scratch_root(parent-link / "root" / "x", config=config)` returns `real / "root" / "x"` resolved. This test passes before the change and guards against a fix that ignores links entirely.
- `test_allowlisted_symlink_root_is_refused_before_any_write` in `tests/cli/eval/test_symlink_attacks.py`: an empty target folder, a link to it, an `EvalConfig` that allows only the link; `HomeIsolation(eval_id="E1", home_root=link, session_id=...).setup(config=config)` raises `HomeContainmentViolation` with `check == "scratch_root_allowlist"`, and the target folder is still empty afterwards.

Then change `_resolve_prefix`: expand `~`, make the path absolute without following links (`Path.absolute()`), resolve the parent with `resolve(strict=False)`, and append the last name unresolved. Update its docstring to say so. A root whose last name is `..` then never matches a resolved candidate, which refuses instead of allowing.

In `tests/cli/eval/test_scratch_root_allowlist.py` also change the expected values that assumed the old behaviour, so they do not depend on the machine: in `test_resolve_prefix_helper_handles_relative_and_absolute` the expected values become `Path("/tmp").resolve() / "eval-runs"` and `Path(".dev").resolve() / "eval-runs"`, and in `test_rejects_non_allowlisted_paths` the last assertion expects `Path("/tmp").resolve() / "eval-runs"` in `err.allowed`.

Acceptance criteria:
- `./artifacts/t2-red.log` holds the output of `uv run pytest tests/cli/eval/test_scratch_root_allowlist.py tests/cli/eval/test_symlink_attacks.py -q` taken before the change to `_resolve_prefix`; it shows `test_symlinked_root_does_not_allow_its_target` and `test_allowlisted_symlink_root_is_refused_before_any_write` failing and `test_root_below_a_symlinked_parent_is_accepted` passing.
- `./artifacts/t2-green.log` holds the output of `uv run pytest tests/cli/eval/test_scratch_root_allowlist.py tests/cli/eval/test_symlink_attacks.py tests/cli/eval/test_hard_guard_real_home.py tests/cli/eval/test_path_containment.py tests/cli/eval/test_containment.py tests/cli/eval/test_defense_in_depth.py tests/cli/eval/test_scratch_root_policy.py tests/cli/eval/test_home_isolation_extend.py -q` after the change, with every test passing.
- The three callers of the helper keep working without an edit: `resolve_scratch_root` (`src/superclaude/cli/eval/config.py`), `containment_guard` and `HomeIsolation.setup` (`src/superclaude/cli/eval/isolation.py`). `git diff --stat` shows no change to `isolation.py` or `commands.py`.
- The refusal is a `ScratchRootViolation`, which `eval run` already turns into exit code 2 in `src/superclaude/cli/eval/commands.py` (the `except ScratchRootViolation` block after the output-folder check); `test_scratch_root_violation_exit_code_is_two` still passes. For a linked allowed folder, exit code 2 rests on reading that code, not on a command test (F3).
- `_resolve_prefix(Path("/tmp/eval-runs"))` equals `Path("/tmp").resolve() / "eval-runs"`, and a relative root is anchored at the current folder.

## Phase 3: The names `.` and `..` are refused as evaluation folders

## Task 3: Make the path-safety pattern in `src/superclaude/cli/eval/artifact_layout.py` reject `.` and `..`

Depends on: Task 2

Audit finding C-0511. `_EVAL_ID_PATH_SAFETY_PATTERN` is `^[A-Za-z0-9_.-]{1,64}$`, so `compose_per_eval_dir(run_dir, "..")` returns `<run_dir>/per-eval/..`, which is the run folder itself, and `"."` returns `<run_dir>/per-eval/.`, which is the folder shared by all evaluations.

First add `test_compose_per_eval_dir_rejects_dot_names` to `tests/cli/eval/test_artifact_layout.py`: `compose_per_eval_dir(run_dir, ".")` and `compose_per_eval_dir(run_dir, "..")` each raise `ValueError`. The same test asserts that `compose_per_eval_dir` accepts `.hidden` and `a..b` (F4). Run the file and save the failing output. Then change the pattern so that exactly those two names are refused and every other name it accepts today stays accepted (for example a negative lookahead `(?!\.{1,2}$)` at the start). Update the pattern's docstring in one line.

Acceptance criteria:
- `./artifacts/t3-red.log` holds the output of `uv run pytest tests/cli/eval/test_artifact_layout.py -q` taken before the change, showing `test_compose_per_eval_dir_rejects_dot_names` failing.
- `./artifacts/t3-green.log` holds the output of `uv run pytest tests/cli/eval/test_artifact_layout.py tests/cli/eval/test_eval_id_regex.py tests/cli/eval/test_artifact_reproducibility.py -q` after the change, with every test passing.
- `my_eval-1.0`, `E1`, `.hidden` and `a..b` are still accepted by the pattern; `.`, `..`, the empty name, `../escape` and a name with a slash are refused. `tests/cli/eval/test_eval_id_regex.py` is not edited.
- `allocate_per_eval_paths` in the same file, which calls `compose_per_eval_dir`, is not edited and its tests pass.

## Phase 4: The document and the pull request notes say what the guard now does

## Task 4: Correct the sentence in `docs/eval/scratch-roots.md` and write the pull request notes

Depends on: Task 3

In `docs/eval/scratch-roots.md`, section "Why an allowlist (and not a denylist)", the sentence that ends "only the three named roots above (resolved symlink-free via `Path.resolve()`) are ever accepted" is wrong after Task 2. Replace the text in the brackets so the sentence says: the parent of each root is resolved, the root's own name is not, so a root that is itself a symbolic link is refused. Change no other sentence of the document.

Write `./artifacts/pr-notes.md` for the pull request text. It holds one line for each of the audit findings C-1047, C-0423 and C-0511 saying what changed, the lines `Refs IronbellyOrg/IronClaude#1829` and `Refs IronbellyOrg/IronClaude#1763`, one line saying that a developer who made `/tmp/eval-runs` or `.dev/eval-runs` a link to another disk is refused after this change and must use a real folder or a mount, and one line naming the two things not done (a link deeper inside a folder given with `--output-dir`; a folder replaced by a link after the check).

Acceptance criteria:
- `docs/eval/scratch-roots.md` no longer contains the words "resolved symlink-free via"; the corrected sentence names the three roots as before and says a root that is a link is refused.
- `./artifacts/t4-docs.log` holds the output of `uv run pytest tests/cli/eval/test_scratch_root_policy.py -q` after the edit, with every test passing (that file compares the document with the policy text in `src/superclaude/cli/eval/config.py`).
- `./artifacts/pr-notes.md` exists and holds the three finding lines, the two `Refs` lines, the line about linked allowed folders and the line about what is not done.
- (F2) Before the commit, `uv run pytest tests/cli/eval -q` and `make lint` pass, and `git status --porcelain --untracked-files=all` lists, outside `.dev/` and `./artifacts/`, only the seven files under Constraints. If the full run or `make lint` fails only in files outside those seven, edit nothing, record the failure in `./artifacts/pr-notes.md` and stop for the coordinator.
