---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueBody-20261211-182839
version: "1"
priority: Medium
created_date: "2026-12-11"
---

# Dormant block path for the worker Stop hook (issue 1305, follow-up to issue 950)

Source: ./source.md
Goal: `src/superclaude/hooks/scripts/worker-stop-guard.sh` can block a worker that stops while its Orca dispatch is still open, but only when the mode is `enforce`; the default stays `log`, where it prints nothing and logs a `would_block` field, so a 24-hour log trial shows what blocking would have done before the owner or a named maintainer flips the mode.

## Constraints

- The hook keeps one identity source: the read-only `orca orchestration worker-list` call it makes today. No transcript reading, no new Orca verb, no Orca message sent by the hook; the existing test that limits the script text to the `worker-list` verb must keep passing unchanged.
- Anything uncertain allows: an Orca error, a timeout, a missing tool, a malformed payload, a failed reservation. The hook still exits 0 on every path.
- A settled worker and a fenced worker both read as a non-open row (`completed` or `failed` in the probe notes of the source), so the existing `row_not_open` outcome allows them; no second Orca call is added.
- The hook cannot see a pending `ask`, because that lives only in the transcript. It also cannot tell the S6 handoff stop (the coordinator asked a context-exhausted worker to write its handoff file and stop) from an early stop by looking at the handoff file: the hook does not know the dispatch's report folder, and the worker contract (WC-15) has a worker write a handoff file after every `Command:` line, so a recent handoff file does not mean S6. The source's pick-up note asks for a `stat` check of that file; this plan does not build it, for that reason, and the cap of 2 blocks per dispatch is the bound for both cases. Task 5 states this limit in plain words and the report to the coordinator names it as a deviation from the pick-up note.
- Not in scope: setting `enforce`, creating a mode file, installing or copying anything under `~/.claude`, the StopFailure retry hook, the `cap_reached` row writer for the sweep, and any edit of `src/superclaude/core/WORKER-CONTRACT.md` (its rows S13 and WC-14 already assume a hook that spends 2 blocks).
- The pull request is opened afterwards by the implementing session with `/sc:pr-submit --monitor 3` against IronbellyOrg/IronClaude, base `integration`; it is not a plan task and the author does not merge it.
- Edit only `src/superclaude/` and `tests/`, `docs/` and `.dev/issues/`; the `.claude/` mirror comes from `make sync-dev` and is never staged.

## Phase 1: Dormant block path in the hook

## Task 1: Log a would_block field and bump the script to version 3

Edit `src/superclaude/hooks/scripts/worker-stop-guard.sh`. Change the version line `# worker-stop-guard-version: 2` (line 10) to `3`. Rewrite the header comment (lines 2 to 9) so it no longer says the hook never blocks: it prints nothing and never blocks in `off` and `log`, and only `enforce` can print one block object (Task 2 adds that). After `wsg_resolve_identity` runs, set a variable `WSG_WOULD_BLOCK` to `true` when `WSG_IDENT` is `yes` and to `null` otherwise. Add `would_block: $wb` to the `jq -nc` row builder in section 6 (pass it with `--argjson wb`). The `decision` literal stays `"allow"` in this task, and the `jq_missing` printf row is unchanged because it carries no identity.

Update `tests/hooks/test_worker_stop_guard.py`: the version assertion in `test_script_is_executable_with_version_line_and_passes_bash_n` expects `# worker-stop-guard-version: 3`, and the `FIELDS` set gains `would_block`. In `tests/hooks/test_worker_stop_guard_identity.py` add tests that an open dispatch row logs `would_block` true while a closed row, a handle with no row and an Orca error log it as null, using the existing `_one` helper and the `OPEN`, `DONE` and `NOBODY` handles.

Acceptance criteria:
- `# worker-stop-guard-version: 3` is on line 10 of the script and `bash -n` passes on it.
- In `log` mode with an open dispatch row, the log row has `would_block` true, `decision` `allow`, `blocks` null, and stdout is empty.
- With a closed row, no row, an Orca failure or a missing `orca`, the row has `would_block` null.
- `uv run pytest tests/hooks/test_worker_stop_guard.py tests/hooks/test_worker_stop_guard_identity.py -q` passes, including the unchanged test that the script names only the `worker-list` verb.

## Task 2: Print one block object in enforce mode, at most twice per dispatch

Depends on: Task 1

