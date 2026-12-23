---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261222-040643
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Make `asks outstanding` read a never-created Coordinator ledger as empty and keep failing for a deleted one

Source: ./source.md
Goal: `superclaude asks outstanding` (plain, `--if-changed` and `--json`) lists the open worker questions with exit 0 when the Coordinator ledger `.dev/decisions/Coordinator.jsonl` was never created, still exits 3 with `outstanding: failed missing_source` when a ledger that existed was deleted, and a new repeat-safe `asks create-ledger` command lets workspace setup create the empty ledger once.

## Constraints

- The Coder-side call to `asks create-ledger` (the workspace setup script) is a separate change in the repository IronbellyOrg/Coder and is not edited here.
- `asks answer` and `asks decided` keep recreating a deleted Coordinator ledger: `_read_world` is also called by them (`_answer` and `_decided` in src/superclaude/cli/asks/decision_commands.py), and `_damage` in the same file removes the own-source `missing_source` problem before they act. The `missing_source` row of the `asks answer` token table in docs/reference/decision-ledger.md therefore stays as it is.
- A read (`asks outstanding`) never writes the creation marker and never creates the ledger or its folder.
- The pipeline hardening verdict of this work is advisory (waiver status none). A downstream stage must not turn an advisory or blocked closure into a pass.
- Known limit, stale marker: a Coordinator checkout removed and recreated at the same path keeps the old marker, so `asks outstanding` there exits 3 `missing_source` until the marker file is deleted. `asks create-ledger` prints the marker path and the user guide says to delete that file in this case.
- Known limit, upgrade window: a Coordinator ledger written before this change has no marker until its next write or its next `asks create-ledger`; until then a deletion of it reads as empty. The user guide says to run `asks create-ledger` once in each existing Coordinator checkout (status `marked`).
- The change is limited to these files and the package `./artifacts/` folder (D-005): `src/superclaude/cli/asks/decision_store.py`, `src/superclaude/cli/asks/decision_commands.py`, `src/superclaude/cli/asks/commands.py`, `tests/asks/test_decision_view.py`, `tests/asks/test_decision_store.py`, `tests/asks/conftest.py`, `docs/user-guide/cli-groups.md`, `docs/reference/decision-ledger.md`, `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md`, `tests/asks/test_asks.py`, `tests/worktree_cleanup/conftest.py` and `tests/observe/conftest.py`. Nothing under `.claude/` is edited or staged.

## Phase 1: Creation marker

## Task 1: Add the creation marker to the shared locked writer and isolate test state

Setup first, before any edit (D-001): run `uv pip install -e ".[dev]"`, after which `uv run ruff --version` must print `ruff 0.15.20` and `uv run mypy --version` must start; if either does not, stop and report instead of editing. Then record the baseline: first write the output of `git rev-parse HEAD`, the commit the run started from, as the first line of `./artifacts/t1-mypy-baseline.log` (D-005), then run `uv run mypy src/superclaude/cli/asks/decision_store.py src/superclaude/cli/asks/decision_commands.py src/superclaude/cli/asks/commands.py` and append its output to that log, which must end with mypy's own result line (`Success: ...` or `Found N errors in M files ...`) because the error count is read from that line (D-001). Then, in `src/superclaude/cli/asks/decision_store.py`, import `state_base`, `root_key` and `write_atomic` from `superclaude.cli.engine.state` (the module already imports `private_umask`, `locked` and `LockTimeout` from there) and add three functions. `created_marker(ledger, state_home=None)` returns `state_base(state_home) / "superclaude" / "decisions-created" / f"{root_key(ledger)}.json"`, one marker per ledger path. `mark_created(ledger, state_home=None)` does nothing when the marker exists, otherwise calls `write_atomic` on the marker path with a small JSON record (`v`, the ledger path, the creation time from `iso_utc(utc_now())`) inside `private_umask()`. `was_created(ledger, state_home=None)` returns `os.path.lexists` of the marker path, so a marker that is present but unreadable still counts as created. In `_append_locked` (the function `append`, `_put` and `decision_ingest._append_batch` all reach) call `mark_created(source)` right after the successful `os.open`, only when `source.name == "Coordinator.jsonl"`, on every call so an existing unmarked ledger gains its marker on its next append, and swallow an `OSError` because the line is durable and its acknowledgement must not turn into a failure.

