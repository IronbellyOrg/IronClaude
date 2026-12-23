---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261222-020642
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Make `asks outstanding` read a never-created Coordinator ledger as empty and keep failing for a deleted one

Source: ./source.md
Goal: `superclaude asks outstanding` (plain and `--if-changed`) lists the open worker questions with exit 0 when the Coordinator ledger `.dev/decisions/Coordinator.jsonl` was never created, still exits 3 with `outstanding: failed missing_source` when a ledger that existed was deleted, and a new repeat-safe `asks create-ledger` command lets workspace setup create the empty ledger once.

## Constraints

- The Coder-side call to `asks create-ledger` (the workspace setup script `coordinator-ensure`) is a separate change in the repository IronbellyOrg/Coder and is not edited here.
- `asks answer` and `asks decided` keep recreating a deleted Coordinator ledger: `_read_world` is also called by them (src/superclaude/cli/asks/decision_commands.py, `_answer` and `_decided`), and `_damage` in the same file removes the own-source `missing_source` problem before they act.
- A read (`asks outstanding`) never writes the creation marker.
- Work only in the files named by the tasks; nothing under `.claude/` is edited or staged.

## Phase 1: Creation marker

## Task 1: Add the creation marker to the shared locked writer

Covers the source requirement "keep a creation marker outside the checkout and set it wherever the Coordinator ledger is written". In `src/superclaude/cli/asks/decision_store.py` import `state_base`, `root_key` and `write_atomic` from `superclaude.cli.engine.state` (the module already imports `private_umask` from there) and add three functions. `created_marker(ledger, state_home=None)` returns `state_base(state_home) / "superclaude" / "decisions-created" / f"{root_key(ledger)}.json"`, one marker per ledger path. `mark_created(ledger, state_home=None)` does nothing when the marker exists, otherwise calls `write_atomic` on the marker path with a small JSON record (`v`, the ledger path, the creation time from `iso_utc(utc_now())`) inside `private_umask()`. `was_created(ledger, state_home=None)` returns `os.path.lexists` of the marker path, so a marker that is present but unreadable still counts as created. In `_append_locked` (the function every writer reaches: `append`, `_put` and `decision_ingest._append_batch`) call `mark_created(source)` right after the successful `os.open`, only when `source.name == "Coordinator.jsonl"` (`COORDINATOR_SOURCE` plus `.jsonl`), on every call so an existing unmarked ledger gains its marker on its next append, wrapped so that an `OSError` is swallowed because the line is durable and its acknowledgement must not turn into a failure. In `tests/asks/conftest.py` add an autouse fixture that sets `XDG_STATE_HOME` to a folder under `tmp_path` so no test writes a marker into the real home. In `tests/asks/test_decision_store.py` add tests for the marker.

Acceptance criteria:
- `created_marker`, `mark_created` and `was_created` exist in `src/superclaude/cli/asks/decision_store.py`, and a marker lives under `state_base()/superclaude/decisions-created/`, outside the checkout, so deleting `.dev/decisions/` does not delete it.
- Appending an event to a file named `Coordinator.jsonl` through `append`, through `decision_ingest._append_batch` and through `_put` creates the marker, and appending to a worker ledger such as `issue-989.jsonl` creates none (new tests in `tests/asks/test_decision_store.py`).
- A second append to the same ledger leaves the marker file unchanged, and an existing unmarked `Coordinator.jsonl` gains a marker on its next append.
- When the marker cannot be written (the test makes `write_atomic` raise `OSError`), `append` still returns an acknowledged `appended` result and the line is on disk.
- The marker file is created under a private umask (mode 0600 inside a 0700 folder).
- `tests/asks/conftest.py` keeps `XDG_STATE_HOME` inside the test's temporary folder, and `uv run pytest tests/asks -q` still passes for the files that do not depend on the reader change.

## Phase 2: Reader

## Task 2: Fail only when the marker proves the ledger existed

Depends on: Task 1

Covers the source requirement "read a never-created ledger as empty, keep exit 3 for a deleted one" for both display forms. In `src/superclaude/cli/asks/decision_commands.py`, `_read_world` (lines 222-228) sets a file-level `missing_source` problem whenever `os.path.lexists(own)` is false. Change the condition so the override fires only when the file is absent and `decision_store.was_created(own)` is true; with no file and no marker the result of `read_source(own)` (empty and clean) is kept and added to the world as before. Do not change `_damage` or the `answer` and `decided` flows. In `tests/asks/test_decision_view.py` change the `Cmd.coordinator` fixture (lines 1042-1045) so the ledger it creates is also marked with `decision_store.mark_created`, which keeps `test_a_deleted_coordinator_source_exits_3_with_missing_source` (lines 1152-1157) meaningful, and add new tests that run the real command through `asks_group`: a never-created ledger with one worker question exits 0 for plain and `--if-changed` and lists the question; with no question the plain request prints `No outstanding decisions.` and `--if-changed` prints the empty sentinel; a marked ledger whose whole `.dev/decisions/` folder was deleted still exits 3 with `missing_source`; an existing unmarked file reads normally. Run the new never-created and deleted-after-creation tests once with the reader condition temporarily reverted to the old unconditional check and record that they fail there (negative witness), then restore the fix and record that they pass, in `./artifacts/t2-negative-witness.log`.