Edit `src/superclaude/hooks/scripts/worker-stop-guard.sh`. Before the log row is built, decide: when `WSG_MODE` is `enforce` and `WSG_IDENT` is `yes`, reserve a block. The reservation is an atomic `mkdir` of `$WSG_STATE_DIR/blocks/<dispatch_id>.1`, and when that directory already exists, of `<dispatch_id>.2`; the dispatch id is already checked against `^ctx_[0-9a-f]{12}$`, so it is safe in a path. Refuse to use `$WSG_STATE_DIR` or `blocks` when either is a symlink, as `wsg_append` does. A successful reservation sets decision `block`, `blocks` to 1 or 2 and reason `ok`. When both directories exist the decision stays `allow`, `would_block` becomes false, `blocks` is 2 and `reason_code` is `cap_reached`. Any other `mkdir` failure or an unusable `blocks` path allows with `reason_code` `reserve_failed` and `would_block` false. Use only `mkdir`, `stat`, `cat`, `rm`, `jq`, `timeout`, `head` and bash builtins, because the test harness `PATH` holds only those plus a fake `orca`. Log mode and `off` never create the `blocks` folder.

After `wsg_append`, when the decision is `block`, print one line to stdout: a JSON object with exactly the keys `decision` (value `block`) and `reason`, never `continue`, built by `jq -nc` from a fixed reason string with no variable text. The reason says, in plain words, that the Orca task is still open and nothing was reported, to run the next `Command:` line or send `worker_done` or ask the coordinator with the preamble's ask command, to answer with one line and stop when `worker_done` was already sent, and to resume a timed-out ask with the ask command's `--resume` option and the message id it was given. It must not contain the literal text `orca orchestration ask`, so the existing text test (only the `worker-list` verb) still passes. The row is logged before the print; the script still ends with `exit 0`.

Update the two test helpers `_run` in `tests/hooks/test_worker_stop_guard.py` and `tests/hooks/test_worker_stop_guard_identity.py` to take an `expect_stdout` argument (default: empty bytes) instead of always asserting empty output. Replace `test_enforce_mode_never_blocks` and `test_enforce_mode_still_prints_nothing_and_allows` with tests that enforce plus an open row prints one object whose `decision` is `block` and whose `reason` is non-empty, and logs `decision` `block`, `blocks` 1, `would_block` true.

Acceptance criteria:
- With `SUPERCLAUDE_WORKER_STOP_GUARD=enforce` and an open row, stdout is exactly one JSON line with keys `decision` and `reason` only, exit status 0, and `~/.claude/state/worker-stop/blocks/<dispatch_id>.1` exists in the test home.
- A second Stop for the same dispatch prints a block and creates `.2`; a third prints nothing, logs `cap_reached` with `blocks` 2 and `would_block` false.
- With no mode file and no variable (log) the same open row prints nothing and creates no `blocks` folder.
- The `reason` text names no Orca verb in the form `orca orchestration ask`, and `uv run pytest tests/hooks/test_worker_stop_guard.py tests/hooks/test_worker_stop_guard_identity.py -q` passes.

## Phase 2: Tests for the block path

## Task 3: Test that every case that must not block is allowed in enforce mode

Depends on: Task 2

Add `tests/hooks/test_worker_stop_guard_block.py`, reusing the fake `orca`, fixture and helpers of `tests/hooks/test_worker_stop_guard_identity.py` (import them or copy the small `FAKE` script and `_run` pattern, as `tests/hooks/test_worker_stop_guard.py` does for its own helper). Every test runs with `SUPERCLAUDE_WORKER_STOP_GUARD=enforce`, an open-dispatch handle where the case needs one, and asserts exit status 0 and empty stdout. One parametrized test per case: no `ORCA_TERMINAL_HANDLE`; payload `stop_hook_active` true; payload with a non-empty string `agent_id`; mode file `off` (it beats the variable `enforce`, and no Orca call happens); a handle with no row (a person or a coordinator); a `completed` row; a `failed` row (a settled or fenced worker); Orca exiting non-zero; Orca returning text that is not JSON; Orca sleeping past the deadline (the run ends inside 5 seconds); `orca` missing from `PATH`; `jq` missing from `PATH`; malformed stdin; a mode file with an invalid value (the mode becomes `log`, so nothing prints).

Acceptance criteria:
- `tests/hooks/test_worker_stop_guard_block.py` has one test per case listed above and `uv run pytest tests/hooks/test_worker_stop_guard_block.py -q` passes.
- Each of those tests also asserts that no `blocks` folder exists in the test home.
- A test with an open row in `enforce` mode and a healthy fake `orca` in the same file prints a block, so the allow tests are shown to fail when the script blocks.

## Task 4: Test the cap, the reservation failures and a parallel race

Depends on: Task 2