State isolation: add an autouse fixture that sets `XDG_STATE_HOME` to a folder under `tmp_path` named `state-home` (not `xdg`, and not created until something writes) to `tests/asks/conftest.py`, `tests/worktree_cleanup/conftest.py` and `tests/observe/conftest.py`, because `tests/worktree_cleanup/test_retire_copy.py` (lines 75 and 608, a subprocess that inherits the real environment) and `tests/observe/test_decision_adapter.py` (lines 73-91) also write `Coordinator.jsonl` through the real writer. Add the marker tests to `tests/asks/test_decision_store.py`.

Acceptance criteria:
- `created_marker`, `mark_created` and `was_created` exist in `src/superclaude/cli/asks/decision_store.py`, and a marker lives under `state_base()/superclaude/decisions-created/`, outside the checkout, so deleting `.dev/decisions/` does not delete it.
- Appending an event to a file named `Coordinator.jsonl` through `append`, through `decision_ingest._append_batch` and through `_put` creates the marker, and appending to a worker ledger such as `issue-989.jsonl` creates none (new tests in `tests/asks/test_decision_store.py`).
- A second append to the same ledger leaves the marker file unchanged, and an existing unmarked `Coordinator.jsonl` gains a marker on its next append.
- When the marker cannot be written (the test makes `write_atomic` raise `OSError`), `append` still returns an acknowledged `appended` result and the line is on disk.
- The marker file is created under a private umask (mode 0600 inside a 0700 folder).
- Each of the three conftest files keeps `XDG_STATE_HOME` inside the test's temporary folder, so no test in `tests/asks`, `tests/worktree_cleanup` or `tests/observe` writes a marker into the real home, and `uv run pytest tests/asks/test_decision_store.py tests/worktree_cleanup tests/observe -q` passes.
- Before any edit, `uv run ruff --version` printed `ruff 0.15.20` and mypy started, and `./artifacts/t1-mypy-baseline.log` holds the mypy output taken before the edit and ends with mypy's own result line (D-001).
- `uv run ruff format` and `uv run ruff check` on the files this task edited (`src/superclaude/cli/asks/decision_store.py`, `tests/asks/test_decision_store.py` and the three conftest files) each exit with code 0 (D-003).

## Phase 2: Reader

## Task 2: Fail only when the marker proves the ledger existed

Depends on: Task 1

In `src/superclaude/cli/asks/decision_commands.py`, `_read_world` (lines 222-228) sets a file-level `missing_source` problem whenever `os.path.lexists(own)` is false. Change the condition so the override fires only when the file is absent and `decision_store.was_created(own)` is true; with no file and no marker the result of `read_source(own)` (empty and clean) is kept and added to the world as before. Update the docstring of `_read_world` (lines 160-166) to say that only a deleted Coordinator ledger carries `missing_source`. Do not change `_damage` or the `answer` and `decided` flows.

In `tests/asks/test_decision_view.py` make two fixture changes. The `Cmd.coordinator` method (lines 1042-1045) also calls `decision_store.mark_created` on the ledger it creates, which keeps `test_a_deleted_coordinator_source_exits_3_with_missing_source` (lines 1152-1157) meaningful. The last assertion `assert not cmd.xdg.exists()` of `test_the_request_path_prints_the_list_or_the_empty_line_and_touches_no_state` (lines 1250-1268) is narrowed to the folder the request path must not make, `cmd.xdg / "superclaude" / "decisions-view"`, because the marked fixture now creates the state folder itself. Add new tests that run the real command through `asks_group`, each deleting the ledger, the marker file and the `decisions-created` folder first where it needs "never created": a never-created ledger with one worker question exits 0 for plain, `--if-changed` and `--json` and lists the question; with no question the plain request prints `No outstanding decisions.` and `--if-changed` prints the empty sentinel; a marked ledger whose file was deleted, and one whose whole `.dev/decisions/` folder was deleted, still exit 3 with `missing_source` for plain and `--if-changed`; an existing unmarked file reads normally.

Hardening proof, recorded in `./artifacts/t2-negative-witness.log` with the exact pytest command and its own exit code for each run, never one combined exit code: first the never-created tests are run with the reader condition temporarily reverted to the old unconditional absent-file check and each is recorded failing; then the deleted-after-creation tests are run with the override removed (an absent Coordinator ledger treated as empty) and each is recorded failing; then the fix is restored and every new test is recorded passing in its own run.