Acceptance criteria:
- With no `Coordinator.jsonl` and no marker, `asks outstanding` and `asks outstanding --if-changed` exit 0 and show the open worker question (new tests in `tests/asks/test_decision_view.py`).
- With a marker and no file, and with a marker and the whole `.dev/decisions/` folder deleted, both forms exit 3 and print `outstanding: failed missing_source`, and `--if-changed` stores no fingerprint.
- `tests/asks/test_decision_view.py::test_a_deleted_coordinator_source_exits_3_with_missing_source` and `tests/asks/test_decision_authority.py::test_the_first_answer_creates_a_missing_coordinator_source` pass unchanged in behaviour, so `asks answer` still creates a missing ledger and the callers `_build`, `_answer` and `_decided` of `_read_world` keep working.
- `./artifacts/t2-negative-witness.log` records the new tests failing with the reader condition reverted and passing with the fix, with the exact pytest command and its exit code for each run.
- A read never creates a marker or a file: after the never-created run the test asserts the marker folder and the ledger are still absent.
- Start state: none, launch path unchanged: src/superclaude/cli/asks/decision_commands.py:349

## Phase 3: Creation command

## Task 3: Add the repeat-safe `asks create-ledger` command

Depends on: Task 1

Covers the source requirement "an idempotent creation step that workspace setup can call". In `src/superclaude/cli/asks/decision_commands.py` add a click command `create-ledger` and register it in `src/superclaude/cli/asks/commands.py` beside the existing `asks_group.add_command(...)` lines (299-303). It finds the Coordinator checkout with `coordinator_checkout(decision_store.default_git_runner, Path.cwd())` as `_answer` does, targets `checkout.source_path`, refuses a symlink or a network disk as `decision_store.append` does, and takes `private_umask()` and `locked(source, LOCK_NAME, LOCK_TIMEOUT_S)`. Cases: the file exists and has a marker, so nothing is done and the status is `exists`; the file exists without a marker, so only the marker is written and the status is `marked`; neither exists, so the file is created without truncation (`os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW | os.O_CLOEXEC`, mode 0o600), the file and its folder are fsynced, then the marker is written, status `created`; the file is absent while the marker exists, so nothing is recreated and the command exits 3 with `missing_source`. It prints one JSON line with the status and the ledger path and exits 0, and on any failure (no checkout, lock timeout, I/O error, symlink) prints one JSON line with a reason token and exits 3. Add tests in `tests/asks/test_decision_store.py`.

Acceptance criteria:
- `superclaude asks create-ledger` run twice in a Coordinator checkout exits 0 both times, prints `created` then `exists`, and leaves the ledger empty and unchanged the second time.
- A ledger that exists without a marker gets only a marker (status `marked`) and keeps its bytes; a missing file with a marker exits 3 with `missing_source` and is not recreated.
- When the marker write fails after the file was created (the test makes `write_atomic` raise), the command exits 3, and a rerun exits 0 with status `marked` and a marker present.
- The created file has mode 0600 and its folder 0700, and the command takes the `decisions.lock` lock.
- After `create-ledger`, `asks outstanding` and `asks outstanding --if-changed` exit 0 on a checkout with no other ledger content, and after the file is then deleted both exit 3 with `missing_source`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/asks/decision_commands.py:595

## Phase 4: Documentation

## Task 4: Describe the never-created and deleted states in the user and reference docs

Depends on: Task 3

In `docs/user-guide/cli-groups.md` change the `missing_source` gloss at line 145 from "(a registered source, or `Coordinator.jsonl`, absent or unreadable)" so it says a `Coordinator.jsonl` that existed and was deleted, or a registered source that cannot be read, and add a table row for `superclaude asks create-ledger` next to the `outstanding` row at line 141 saying it creates the empty Coordinator ledger once, repeat-safe, and is meant to be called by workspace setup. In `docs/reference/decision-ledger.md` add a clarification to the `missing_source` row at line 124 that a Coordinator ledger that was never created reads as an empty ledger and only a ledger that existed and is now gone is `missing_source`.

Acceptance criteria:
- `docs/user-guide/cli-groups.md` names `create-ledger` in the asks command table and no longer says an absent `Coordinator.jsonl` is always an error.
- `docs/reference/decision-ledger.md` states the never-created versus deleted distinction at the `missing_source` row.
- The exit codes and tokens listed for `outstanding` in both files stay unchanged.

## Task 5: Narrow the requirements wording for a never-created ledger

Depends on: Task 3

In `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` change line 175 (decision D1), line 516 (the `missing_source` description of section 8.1) and line 685 (FR-018) so each says that a `Coordinator.jsonl` that existed and is now missing is missing evidence and exits 3 `missing_source`, and that a never-created ledger is an empty ledger created at workspace creation by `asks create-ledger`; keep line 700 (NFR-004), lines 824 and 829 (checks D and I, which are about deletion) as they are.

Acceptance criteria:
- The three lines no longer say an absent `Coordinator.jsonl` is always `missing_source`, and they name the creation marker and `asks create-ledger`.
- Lines 416, 700, 767, 824 and 829 of the same file are unchanged.