Add `tests/hooks/test_worker_stop_guard_cap.py` with the same helpers as Task 3. Tests: stops 1 and 2 for one dispatch each print one block and logs show `blocks` 1 and 2; stop 3 prints nothing and logs `cap_reached`; a different dispatch id in the same home starts again at `blocks` 1; the `blocks` path being a regular file, and `blocks` being a symlink, each allow with `reserve_failed` and empty stdout; a `blocks/<dispatch_id>.1` entry that is a regular file does not count as a free slot for a block of `.1` and the stop falls through to `.2`, then to `cap_reached`; six Stop processes started together for one dispatch print exactly two block lines in total and leave exactly two directories; each printed line parses as JSON, has only the keys `decision` and `reason`, and carries no `continue` key; the state folder and each `blocks/<dispatch_id>.N` directory have mode 0700.

Acceptance criteria:
- `uv run pytest tests/hooks/test_worker_stop_guard_cap.py -q` passes and the file holds a test for each behaviour named above.
- The parallel test runs the six processes with `subprocess.Popen` and asserts total block lines equal 2, repeated three times inside the one test to catch an unlucky ordering.
- No test writes outside `tmp_path`.

## Phase 3: Documentation of the new behaviour

## Task 5: Update the three documents that say the hook never blocks

Depends on: Task 2

Edit `docs/user-guide/freshness-hooks.md`: the bullet at lines 66 to 78 that describes `~/.claude/hooks/worker-stop-guard.sh`, plus the mentions at lines 22 and 112. Edit `docs/developer-guide/technical-architecture.md` (the tree comment at line 82, and line 337 if it repeats the old claim). Edit `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (the paragraph at line 217, which names script version 2). In each, say: version 3; default mode `log` prints nothing and logs `would_block`; only `enforce` blocks, once per Stop, at most 2 times per dispatch, counted by the folders under `~/.claude/state/worker-stop/blocks/`; `stop_hook_active`, non-workers, settled or fenced workers and every Orca error allow; a file `off` beats the variable `enforce`; the hook cannot tell a pending ask or an S6 handoff stop from an early stop, so the cap of 2 is the bound; the switch to `enforce` is made by the owner or a named maintainer after a 24-hour log trial and is not part of the build. Keep each document's existing style and do not touch other paragraphs. Run `grep -rn "never blocks" docs/user-guide/freshness-hooks.md docs/developer-guide/technical-architecture.md docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` and fix any remaining sentence that says this hook never blocks in any mode.

Acceptance criteria:
- The three files name script version 3 and the 2-blocks-per-dispatch cap, and none of them says this hook "never blocks" in `enforce` mode.
- The only test that names one of these documents, `tests/core/test_project_claude_md_absolute_rules.py`, still passes with `uv run pytest tests/core/test_project_claude_md_absolute_rules.py -q`.
- Line 89 of `docs/user-guide/freshness-hooks.md` ("It never blocks, always exits 0 and prints nothing") describes `run-ledger-record.sh`, not this hook, and is left as it is.

## Phase 4: Trial procedure and sync

## Task 6: Write the 24-hour trial procedure and bring the mirror in sync

Depends on: Task 3, Task 4, Task 5

Create `.dev/issues/1305/rollout.md`. It holds, as exact copy-paste commands with a one-line meaning each: how the owner or a named maintainer counts, over the trial window, the stops that would have been blocked (a `jq` filter over `~/.claude/state/worker-stop/decisions.jsonl*` that counts rows with `would_block` true per `dispatch_id`, and rows with `identity_reason` `open_dispatch` in total); how to read the result against the rule "zero would-block rows on a non-worker"; the flip to `enforce` (`printf 'enforce\n' > ~/.claude/state/worker-stop/mode`), marked as outside issue 1305 and needing the owner's typed go; the kill switch (`printf 'off\n' > ~/.claude/state/worker-stop/mode`, or deleting that file to return to `log`); and the host update, marked as needing the owner's typed go, which copies the new script to `~/.claude/hooks/worker-stop-guard.sh` with mode 755 and compares its sha256 with the repo copy (the host still runs version 2 until then). Run the count filter once against a small fixture log written under `./artifacts/` of the plan package and quote its output in the note.

Then run `make sync-dev` and `make verify-sync` so `.claude/hooks/worker-stop-guard.sh` matches the source (that mirror is gitignored and is not staged), and run `make lint`.

Acceptance criteria:
- `.dev/issues/1305/rollout.md` exists with the five command groups above and the fixture output, and states that nothing in it was run against `~/.claude`.
- `make verify-sync` and `make lint` exit 0, and `git status --short` shows no path under `.claude/` as staged.
- `uv run pytest tests/hooks tests/cli/test_install_hooks.py tests/cli/test_verify_sync_hooks.py -q` passes with no failure.