Acceptance criteria:
- With no `Coordinator.jsonl` and no marker, `asks outstanding`, `asks outstanding --if-changed` and `asks outstanding --json` exit 0 and show the open worker question (new tests in `tests/asks/test_decision_view.py`).
- With a marker and no file, and with a marker and the whole `.dev/decisions/` folder deleted, both plain and `--if-changed` exit 3 and print `outstanding: failed missing_source`, and `--if-changed` stores no fingerprint.
- A read never creates a marker or a file: after the never-created run the test asserts the marker folder and the ledger are still absent.
- `test_a_deleted_coordinator_source_exits_3_with_missing_source` and `tests/asks/test_decision_authority.py::test_the_first_answer_creates_a_missing_coordinator_source` pass, so `asks answer` still creates a missing ledger and the callers `_build`, `_answer` and `_decided` of `_read_world` keep working.
- `test_the_request_path_prints_the_list_or_the_empty_line_and_touches_no_state` passes with the narrowed assertion, and the autouse state-home fixture of Task 1 does not create `tmp_path/"xdg"`.
- `./artifacts/t2-negative-witness.log` records, per test, the failing result with the old unconditional reader (never-created tests), the failing result with the override removed (deleted-after-creation tests) and the passing result with the fix.
- Start state: none, launch path unchanged: src/superclaude/cli/asks/decision_commands.py:349
- `uv run ruff format` and `uv run ruff check` on the files this task edited (`src/superclaude/cli/asks/decision_commands.py` and `tests/asks/test_decision_view.py`) each exit with code 0 (D-003).

## Phase 3: Creation command

## Task 3: Add the repeat-safe `asks create-ledger` command and update the command pins

Depends on: Task 1

In `src/superclaude/cli/asks/decision_commands.py` add a click command `create-ledger` and register it in `src/superclaude/cli/asks/commands.py` beside the existing `asks_group.add_command(...)` lines (299-303). It runs from the Coordinator checkout as `_answer` does: `coordinator_checkout(decision_store.default_git_runner, Path.cwd())` finds it, and from any other folder the command exits 2 with `not_coordinator_checkout` (the pattern at lines 594-599). It targets `checkout.source_path` and refuses a symlink or a network disk as `decision_store.append` does. It decides the refusal and no-op outcomes from `os.path.lexists` of the file and `was_created` before it takes the lock, and takes `private_umask()` and `locked(source, LOCK_NAME, LOCK_TIMEOUT_S)` only when it is about to write, re-checking under the lock, so a refusal never makes the `.dev/decisions/` folder or `decisions.lock`. Cases: the file exists and has a marker, so nothing is done and the status is `exists`; the file exists without a marker, so only the marker is written and the status is `marked`; neither exists, so the file is created without truncation (`os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW | os.O_CLOEXEC`, mode 0o600), the file and its folder are fsynced, then the marker is written, status `created`; the file is absent while the marker exists, so nothing is recreated and the command exits 3 with `missing_source`. It prints one JSON line with the status, the ledger path and the marker path and exits 0, and on any failure (no checkout, lock timeout, I/O error, symlink) prints one JSON line with a reason token and exits 3.

Update the two command pins in `tests/asks/test_asks.py`: `test_the_asks_group_has_the_relay_retire_status_check_repair_retire_copy_outstanding_answer_and_decided_commands_only` (lines 1563-1574, the exact set of command names) and `test_superclaude_asks_help_lists_exactly_the_commands_the_user_guide_names` (lines 1577-1597, the sorted `asks --help` list) both gain `create-ledger`, which sorts between `check` and `decided` in the help list. Add the command tests to `tests/asks/test_decision_store.py`.

Acceptance criteria:
- `superclaude asks create-ledger` run twice in a Coordinator checkout exits 0 both times, prints `created` then `exists`, and leaves the ledger empty and unchanged the second time.
- A ledger that exists without a marker gets only a marker (status `marked`) and keeps its bytes; a missing file with a marker exits 3 with `missing_source` and is not recreated, and no `.dev/decisions/` folder or lock file is made by that refusal.
- Run from a folder that is not the Coordinator checkout, the command exits 2 with `not_coordinator_checkout` and writes nothing.
- When the marker write fails after the file was created (the test makes `write_atomic` raise), the command exits 3, and a rerun exits 0 with status `marked` and a marker present.
- The created file has mode 0600 and its folder 0700, and the command takes the `decisions.lock` lock only on the writing paths.
- After `create-ledger`, `asks outstanding` and `asks outstanding --if-changed` exit 0 on a checkout with no other ledger content, and after the file is then deleted both exit 3 with `missing_source`.
- Both command pins in `tests/asks/test_asks.py` list `create-ledger` and pass.
- Start state: none, reads no runtime id at start: src/superclaude/cli/asks/decision_commands.py:595
- `uv run ruff format` and `uv run ruff check` on the files this task edited (`src/superclaude/cli/asks/decision_commands.py`, `src/superclaude/cli/asks/commands.py`, `tests/asks/test_asks.py` and `tests/asks/test_decision_store.py`) each exit with code 0 (D-003).

## Phase 4: Documentation

## Task 4: Describe the never-created and deleted states, the marker and the upgrade step in the docs

Depends on: Task 3

In `docs/user-guide/cli-groups.md` change the `missing_source` gloss in the exit-code paragraph at line 145 from "(a registered source, or `Coordinator.jsonl`, absent or unreadable)" so it says a `Coordinator.jsonl` that existed and was deleted, or a registered source that cannot be read, and add a table row for `superclaude asks create-ledger` next to the `outstanding` row at line 141: it creates the empty Coordinator ledger once, is repeat-safe, is meant to be called by workspace setup, prints the marker path, and exits 3 `missing_source` for a ledger that was created and then deleted. Add two sentences there: run `asks create-ledger` once in each existing Coordinator checkout so a ledger written before this change gets its marker (status `marked`), and delete the marker file the command prints when the Coordinator checkout was recreated at the same path and the command reports `missing_source`.

In `docs/reference/decision-ledger.md` do not edit the `missing_source` row at line 124. Add one sentence after the `Damage rule:` paragraph that follows the `asks answer` token table saying that `asks outstanding` reads a never-created Coordinator ledger as empty and fails with `missing_source` only for one that was deleted, with its tokens listed in the user guide.

Acceptance criteria:
- `docs/user-guide/cli-groups.md` names `create-ledger` in the asks command table, no longer says an absent `Coordinator.jsonl` is always an error, and carries the upgrade step and the stale-marker step.
- `docs/reference/decision-ledger.md` holds the one new sentence about `asks outstanding` and its `missing_source` row at line 124 is unchanged.
- In `docs/user-guide/cli-groups.md` the `outstanding` exit codes and token names are unchanged apart from the `missing_source` gloss and the new `create-ledger` row, and `docs/reference/decision-ledger.md` changes only by the one new sentence (D-002).

## Task 5: Narrow the requirements wording for a never-created ledger

Depends on: Task 3

In `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` change line 175 (decision D1), line 516 (the `missing_source` description of section 8.1) and line 685 (FR-018) so each says that a never-created `Coordinator.jsonl` reads as an empty ledger (exit 0), that workspace setup creates it once with `asks create-ledger`, and that one that existed and is now missing exits 3 `missing_source` (D-004); keep line 700 (NFR-004) and lines 824 and 829 (checks D and I, which are about deletion) as they are.

Acceptance criteria:
- The three lines no longer say an absent `Coordinator.jsonl` is always `missing_source`, and they name the creation marker and `asks create-ledger` and state that a never-created ledger reads as empty (D-004).
- Lines 416, 700, 767, 824 and 829 of the same file are unchanged.

## Phase 5: Final checks

## Task 6: Run the lint, type and test checks over the whole change

Depends on: Task 2, Task 3, Task 4, Task 5

Change no file other than the logs below. Run every check in the environment that Task 1 set up (`uv pip install -e ".[dev]"`, ruff 0.15.20) (D-001). After every code, test and documentation change, run `uv run ruff check src/ tests/` and `uv run ruff format --check src/ tests/` (the CI gates in `.github/workflows/test.yml` lines 100-106), then `uv run mypy src/superclaude/cli/asks/decision_store.py src/superclaude/cli/asks/decision_commands.py src/superclaude/cli/asks/commands.py` and compare the count on its result line with the one on the last line of `./artifacts/t1-mypy-baseline.log` (D-001) (mypy is configured in `pyproject.toml` but no CI step or Makefile target runs it), then `uv run pytest tests/asks tests/worktree_cleanup tests/observe -q`. Save each command, its output and its exit code in `./artifacts/t6-final-checks.log`. Last, run `git diff --name-only <commit> -- . ':!.dev/tasks'`, where `<commit>` is the first line of `./artifacts/t1-mypy-baseline.log`, and save its output in the same log (D-005). A ruff failure or a higher mypy error count stops the run for an operator ruling (D-003).

Acceptance criteria:
- `./artifacts/t6-final-checks.log` shows `uv run ruff check src/ tests/` and `uv run ruff format --check src/ tests/` each with exit code 0.
- The mypy error count after the change is not higher than the count in `./artifacts/t1-mypy-baseline.log`, and the log states both counts.
- `uv run pytest tests/asks tests/worktree_cleanup tests/observe -q` ends with exit code 0 and the log holds its summary line.
- No file outside `./artifacts/` is changed by this task.
- The logged `git diff --name-only` output, with `.dev/tasks` excluded from the listing, lists only files from the Constraints list (D-005).
